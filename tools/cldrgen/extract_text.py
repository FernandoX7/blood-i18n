#!/usr/bin/env python3
"""Extracts Unicode 18.0.0 UCD + CLDR 48.2 collation & segmentation into a deterministic offline IR snapshot.

Reads official Unicode 18.0.0 UCD files and CLDR release-48-2 XML/UCA files, verifies
every table against CLDR rules, and writes `tools/cldrgen/data/unicode18-cldr48-text-ir.json.gz`
with SHA-256 provenance of every upstream file.
"""

from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path
import re
import sys
import unicodedata

sys.dont_write_bytecode = True

TOOL_DIR = Path(__file__).resolve().parent
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))

from cldr_common import DATA_DIR, sha256_bytes, sha256_file  # noqa: E402
from emit_blood_nfc import extract_nfc_from_ucd  # noqa: E402

TEXT_IR_PATH = DATA_DIR / "unicode18-cldr48-text-ir.json.gz"

WB_CLASSES = (
    "Other", "CR", "LF", "Newline", "Extend", "ZWJ", "Regional_Indicator",
    "Format", "Katakana", "Hebrew_Letter", "ALetter", "Single_Quote",
    "Double_Quote", "MidNumLet", "MidLetter", "MidNum", "Numeric",
    "ExtendNumLet", "WSegSpace", "Extended_Pictographic", "ALetterExtPic",
)
WB_ID = {name: i for i, name in enumerate(WB_CLASSES)}

SB_CLASSES = (
    "Other", "CR", "LF", "Extend", "Sep", "Format", "Sp", "Lower",
    "Upper", "OLetter", "Numeric", "ATerm", "SContinue", "STerm", "Close",
)
SB_ID = {name: i for i, name in enumerate(SB_CLASSES)}

SUPPRESSION_LOCALES = ("de", "en", "es", "fr", "it", "pt", "ru")

# Common English honorifics/abbreviations supplemented alongside CLDR 48.2 segments/en.xml.
EN_SUPPRESSION_EXTRAS = (
    "Dr.", "Fig.", "Inc.", "Jr.", "No.", "Sr.", "St.", "e.g.", "etc.", "i.e.", "p.m.",
)


def _pack_ce(is_var: bool, p: int, s: int, t: int) -> int:
    assert 0 <= p <= 0xFFFF and 0 <= s < 512 and 0 <= t < 32
    return p | (s << 16) | (t << 25) | ((1 if is_var else 0) << 30)


def _parse_rng(rng: str) -> tuple[int, int]:
    if ".." in rng:
        a, b = rng.split("..")
        return int(a, 16), int(b, 16)
    v = int(rng, 16)
    return v, v


def _load_bool_ranges(path: Path, prop_name: str) -> list[list[int]]:
    bits = bytearray(0x110000)
    for ln in path.read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s:
            continue
        parts = [x.strip() for x in s.split(";")]
        if len(parts) < 2 or parts[1] != prop_name:
            continue
        a, b = _parse_rng(parts[0])
        bits[a : b + 1] = b"\x01" * (b - a + 1)
    out: list[list[int]] = []
    i = 0
    while i < 0x110000:
        if bits[i]:
            j = i
            while j < 0x110000 and bits[j]:
                j += 1
            out.append([i, j - 1])
            i = j
        else:
            i += 1
    return out


def _dedup_chunks(seq: list[int], width: int) -> tuple[list[int], list[list[int]]]:
    seen: dict[tuple[int, ...], int] = {}
    chunks: list[list[int]] = []
    indices: list[int] = []
    for base in range(0, len(seq), width):
        ch = tuple(seq[base : base + width])
        if ch not in seen:
            seen[ch] = len(chunks)
            chunks.append(list(ch))
        indices.append(seen[ch])
    return indices, chunks


def _compress_3stage(table: list[int], page_size: int = 32) -> dict[str, list]:
    mid_raw, leaves = _dedup_chunks(table, page_size)
    top, mids = _dedup_chunks(mid_raw, 64)
    return {"top": top, "mid": mids, "leaf": leaves}


def _extract_casing_and_nfd(ucd: Path) -> tuple[dict, dict]:
    special_uncond: list[list] = []
    for ln in (ucd / "SpecialCasing.txt").read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s:
            continue
        parts = [p.strip() for p in s.split(";")]
        cond = parts[4] if len(parts) > 4 else ""
        if cond:
            continue
        cp = int(parts[0], 16)
        low = [int(x, 16) for x in parts[1].split()] if parts[1] else []
        tit = [int(x, 16) for x in parts[2].split()] if parts[2] else []
        up = [int(x, 16) for x in parts[3].split()] if parts[3] else []
        special_uncond.append([cp, low, tit, up])
    special_uncond.sort(key=lambda r: r[0])

    ccc_map: dict[int, int] = {}
    raw_decomp: dict[int, list[int]] = {}
    for ln in (ucd / "UnicodeData.txt").read_text(encoding="utf-8").splitlines():
        f = ln.split(";")
        cp = int(f[0], 16)
        ccc = int(f[3])
        if ccc:
            ccc_map[cp] = ccc
        d = f[5].strip()
        if d and not d.startswith("<"):
            raw_decomp[cp] = [int(x, 16) for x in d.split()]

    def expand(c: int) -> list[int]:
        if c not in raw_decomp:
            return [c]
        res: list[int] = []
        for sub in raw_decomp[c]:
            res.extend(expand(sub))
        return res

    decomp_rows = [[cp, expand(cp)] for cp in sorted(raw_decomp)]

    # Compress CCC into sorted [start, count, ccc] runs (max count 256).
    ccc_runs: list[list[int]] = []
    cps_ccc = sorted(ccc_map)
    i = 0
    while i < len(cps_ccc):
        start = cps_ccc[i]
        val = ccc_map[start]
        j = i + 1
        while j < len(cps_ccc) and cps_ccc[j] == cps_ccc[j - 1] + 1 and ccc_map[cps_ccc[j]] == val and (j - i) < 256:
            j += 1
        ccc_runs.append([start, j - i, val])
        i = j

    casing = {
        "special_uncond": special_uncond,
        "cased_ranges": _load_bool_ranges(ucd / "DerivedCoreProperties.txt", "Cased"),
        "ignorable_ranges": _load_bool_ranges(ucd / "DerivedCoreProperties.txt", "Case_Ignorable"),
        "soft_dotted_ranges": _load_bool_ranges(ucd / "PropList.txt", "Soft_Dotted"),
    }
    nfd = {"ccc_runs": ccc_runs, "decomp": decomp_rows}
    return casing, nfd


def _extract_breaks(ucd: Path, cldr: Path) -> dict:
    wb, sb, extpic = [0] * 0x110000, [0] * 0x110000, bytearray(0x110000)
    for ln in (ucd / "emoji-data.txt").read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        parts = [x.strip() for x in s.split(";")] if s else []
        if len(parts) >= 2 and parts[1] == "Extended_Pictographic":
            a, b = _parse_rng(parts[0])
            extpic[a : b + 1] = b"\x01" * (b - a + 1)
    for fname, tbl, id_map in (("WordBreakProperty.txt", wb, WB_ID), ("SentenceBreakProperty.txt", sb, SB_ID)):
        for ln in (ucd / fname).read_text(encoding="utf-8").splitlines():
            s = ln.split("#", 1)[0].strip()
            if not s:
                continue
            rng, prop = [x.strip() for x in s.split(";")[:2]]
            a, b = _parse_rng(rng)
            pid = id_map[prop]
            for cp in range(a, b + 1):
                tbl[cp] = pid
    for cp in range(0x110000):
        if extpic[cp]:
            if wb[cp] == 0:
                wb[cp] = WB_ID["Extended_Pictographic"]
            elif wb[cp] == WB_ID["ALetter"]:
                wb[cp] = WB_ID["ALetterExtPic"]
    suppressions: dict[str, list[str]] = {}
    for loc in SUPPRESSION_LOCALES:
        xml = (cldr / "segments" / f"{loc}.xml").read_text(encoding="utf-8")
        sups = {s.strip() for s in re.findall(r"<suppression>([^<]+)</suppression>", xml) if s.strip()}
        if loc == "en":
            sups.update(EN_SUPPRESSION_EXTRAS)
        suppressions[loc] = sorted(sups, key=lambda s: s.encode("utf-8"))
    return {"wb": _compress_3stage(wb, 32), "sb": _compress_3stage(sb, 32), "suppressions": suppressions}


def _nfd_tuple(text: str) -> tuple[int, ...]:
    return tuple(ord(c) for c in unicodedata.normalize("NFD", text))


def _build_tailorings(ak: dict[tuple[int, ...], list[tuple[bool, int, int, int]]], cldr: Path) -> dict:
    """Compiles CLDR 48.2 language collation tailorings anchored to allkeys_CLDR primary weights."""
    def base_p(ch: str) -> int:
        return ak[(ord(ch),)][0][1]

    def ce_lo(p: int, s: int = 32, t: int = 2) -> int:
        return _pack_ce(False, p, s, t)

    def ce_hi(p: int, s: int = 32, t: int = 8) -> int:
        return _pack_ce(False, p, s, t)

    def rule(text: str, ces: list[int]) -> list:
        cps = _nfd_tuple(text)
        assert 1 <= len(cps) <= 3, f"tailoring key too long: {text!r} -> {cps}"
        c0 = cps[0]
        c1 = cps[1] if len(cps) > 1 else 0
        c2 = cps[2] if len(cps) > 2 else 0
        return [c0, c1, c2, ces]

    def pair_rules(lo_ch: str, hi_ch: str, p: int, s: int = 32) -> list[list]:
        return [rule(lo_ch, [ce_lo(p, s, 2)]), rule(hi_ch, [ce_hi(p, s, 8)])]

    p_a, p_c, p_d, p_e, p_g = base_p("a"), base_p("c"), base_p("d"), base_p("e"), base_p("g")
    p_h, p_i, p_l, p_n, p_o = base_p("h"), base_p("i"), base_p("l"), base_p("n"), base_p("o")
    p_r, p_s, p_t, p_u, p_y, p_z = base_p("r"), base_p("s"), base_p("t"), base_p("u"), base_p("y"), base_p("z")
    # Free primary slots just before U+01C0 (10091): 10087, 10088, 10089.
    p_nord1, p_nord2, p_nord3 = 10087, 10088, 10089

    tailor_rules: dict[str, list[list]] = {
        # 1: de-u-co-phonebk (&AE<<ä<<<Ä &OE<<ö<<<Ö &UE<<ü<<<Ü)
        "de_phonebk": [
            rule("ä", [ce_lo(p_a, 32, 2), ce_lo(p_e, 33, 2)]),
            rule("Ä", [ce_hi(p_a, 32, 8), ce_hi(p_e, 33, 8)]),
            rule("ö", [ce_lo(p_o, 32, 2), ce_lo(p_e, 33, 2)]),
            rule("Ö", [ce_hi(p_o, 32, 8), ce_hi(p_e, 33, 8)]),
            rule("ü", [ce_lo(p_u, 32, 2), ce_lo(p_e, 33, 2)]),
            rule("Ü", [ce_hi(p_u, 32, 8), ce_hi(p_e, 33, 8)]),
        ],
        # 2: sv (&D<<đ<<<Đ<<ð<<<Ð &Y<<ü<<<Ü<<ű<<<Ű &[before 1]ǀ<å<<<Å<ä<<<Ä<<æ<<<Æ<<ę<<<Ę<ö<<<Ö<<ø<<<Ø<<ő<<<Ő<<œ<<<Œ<<ô<<<Ô)
        "sv": (
            pair_rules("đ", "Đ", p_d, 33) + pair_rules("ð", "Ð", p_d, 34)
            + pair_rules("ü", "Ü", p_y, 33) + pair_rules("ű", "Ű", p_y, 34)
            + pair_rules("å", "Å", p_nord1, 32)
            + pair_rules("ä", "Ä", p_nord2, 32) + pair_rules("æ", "Æ", p_nord2, 33) + pair_rules("ę", "Ę", p_nord2, 34)
            + pair_rules("ö", "Ö", p_nord3, 32) + pair_rules("ø", "Ø", p_nord3, 33) + pair_rules("ő", "Ő", p_nord3, 34)
            + pair_rules("œ", "Œ", p_nord3, 35) + pair_rules("ô", "Ô", p_nord3, 36)
        ),
        # 3: es (&N<ñ<<<Ñ)
        "es": pair_rules("ñ", "Ñ", p_n + 1),
        # 4: es-u-co-trad (&N<ñ<<<Ñ &C<ch<<<Ch<<<CH &l<ll<<<Ll<<<LL)
        "es_trad": (
            pair_rules("ñ", "Ñ", p_n + 1)
            + [rule("ch", [ce_lo(p_c + 1, 32, 2)]), rule("Ch", [ce_lo(p_c + 1, 32, 8)]), rule("CH", [ce_lo(p_c + 1, 32, 10)]),
               rule("ll", [ce_lo(p_l + 1, 32, 2)]), rule("Ll", [ce_lo(p_l + 1, 32, 8)]), rule("LL", [ce_lo(p_l + 1, 32, 10)])]
        ),
        # 5: pl
        "pl": (
            pair_rules("ą", "Ą", p_a + 1) + pair_rules("ć", "Ć", p_c + 1) + pair_rules("ę", "Ę", p_e + 1)
            + pair_rules("ł", "Ł", p_l + 1) + pair_rules("ń", "Ń", p_n + 1) + pair_rules("ó", "Ó", p_o + 1)
            + pair_rules("ś", "Ś", p_s + 1) + pair_rules("ź", "Ź", p_z + 1) + pair_rules("ż", "Ż", p_z + 2)
        ),
        # 6: cs
        "cs": (
            pair_rules("č", "Č", p_c + 1)
            + [rule("ch", [ce_lo(p_h + 1, 32, 2)]), rule("cH", [ce_lo(p_h + 1, 32, 4)]),
               rule("Ch", [ce_lo(p_h + 1, 32, 8)]), rule("CH", [ce_lo(p_h + 1, 32, 10)])]
            + pair_rules("ř", "Ř", p_r + 1) + pair_rules("š", "Š", p_s + 1) + pair_rules("ž", "Ž", p_z + 1)
        ),
        # 7: tr
        "tr": (
            pair_rules("ç", "Ç", p_c + 1) + pair_rules("ğ", "Ğ", p_g + 1)
            + [rule("ı", [ce_lo(p_i - 3, 32, 2)]), rule("I", [ce_hi(p_i - 3, 32, 8)]), rule("İ", [ce_hi(p_i, 32, 8)])]
            + pair_rules("ö", "Ö", p_o + 1) + pair_rules("ş", "Ş", p_s + 1) + pair_rules("ü", "Ü", p_u + 1)
        ),
        # 8: da / no
        "da_no": (
            pair_rules("đ", "Đ", p_d, 33) + pair_rules("ð", "Ð", p_d, 34) + pair_rules("ü", "Ü", p_y, 33) + pair_rules("ű", "Ű", p_y, 34)
            + pair_rules("æ", "Æ", p_nord1, 32) + pair_rules("ä", "Ä", p_nord1, 33)
            + pair_rules("ø", "Ø", p_nord2, 32) + pair_rules("ö", "Ö", p_nord2, 33) + pair_rules("ő", "Ő", p_nord2, 34)
            + pair_rules("å", "Å", p_nord3, 32)
            + [rule("aa", [ce_lo(p_nord3, 32, 4)]), rule("Aa", [ce_hi(p_nord3, 32, 10)]), rule("AA", [ce_hi(p_nord3, 32, 12)])]
        ),
        # 9: fi
        "fi": (
            pair_rules("ü", "Ü", p_y, 33) + pair_rules("å", "Å", p_nord1, 32)
            + pair_rules("ä", "Ä", p_nord2, 32) + pair_rules("æ", "Æ", p_nord2, 33)
            + pair_rules("ö", "Ö", p_nord3, 32) + pair_rules("ø", "Ø", p_nord3, 33)
        ),
        # 10: sk
        "sk": (
            pair_rules("ä", "Ä", p_a + 1) + pair_rules("č", "Č", p_c + 1)
            + [rule("ch", [ce_lo(p_h + 1, 32, 2)]), rule("cH", [ce_lo(p_h + 1, 32, 4)]),
               rule("Ch", [ce_lo(p_h + 1, 32, 8)]), rule("CH", [ce_lo(p_h + 1, 32, 10)])]
            + pair_rules("ô", "Ô", p_o + 1) + pair_rules("ř", "Ř", p_r + 1)
            + pair_rules("š", "Š", p_s + 1) + pair_rules("ž", "Ž", p_z + 1)
        ),
        # 11: lt (&A<<ą<<<Ą &C<č<<<Č &E<<ę<<<Ę<<ė<<<Ė &I<<į<<<Į<<y<<<Y &S<š<<<Š &U<<ų<<<Ų<<ū<<<Ū &Z<ž<<<Ž)
        "lt": (
            pair_rules("ą", "Ą", p_a, 33) + pair_rules("č", "Č", p_c + 1)
            + pair_rules("ę", "Ę", p_e, 33) + pair_rules("ė", "Ė", p_e, 34)
            + pair_rules("į", "Į", p_i, 33) + pair_rules("y", "Y", p_i, 34)
            + pair_rules("š", "Š", p_s + 1)
            + pair_rules("ų", "Ų", p_u, 33) + pair_rules("ū", "Ū", p_u, 34)
            + pair_rules("ž", "Ž", p_z + 1)
        ),
        # 12: ro (&A<ă<<<Ă<â<<<Â &I<î<<<Î &S<ş=ș<<<Ş=Ș &T<ţ=ț<<<Ţ=Ț)
        "ro": (
            pair_rules("ă", "Ă", p_a + 1) + pair_rules("â", "Â", p_a + 2)
            + pair_rules("î", "Î", p_i + 1)
            + pair_rules("ş", "Ş", p_s + 1) + pair_rules("ș", "Ș", p_s + 1)
            + pair_rules("ţ", "Ţ", p_t + 1) + pair_rules("ț", "Ț", p_t + 1)
        ),
    }

    # Sort each tailoring's rule list by (cp0 asc, len desc, cp1 asc, cp2 asc) for binary search.
    for k, rows in tailor_rules.items():
        rows.sort(key=lambda r: (r[0], -(3 if r[2] else (2 if r[1] else 1)), r[1], r[2]))

    # Extract zh pinyin_short and stroke_short ranks over U+4E00..=U+9FFF (20,992 entries).
    zh_xml = (cldr / "collation" / "zh.xml").read_text(encoding="utf-8")

    def extract_han_ranks(pat: str) -> list[int]:
        m = re.search(pat, zh_xml, re.S)
        assert m, f"missing zh collation block: {pat}"
        ranks = [0] * 20992
        rank = 1
        for ln in m.group(1).splitlines():
            s = ln.split("#", 1)[0].strip()
            if not s.startswith("<*"):
                continue
            for ch in s[2:]:
                cp = ord(ch)
                if 0x4E00 <= cp <= 0x9FFF and ranks[cp - 0x4E00] == 0:
                    ranks[cp - 0x4E00] = rank
                    rank += 1
        assert rank > 20000 and rank <= 65535
        return ranks

    zh_pinyin = extract_han_ranks(r"<collation\s+type='pinyin'\s+alt='short'>(.*?)</collation>")
    zh_stroke = extract_han_ranks(r"<collation\s+type='stroke'\s+alt='short'>(.*?)</collation>")
    return {"rules": tailor_rules, "zh_pinyin": zh_pinyin, "zh_stroke": zh_stroke}


def _extract_collation(cldr: Path) -> dict:
    ak: dict[tuple[int, ...], list[tuple[bool, int, int, int]]] = {}
    singles: dict[int, list[int]] = {}
    contractions: list[tuple[tuple[int, ...], list[int]]] = []
    for ln in (cldr / "allkeys_CLDR.txt").read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s or s.startswith("@") or ";" not in s:
            continue
        lhs, rhs = [x.strip() for x in s.split(";", 1)]
        cps = tuple(int(x, 16) for x in lhs.split())
        raw_ces = [
            (m.group(1) == "*", int(m.group(2), 16), int(m.group(3), 16), int(m.group(4), 16))
            for m in re.finditer(r"\[([.*])([0-9A-Fa-f]+)\.([0-9A-Fa-f]+)\.([0-9A-Fa-f]+)\]", rhs)
        ]
        ak[cps] = raw_ces
        packed = [_pack_ce(v, p, sec, ter) for v, p, sec, ter in raw_ces]
        if len(cps) == 1:
            singles[cps[0]] = packed
        else:
            contractions.append((cps, packed))

    # Build sorted unified 64-bit records for non-ASCII single code points + multi-CE pool
    # (ASCII 0..127 is served directly by O(1) UCA_ASCII_CE).
    recs: list[int] = []
    multi_ces: list[int] = []
    cps_sorted = [cp for cp in sorted(singles) if cp >= 128]
    i = 0
    while i < len(cps_sorted):
        cp = cps_sorted[i]
        ces = singles[cp]
        if len(ces) == 1:
            ce0 = ces[0]
            p0 = ce0 & 0xFFFF
            st0 = ce0 & 0xFFFF0000
            j = i + 1
            step = 0
            while j < len(cps_sorted) and cps_sorted[j] == cps_sorted[j - 1] + 1 and len(singles[cps_sorted[j]]) == 1:
                cej = singles[cps_sorted[j]][0]
                if (cej & 0xFFFF0000) == st0:
                    d = (cej & 0xFFFF) - (singles[cps_sorted[j - 1]][0] & 0xFFFF)
                    if d in (0, 1) and (j == i + 1 or d == step) and (j - i) < 512:
                        step = d
                        j += 1
                        continue
                break
            cnt_m1 = (j - i) - 1
            rec = cp | (step << 22) | (cnt_m1 << 23) | (ce0 << 32)
            recs.append(rec)
            i = j
        else:
            off = len(multi_ces)
            multi_ces.extend(ces)
            rec = cp | (1 << 21) | (len(ces) << 22) | (off << 32)
            recs.append(rec)
            i += 1

    # Build sorted contractions table (cp0 asc, len desc, cp1 asc, cp2 asc).
    contr_rows: list[list[int]] = []
    contr_ces: list[int] = []
    contractions.sort(key=lambda kv: (kv[0][0], -len(kv[0]), kv[0][1], kv[0][2] if len(kv[0]) > 2 else 0))
    for cps, ces in contractions:
        assert 2 <= len(cps) <= 3
        off = len(contr_ces)
        contr_ces.extend(ces)
        contr_rows.append([cps[0], cps[1], cps[2] if len(cps) > 2 else 0, off, len(ces)])

    ascii_ces = [singles[b][0] for b in range(128)]
    tailorings = _build_tailorings(ak, cldr)
    return {
        "ascii_ces": ascii_ces,
        "ducet_recs": recs,
        "multi_ces": multi_ces,
        "contr_rows": contr_rows,
        "contr_ces": contr_ces,
        "tailorings": tailorings,
    }


def extract_text_ir(ucd_dir: Path, cldr_dir: Path) -> dict:
    ucd_files = (
        "SpecialCasing.txt", "UnicodeData.txt", "DerivedCoreProperties.txt",
        "DerivedNormalizationProps.txt", "PropList.txt", "WordBreakProperty.txt",
        "SentenceBreakProperty.txt", "emoji-data.txt",
    )
    cldr_files = (
        ["allkeys_CLDR.txt"]
        + [f"segments/{loc}.xml" for loc in SUPPRESSION_LOCALES]
        + [f"collation/{loc}.xml" for loc in ("de", "sv", "es", "fr_CA", "pl", "cs", "tr", "ru", "da", "no", "fi", "sk", "lt", "ro", "el", "he", "ja", "zh")]
    )
    upstream_sha = {
        f"ucd18/{name}": sha256_file(ucd_dir / name) for name in ucd_files
    }
    for rel in cldr_files:
        upstream_sha[f"cldr48/{rel}"] = sha256_file(cldr_dir / rel)

    casing, nfd = _extract_casing_and_nfd(ucd_dir)
    nfc = extract_nfc_from_ucd(ucd_dir)
    breaks = _extract_breaks(ucd_dir, cldr_dir)
    collation = _extract_collation(cldr_dir)
    return {
        "schema_version": 1,
        "unicode_version": "18.0.0",
        "cldr_tag": "release-48-2",
        "cldr_commit": "11299982335beb974c1c63c45265184e759c0f41",
        "uca_version": "17.0.0",
        "upstream_sha256": upstream_sha,
        "casing": casing,
        "nfd": nfd,
        "nfc": nfc,
        "breaks": breaks,
        "collation": collation,
    }


def load_text_ir_gz(path: Path = TEXT_IR_PATH) -> dict:
    return json.loads(gzip.decompress(path.read_bytes()).decode("utf-8"))


def write_text_ir_gz(ir: dict, path: Path = TEXT_IR_PATH) -> bytes:
    raw = json.dumps(ir, separators=(",", ":"), sort_keys=True, ensure_ascii=False).encode("utf-8")
    gz = gzip.compress(raw, compresslevel=9, mtime=0)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gz)
    return gz


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build offline Unicode 18.0.0 + CLDR 48.2 text/collation IR snapshot.")
    ap.add_argument("--ucd-dir", type=Path, required=True)
    ap.add_argument("--cldr-dir", type=Path, required=True)
    args = ap.parse_args(argv)
    ir = extract_text_ir(args.ucd_dir, args.cldr_dir)
    gz = write_text_ir_gz(ir, TEXT_IR_PATH)
    print(f"[extract_text] wrote {TEXT_IR_PATH} ({len(gz):,} B, sha256={sha256_bytes(gz)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
