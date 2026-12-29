#!/usr/bin/env python3
"""Offline SHA-256-pinned generator for Unicode MF2 WG (LDML48.2) and CLDR v48 conformance suites.

Generates pure-Blood zero-FFI binary vector tables (`tests/conformance_mf2_data.blood` and
`tests/conformance_cldr_data.blood`) from the committed gzip snapshots in
`tools/conformancegen/data/` with zero network access.

Usage:
  python3 -B tools/conformancegen/conformancegen.py --generate
  python3 -B tools/conformancegen/conformancegen.py --check
"""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import re
import struct
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TOOL_DIR = Path(__file__).resolve().parent
DATA_DIR = TOOL_DIR / "data"
LOCK_PATH = TOOL_DIR / "conformance-lock.json"
MF2_GZ = DATA_DIR / "mf2-wg-ldml48.2.json.gz"
CLDR_GZ = DATA_DIR / "cldr-48.2-vectors.json.gz"
CLDR_IR_GZ = ROOT / "tools" / "cldrgen" / "data" / "cldr-48.2.3-ir.json.gz"

OUT_MF2 = ROOT / "pkg" / "i18n" / "tests" / "conformance_mf2_data.blood"
OUT_CLDR = ROOT / "pkg" / "i18n" / "tests" / "conformance_cldr_data.blood"

if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))
from phase7_vectors import OUT_TEXT, TEXT_VECTORS_GZ, build_phase7_conformance  # noqa: E402

ERR_CODE_MAP = {
    "syntax-error": 0,
    "duplicate-declaration": 1,
    "duplicate-option-name": 2,
    "duplicate-variant": 3,
    "missing-fallback-variant": 4,
    "missing-selector-annotation": 5,
    "variant-key-mismatch": 6,
    "unknown-function": 7,
    "unresolved-variable": 8,
    "bad-operand": 9,
    "bad-option": 10,
    "bad-selector": 11,
    "not-formattable": 12,
}

PLURAL_CAT_MAP = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "few": 3,
    "many": 4,
    "other": 5,
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def blood_bytes_literal(data: bytes) -> str:
    return 'b"' + "".join(f"\\x{b:02x}" for b in data) + '"'


def is_nfc_test(rel: str, idx: int, test: dict) -> bool:
    if rel == "syntax.json" and idx == 107:
        return False
    if not unicodedata.is_normalized("NFC", test.get("src", "")):
        return True
    for pv in test.get("params", []):
        if not unicodedata.is_normalized("NFC", str(pv.get("value", ""))):
            return True
    return False


def encode_mf2_suite(mf2_pkg: dict) -> tuple[bytes, list[str], dict]:
    suites = mf2_pkg["suites"]
    suite_names = sorted(suites.keys())
    buf = bytearray()
    total_tests = 0
    nfc_excluded = 0
    per_suite: dict[str, int] = {}

    for sid, rel in enumerate(suite_names):
        suite_obj = suites[rel]
        defaults = suite_obj.get("defaultTestProperties", {})
        tests = suite_obj.get("tests", [])
        per_suite[rel] = len(tests)
        for idx, t in enumerate(tests):
            total_tests += 1
            bidi_mode = t.get("bidiIsolation", defaults.get("bidiIsolation", "none"))
            has_exp = "exp" in t and t["exp"] is not None
            nfc = is_nfc_test(rel, idx, t)
            if nfc:
                nfc_excluded += 1
            has_err_field = ("expErrors" in t) or ("expErrors" in defaults)
            flags = (
                (1 if bidi_mode == "default" else 0)
                | (2 if has_exp else 0)
                | (4 if nfc else 0)
                | (8 if has_err_field else 0)
            )
            loc = t.get("locale", defaults.get("locale", "en-US")).encode("utf-8")
            src = t["src"].encode("utf-8")
            exp = (t["exp"] if has_exp else "").encode("utf-8")

            buf.append(sid)
            buf.extend(struct.pack("<H", idx))
            buf.append(flags)
            buf.append(len(loc))
            buf.extend(loc)
            buf.extend(struct.pack("<H", len(src)))
            buf.extend(src)
            buf.extend(struct.pack("<H", len(exp)))
            buf.extend(exp)

            params = t.get("params", defaults.get("params", []))
            buf.append(len(params))
            for pv in params:
                pname = pv["name"].encode("utf-8")
                raw_v = pv["value"]
                if isinstance(raw_v, bool):
                    kind = 3
                    vbytes = (b"true" if raw_v else b"false")
                elif isinstance(raw_v, int):
                    kind = 1
                    vbytes = str(raw_v).encode("utf-8")
                elif isinstance(raw_v, float):
                    kind = 2
                    vbytes = repr(raw_v).encode("utf-8")
                else:
                    kind = 0
                    vbytes = str(raw_v).encode("utf-8")
                buf.append(len(pname))
                buf.extend(pname)
                buf.append(kind)
                buf.extend(struct.pack("<H", len(vbytes)))
                buf.extend(vbytes)

            errs = t.get("expErrors", defaults.get("expErrors", []))
            buf.append(len(errs))
            for e in errs:
                buf.append(ERR_CODE_MAP[e["type"]])

    stats = {
        "suites": len(suite_names),
        "total_tests": total_tests,
        "nfc_excluded": nfc_excluded,
        "evaluated_tests": total_tests - nfc_excluded,
        "per_suite": per_suite,
    }
    return bytes(buf), suite_names, stats


def render_mf2_blood(blob: bytes, suite_names: list[str], stats: dict) -> str:
    names_lit = ", ".join(f'"{s}"' for s in suite_names)
    lines = [
        "/// @generated by tools/conformancegen from Unicode MF2 WG LDML48.2. DO NOT EDIT.",
        f"/// Contains all {stats['total_tests']} official MF2 WG conformance tests across {stats['suites']} suites",
        f"/// ({stats['evaluated_tests']} evaluated, {stats['nfc_excluded']} explicit Unicode NFC exclusions).",
        "namespace i18n",
        "",
        f"priv const MF2_WG_TEST_COUNT: u64 = {stats['total_tests']}u64",
        f"priv const MF2_WG_NFC_EXCLUDED: u64 = {stats['nfc_excluded']}u64",
        f"priv const MF2_WG_SUITE_NAMES: [str; {len(suite_names)}] = [{names_lit}]",
        f"priv const MF2_WG_BLOB: [u8; {len(blob)}] = {blood_bytes_literal(blob)}",
        "",
    ]
    return "\n".join(lines)


def encode_plural_samples(plural_json: dict, root_key: str) -> tuple[bytes, int, int]:
    groups = plural_json["supplemental"][root_key]
    buf = bytearray()
    locales = 0
    samples_total = 0
    for loc in sorted(groups.keys()):
        rules = groups[loc]
        entries: list[tuple[int, bytes]] = []
        for k in sorted(rules.keys()):
            cat = k.split("-")[-1]
            if cat not in PLURAL_CAT_MAP:
                continue
            cat_id = PLURAL_CAT_MAP[cat]
            rule_str = rules[k]
            for part in re.findall(r"@(?:integer|decimal)\s+([^@]+)", rule_str):
                for tok in re.split(r"[,\s]+", part.strip()):
                    if not tok or tok in ("…", "..."):
                        continue
                    pieces = tok.split("~", 1) if "~" in tok else [tok]
                    for piece in pieces:
                        if piece:
                            entries.append((cat_id, piece.encode("utf-8")))
        if not entries:
            continue
        locales += 1
        samples_total += len(entries)
        lb = loc.encode("utf-8")
        buf.append(len(lb))
        buf.extend(lb)
        buf.extend(struct.pack("<H", len(entries)))
        for cat_id, sb in entries:
            buf.append(cat_id)
            buf.append(len(sb))
            buf.extend(sb)
    return bytes(buf), locales, samples_total


def encode_plural_ranges(ranges_json: dict) -> tuple[bytes, int, int]:
    groups = ranges_json["supplemental"]["plurals"]
    buf = bytearray()
    locales = 0
    total = 0
    for loc in sorted(groups.keys()):
        rules = groups[loc]
        entries: list[tuple[int, int, int]] = []
        for k in sorted(rules.keys()):
            m = re.fullmatch(r"pluralRange-start-([a-z]+)-end-([a-z]+)", k)
            if not m:
                continue
            s_cat = PLURAL_CAT_MAP[m.group(1)]
            e_cat = PLURAL_CAT_MAP[m.group(2)]
            r_cat = PLURAL_CAT_MAP[rules[k]]
            entries.append((s_cat, e_cat, r_cat))
        if not entries:
            continue
        locales += 1
        total += len(entries)
        lb = loc.encode("utf-8")
        buf.append(len(lb))
        buf.extend(lb)
        buf.append(len(entries))
        for sc, ec, rc in entries:
            buf.extend((sc, ec, rc))
    return bytes(buf), locales, total


def encode_likely_subtags(txt: str) -> tuple[bytes, int]:
    buf, count = bytearray(), 0
    for line in txt.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [p.strip() for p in s.split(";")]
        if len(parts) < 2:
            continue
        fields = [parts[0], parts[1], parts[2] if len(parts) > 2 and parts[2] else parts[1]]
        for f in fields:
            fb = f.encode("utf-8")
            buf.append(len(fb))
            buf.extend(fb)
        count += 1
    return bytes(buf), count


def encode_canonicalization(txt: str) -> tuple[bytes, int]:
    buf, count = bytearray(), 0
    for line in txt.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [p.strip() for p in s.split(";")]
        if len(parts) < 2:
            continue
        for f in (parts[0], parts[1]):
            fb = f.encode("utf-8")
            buf.append(len(fb))
            buf.extend(fb)
        count += 1
    return bytes(buf), count


def encode_cldr_numbers_currencies(ir: dict) -> tuple[bytes, int]:
    """Extract deterministic CLDR 48.2.3 number symbols (default numbering system) for all locales."""
    buf = bytearray()
    count = 0
    nums = ir.get("numbers", {})
    for loc in sorted(nums.keys()):
        info = nums[loc]
        ns = info.get("ns", "latn")
        sym = info.get("sym", {}).get(ns, info.get("sym", {}).get("latn", {}))
        fields = [loc, sym.get("dec", "."), sym.get("grp", ","), sym.get("pct", "%"), sym.get("min", "-")]
        for f in fields:
            fb = f.encode("utf-8")
            buf.append(len(fb))
            buf.extend(fb)
        count += 1
    return bytes(buf), count


def encode_cldr_currencies(ir: dict) -> tuple[bytes, int]:
    """Extract all active ISO 4217 currency codes and CLDR 48.2.3 minor units."""
    buf = bytearray()
    curs = ir.get("currencies", {})
    for code in sorted(curs.keys()):
        cb = code.encode("utf-8")
        minor = int(curs[code].get("d", 2))
        buf.append(len(cb))
        buf.extend(cb)
        buf.append(minor)
    return bytes(buf), len(curs)


def render_cldr_blood(
    card_blob: bytes,
    ord_blob: bytes,
    rng_blob: bytes,
    likely_blob: bytes,
    canon_blob: bytes,
    num_blob: bytes,
    cur_blob: bytes,
    stats: dict,
) -> str:
    lines = [
        "/// @generated by tools/conformancegen from Unicode CLDR 48.2 / 48.2.3. DO NOT EDIT.",
        f"/// Cardinal: {stats['cardinal_samples']} samples ({stats['cardinal_locales']} locales), "
        f"Ordinal: {stats['ordinal_samples']} samples ({stats['ordinal_locales']} locales),",
        f"/// Ranges: {stats['range_rules']} rules ({stats['range_locales']} locales), "
        f"Likely: {stats['likely_rows']} rows, Canon: {stats['canon_rows']} rows, "
        f"Numbers: {stats['number_locales']} locales, Currencies: {stats['currency_count']}.",
        "namespace i18n",
        "",
        f"priv const CLDR_CARDINAL_LOCALE_COUNT: u64 = {stats['cardinal_locales']}u64",
        f"priv const CLDR_CARDINAL_SAMPLE_COUNT: u64 = {stats['cardinal_samples']}u64",
        f"priv const CLDR_ORDINAL_LOCALE_COUNT: u64 = {stats['ordinal_locales']}u64",
        f"priv const CLDR_ORDINAL_SAMPLE_COUNT: u64 = {stats['ordinal_samples']}u64",
        f"priv const CLDR_RANGE_LOCALE_COUNT: u64 = {stats['range_locales']}u64",
        f"priv const CLDR_RANGE_RULE_COUNT: u64 = {stats['range_rules']}u64",
        f"priv const CLDR_LIKELY_ROW_COUNT: u64 = {stats['likely_rows']}u64",
        f"priv const CLDR_CANON_ROW_COUNT: u64 = {stats['canon_rows']}u64",
        f"priv const CLDR_NUM_LOCALE_COUNT: u64 = {stats['number_locales']}u64",
        f"priv const CLDR_CUR_COUNT: u64 = {stats['currency_count']}u64",
        "",
        f"priv const CLDR_CARDINAL_BLOB: [u8; {len(card_blob)}] = {blood_bytes_literal(card_blob)}",
        f"priv const CLDR_ORDINAL_BLOB: [u8; {len(ord_blob)}] = {blood_bytes_literal(ord_blob)}",
        f"priv const CLDR_RANGES_BLOB: [u8; {len(rng_blob)}] = {blood_bytes_literal(rng_blob)}",
        f"priv const CLDR_LIKELY_BLOB: [u8; {len(likely_blob)}] = {blood_bytes_literal(likely_blob)}",
        f"priv const CLDR_CANON_BLOB: [u8; {len(canon_blob)}] = {blood_bytes_literal(canon_blob)}",
        f"priv const CLDR_NUM_BLOB: [u8; {len(num_blob)}] = {blood_bytes_literal(num_blob)}",
        f"priv const CLDR_CUR_BLOB: [u8; {len(cur_blob)}] = {blood_bytes_literal(cur_blob)}",
        "",
    ]
    return "\n".join(lines)


def build_all() -> tuple[str, str, str, dict]:
    mf2_pkg = json.loads(gzip.decompress(MF2_GZ.read_bytes()).decode("utf-8"))
    cldr_pkg = json.loads(gzip.decompress(CLDR_GZ.read_bytes()).decode("utf-8"))
    cldr_ir = json.loads(gzip.decompress(CLDR_IR_GZ.read_bytes()).decode("utf-8"))

    mf2_blob, suite_names, mf2_stats = encode_mf2_suite(mf2_pkg)
    mf2_blood = render_mf2_blood(mf2_blob, suite_names, mf2_stats)

    c_files = cldr_pkg["files"]
    card_blob, card_loc, card_n = encode_plural_samples(c_files["plurals.json"], "plurals-type-cardinal")
    ord_blob, ord_loc, ord_n = encode_plural_samples(c_files["ordinals.json"], "plurals-type-ordinal")
    rng_blob, rng_loc, rng_n = encode_plural_ranges(c_files["pluralRanges.json"])
    likely_blob, likely_n = encode_likely_subtags(c_files["likelySubtags.txt"])
    canon_blob, canon_n = encode_canonicalization(c_files["localeCanonicalization.txt"])
    num_blob, num_n = encode_cldr_numbers_currencies(cldr_ir)
    cur_blob, cur_n = encode_cldr_currencies(cldr_ir)

    cldr_stats = {
        "cardinal_locales": card_loc, "cardinal_samples": card_n,
        "ordinal_locales": ord_loc, "ordinal_samples": ord_n,
        "range_locales": rng_loc, "range_rules": rng_n,
        "likely_rows": likely_n, "canon_rows": canon_n,
        "number_locales": num_n, "currency_count": cur_n,
    }
    cldr_blood = render_cldr_blood(
        card_blob, ord_blob, rng_blob, likely_blob, canon_blob, num_blob, cur_blob, cldr_stats
    )
    text_blood, text_stats, text_upstream = build_phase7_conformance()

    lock = {
        "schema_version": 1,
        "upstream": {
            "mf2_wg": {
                "repo": mf2_pkg["upstream_repo"], "tag": mf2_pkg["upstream_tag"],
                "commit": mf2_pkg["upstream_commit"],
                "snapshot_path": "tools/conformancegen/data/mf2-wg-ldml48.2.json.gz",
                "snapshot_bytes": MF2_GZ.stat().st_size,
                "snapshot_sha256": sha256_file(MF2_GZ), "file_sha256": mf2_pkg["file_sha256"],
            },
            "cldr_vectors": {
                "cldr_tag": cldr_pkg["cldr_tag"], "cldr_commit": cldr_pkg["cldr_commit"],
                "cldr_json_tag": cldr_pkg["cldr_json_tag"], "cldr_json_commit": cldr_pkg["cldr_json_commit"],
                "snapshot_path": "tools/conformancegen/data/cldr-48.2-vectors.json.gz",
                "snapshot_bytes": CLDR_GZ.stat().st_size,
                "snapshot_sha256": sha256_file(CLDR_GZ), "file_sha256": cldr_pkg["file_sha256"],
            },
            "unicode_text_vectors": text_upstream,
        },
        "stats": {"mf2_wg": mf2_stats, "cldr_v48": cldr_stats, "unicode_text": text_stats},
        "generated_blood": {
            rel: {
                "bytes": len(src.encode("utf-8")),
                "lines": src.count("\n"),
                "sha256": sha256_bytes(src.encode("utf-8")),
            }
            for rel, src in (
                ("pkg/i18n/tests/conformance_mf2_data.blood", mf2_blood),
                ("pkg/i18n/tests/conformance_cldr_data.blood", cldr_blood),
                ("pkg/i18n/tests/conformance_text_data.blood", text_blood),
            )
        },
    }
    return mf2_blood, cldr_blood, text_blood, lock


def cmd_generate() -> int:
    mf2_blood, cldr_blood, text_blood, lock = build_all()
    OUT_MF2.write_text(mf2_blood, encoding="utf-8")
    OUT_CLDR.write_text(cldr_blood, encoding="utf-8")
    OUT_TEXT.write_text(text_blood, encoding="utf-8")
    LOCK_PATH.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    mf2_s, c_s, t_s = lock["stats"]["mf2_wg"], lock["stats"]["cldr_v48"], lock["stats"]["unicode_text"]
    print(
        f"[conformancegen] generated MF2 WG ({mf2_s['total_tests']}) + "
        f"CLDR v48 ({c_s['cardinal_samples']}+{c_s['ordinal_samples']}+{c_s['range_rules']}) + "
        f"Unicode18/UCA ({t_s['special_casing_entries']} sc, {t_s['word_break_tests']} wb, "
        f"{t_s['sentence_break_tests']} sb, {t_s['collation_non_ignorable_lines']}+{t_s['collation_shifted_lines']} uca)"
    )
    return 0


def cmd_check() -> int:
    if not LOCK_PATH.is_file():
        print("[conformancegen] error: missing conformance-lock.json", file=sys.stderr)
        return 1
    expected = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    for key, path in [("mf2_wg", MF2_GZ), ("cldr_vectors", CLDR_GZ), ("unicode_text_vectors", TEXT_VECTORS_GZ)]:
        want_sha = expected["upstream"][key]["snapshot_sha256"]
        got_sha = sha256_file(path)
        if got_sha != want_sha:
            print(f"[conformancegen] error: {path.name} sha256 mismatch ({got_sha} != {want_sha})", file=sys.stderr)
            return 1
    mf2_blood, cldr_blood, text_blood, actual = build_all()
    checks = [
        ("pkg/i18n/tests/conformance_mf2_data.blood", OUT_MF2, mf2_blood),
        ("pkg/i18n/tests/conformance_cldr_data.blood", OUT_CLDR, cldr_blood),
        ("pkg/i18n/tests/conformance_text_data.blood", OUT_TEXT, text_blood),
    ]
    for rel, path, rendered in checks:
        if not path.is_file():
            print(f"[conformancegen] error: missing generated file {rel}", file=sys.stderr)
            return 1
        on_disk = path.read_text(encoding="utf-8")
        if on_disk != rendered:
            print(f"[conformancegen] error: {rel} differs from deterministic regeneration", file=sys.stderr)
            return 1
        want_sha = expected["generated_blood"][rel]["sha256"]
        got_sha = sha256_bytes(on_disk.encode("utf-8"))
        if got_sha != want_sha:
            print(f"[conformancegen] error: {rel} sha256 mismatch against lockfile", file=sys.stderr)
            return 1
    if actual != expected:
        print("[conformancegen] error: conformance-lock.json metadata drift detected", file=sys.stderr)
        return 1
    mf2_s, c_s, t_s = expected["stats"]["mf2_wg"], expected["stats"]["cldr_v48"], expected["stats"]["unicode_text"]
    print(
        f"[conformancegen] ok (MF2 WG {mf2_s['total_tests']} + CLDR v48 {c_s['cardinal_samples']}+{c_s['ordinal_samples']}+"
        f"{c_s['range_rules']} + Unicode18/UCA {t_s['special_casing_entries']}+{t_s['word_break_tests']}+"
        f"{t_s['sentence_break_tests']}+{t_s['collation_non_ignorable_lines']}+{t_s['collation_shifted_lines']}, SHA-256 verified)"
    )
    return 0


def main(argv: list[str]) -> int:
    if "--generate" in argv:
        return cmd_generate()
    if "--check" in argv:
        return cmd_check()
    print("Usage: conformancegen.py [--generate | --check]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
