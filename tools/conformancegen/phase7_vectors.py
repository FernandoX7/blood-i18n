"""Offline SHA-256-pinned generator for Unicode 18.0.0 SpecialCasing, UAX #29 Word/Sentence Break, and CLDR 48.2 UCA Collation conformance vectors."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import struct
import sys

sys.dont_write_bytecode = True

TOOL_DIR = Path(__file__).resolve().parent
ROOT = TOOL_DIR.parent.parent
DATA_DIR = TOOL_DIR / "data"
TEXT_VECTORS_GZ = DATA_DIR / "unicode18-text-vectors.json.gz"
OUT_TEXT = ROOT / "pkg" / "i18n" / "tests" / "conformance_text_data.blood"

COND_CODE_MAP = {
    "": 0,
    "Final_Sigma": 1,
    "lt After_Soft_Dotted": 2,
    "lt More_Above": 3,
    "lt": 4,
    "tr": 5,
    "az": 6,
    "tr After_I": 7,
    "az After_I": 8,
    "tr Not_Before_Dot": 9,
    "az Not_Before_Dot": 10,
}


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _blood_bytes_literal(data: bytes) -> str:
    return 'b"' + "".join(f"\\x{b:02x}" for b in data) + '"'


def _parse_break_test(path: Path) -> list[dict]:
    tests = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s:
            continue
        toks = s.split()
        cps: list[int] = []
        breaks: list[int] = []
        for tok in toks:
            if tok == "\u00f7":
                breaks.append(len(cps))
            elif tok == "\u00d7":
                continue
            else:
                cps.append(int(tok, 16))
        # Convert scalar indices to UTF-8 byte offsets for zero-copy Blood assertion.
        byte_offsets = [0]
        cur = 0
        for cp in cps:
            cur += len(chr(cp).encode("utf-8"))
            byte_offsets.append(cur)
        text = "".join(chr(c) for c in cps)
        b_breaks = [byte_offsets[idx] for idx in breaks]
        tests.append({"s": text, "b": b_breaks})
    return tests


def _sample_collation_lines(path: Path, sample_target: int = 3000) -> tuple[list[str], int]:
    all_lines: list[list[int]] = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s:
            continue
        all_lines.append([int(x, 16) for x in s.split()])
    total = len(all_lines)
    if total <= sample_target:
        chosen_idx = list(range(total))
    else:
        head = 500
        tail = 500
        mid_want = sample_target - head - tail
        mid_lo = head
        mid_hi = total - tail
        step = (mid_hi - mid_lo) / mid_want
        chosen_idx = (
            list(range(head))
            + [mid_lo + int(i * step) for i in range(mid_want)]
            + list(range(mid_hi, total))
        )
    # Preserve exact sorted order and convert to valid UTF-8 strings (skipping lone surrogates if any).
    out: list[str] = []
    for idx in chosen_idx:
        cps = all_lines[idx]
        if any(0xD800 <= c <= 0xDFFF for c in cps):
            continue
        out.append("".join(chr(c) for c in cps))
    return out, total


def build_snapshot_from_upstream(ucd_dir: Path, cldr_dir: Path) -> bytes:
    sc_path = ucd_dir / "SpecialCasing.txt"
    wb_path = ucd_dir / "WordBreakTest.txt"
    sb_path = ucd_dir / "SentenceBreakTest.txt"
    ni_path = cldr_dir / "CollationTest_CLDR_NON_IGNORABLE_SHORT.txt"
    sh_path = cldr_dir / "CollationTest_CLDR_SHIFTED_SHORT.txt"

    special_entries = []
    for ln in sc_path.read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s:
            continue
        parts = [p.strip() for p in s.split(";")]
        cp = int(parts[0], 16)
        low = "".join(chr(int(x, 16)) for x in parts[1].split()) if parts[1] else ""
        tit = "".join(chr(int(x, 16)) for x in parts[2].split()) if parts[2] else ""
        up = "".join(chr(int(x, 16)) for x in parts[3].split()) if parts[3] else ""
        cond = parts[4] if len(parts) > 4 else ""
        special_entries.append({"cp": cp, "low": low, "tit": tit, "up": up, "cond": cond})

    wb_tests = _parse_break_test(wb_path)
    sb_tests = _parse_break_test(sb_path)
    ni_lines, ni_total = _sample_collation_lines(ni_path, 3000)
    sh_lines, sh_total = _sample_collation_lines(sh_path, 3000)

    payload = {
        "schema_version": 1,
        "unicode_version": "18.0.0",
        "cldr_tag": "release-48-2",
        "cldr_commit": "11299982335beb974c1c63c45265184e759c0f41",
        "uca_version": "17.0.0",
        "file_sha256": {
            "SpecialCasing.txt": _sha256_file(sc_path),
            "WordBreakTest.txt": _sha256_file(wb_path),
            "SentenceBreakTest.txt": _sha256_file(sb_path),
            "CollationTest_CLDR_NON_IGNORABLE_SHORT.txt": _sha256_file(ni_path),
            "CollationTest_CLDR_SHIFTED_SHORT.txt": _sha256_file(sh_path),
        },
        "special_casing": special_entries,
        "word_break": wb_tests,
        "sentence_break": sb_tests,
        "collation_non_ignorable": ni_lines,
        "collation_non_ignorable_upstream_total": ni_total,
        "collation_shifted": sh_lines,
        "collation_shifted_upstream_total": sh_total,
    }
    raw = json.dumps(payload, separators=(",", ":"), sort_keys=True, ensure_ascii=False).encode("utf-8")
    gz = gzip.compress(raw, compresslevel=9, mtime=0)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_VECTORS_GZ.write_bytes(gz)
    return gz


def _encode_special_casing(entries: list[dict]) -> bytes:
    buf = bytearray()
    for e in entries:
        src = chr(e["cp"]).encode("utf-8")
        lo = e["low"].encode("utf-8")
        ti = e["tit"].encode("utf-8")
        up = e["up"].encode("utf-8")
        cid = COND_CODE_MAP[e["cond"]]
        buf.append(cid)
        for fld in (src, lo, ti, up):
            buf.append(len(fld))
            buf.extend(fld)
    return bytes(buf)


def _encode_break_tests(tests: list[dict]) -> bytes:
    buf = bytearray()
    for t in tests:
        sb = t["s"].encode("utf-8")
        bs = t["b"]
        assert len(sb) <= 65535 and len(bs) <= 255
        buf.extend(struct.pack("<H", len(sb)))
        buf.extend(sb)
        buf.append(len(bs))
        for off in bs:
            buf.extend(struct.pack("<H", off))
    return bytes(buf)


def _encode_str_list(lines: list[str]) -> bytes:
    buf = bytearray()
    for s in lines:
        b = s.encode("utf-8")
        assert len(b) <= 255
        buf.append(len(b))
        buf.extend(b)
    return bytes(buf)


def build_phase7_conformance() -> tuple[str, dict, dict]:
    pkg = json.loads(gzip.decompress(TEXT_VECTORS_GZ.read_bytes()).decode("utf-8"))
    sc_blob = _encode_special_casing(pkg["special_casing"])
    wb_blob = _encode_break_tests(pkg["word_break"])
    sb_blob = _encode_break_tests(pkg["sentence_break"])
    ni_blob = _encode_str_list(pkg["collation_non_ignorable"])
    sh_blob = _encode_str_list(pkg["collation_shifted"])

    stats = {
        "special_casing_entries": len(pkg["special_casing"]),
        "word_break_tests": len(pkg["word_break"]),
        "sentence_break_tests": len(pkg["sentence_break"]),
        "collation_non_ignorable_lines": len(pkg["collation_non_ignorable"]),
        "collation_non_ignorable_upstream_total": pkg["collation_non_ignorable_upstream_total"],
        "collation_shifted_lines": len(pkg["collation_shifted"]),
        "collation_shifted_upstream_total": pkg["collation_shifted_upstream_total"],
    }

    lines = [
        f"/// @generated by tools/conformancegen from Unicode {pkg['unicode_version']} UCD & CLDR {pkg['cldr_tag']} UCA {pkg['uca_version']}. DO NOT EDIT.",
        f"/// SpecialCasing: {stats['special_casing_entries']}, WordBreakTest: {stats['word_break_tests']}, SentenceBreakTest: {stats['sentence_break_tests']},",
        f"/// CollationTest CLDR Non-Ignorable: {stats['collation_non_ignorable_lines']} (of {stats['collation_non_ignorable_upstream_total']}), Shifted: {stats['collation_shifted_lines']} (of {stats['collation_shifted_upstream_total']}).",
        "namespace i18n",
        "",
        f"priv const TEXT_CF_SPECIAL_COUNT: u64 = {stats['special_casing_entries']}u64",
        f"priv const TEXT_CF_WB_COUNT: u64 = {stats['word_break_tests']}u64",
        f"priv const TEXT_CF_SB_COUNT: u64 = {stats['sentence_break_tests']}u64",
        f"priv const TEXT_CF_COL_NI_COUNT: u64 = {stats['collation_non_ignorable_lines']}u64",
        f"priv const TEXT_CF_COL_SH_COUNT: u64 = {stats['collation_shifted_lines']}u64",
        "",
        f"priv const TEXT_CF_SPECIAL_BLOB: [u8; {len(sc_blob)}] = {_blood_bytes_literal(sc_blob)}",
        f"priv const TEXT_CF_WB_BLOB: [u8; {len(wb_blob)}] = {_blood_bytes_literal(wb_blob)}",
        f"priv const TEXT_CF_SB_BLOB: [u8; {len(sb_blob)}] = {_blood_bytes_literal(sb_blob)}",
        f"priv const TEXT_CF_COL_NI_BLOB: [u8; {len(ni_blob)}] = {_blood_bytes_literal(ni_blob)}",
        f"priv const TEXT_CF_COL_SH_BLOB: [u8; {len(sh_blob)}] = {_blood_bytes_literal(sh_blob)}",
        "",
    ]
    blood_src = "\n".join(lines)
    upstream_meta = {
        "unicode_version": pkg["unicode_version"],
        "cldr_tag": pkg["cldr_tag"],
        "cldr_commit": pkg["cldr_commit"],
        "uca_version": pkg["uca_version"],
        "snapshot_path": "tools/conformancegen/data/unicode18-text-vectors.json.gz",
        "snapshot_bytes": TEXT_VECTORS_GZ.stat().st_size,
        "snapshot_sha256": _sha256_file(TEXT_VECTORS_GZ),
        "file_sha256": pkg["file_sha256"],
    }
    return blood_src, stats, upstream_meta


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build offline Unicode 18.0.0 + CLDR 48.2 Phase 7 conformance snapshot.")
    ap.add_argument("--ucd-dir", type=Path, required=True)
    ap.add_argument("--cldr-dir", type=Path, required=True)
    args = ap.parse_args(argv)
    gz = build_snapshot_from_upstream(args.ucd_dir, args.cldr_dir)
    print(f"[phase7_vectors] wrote {TEXT_VECTORS_GZ} ({len(gz):,} B, sha256={_sha256_bytes(gz)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
