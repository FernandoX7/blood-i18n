"""Compact, independently tree-shakeable Blood emitters for Unicode 18.0.0 casing, UAX #29 breaks, and CLDR 48.2 UCA collation."""

from __future__ import annotations

import struct
import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_lang_u64,
    pack_qual_u32,
    pack_u16_le,
    pack_u32_le,
)

TAILOR_ORDER = (
    "de_phonebk", "sv", "es", "es_trad", "pl", "cs",
    "tr", "da_no", "fi", "sk", "lt", "ro",
)

# Section 15 BDAT collation tailoring profiles: (lang, qual, co, tailor_id, flags, reorder).
# flags: bit 0 = backwards_secondary, bits 1..2 = default_case_first (1=Upper, 2=Lower).
# reorder: 0=None, 1=Cyrl, 2=Grek, 3=Hebr, 4=Ja(Latn,Kana,Hani), 5=Hani.
BDAT_COLLATION_PROFILES = (
    ("az", "", "", 7, 0, 0),
    ("cs", "", "", 6, 0, 0),
    ("da", "", "", 8, 2, 0),
    ("de", "", "phonebk", 1, 0, 0),
    ("de", "", "search", 1, 0, 0),
    ("el", "", "", 0, 0, 2),
    ("es", "", "", 3, 0, 0),
    ("es", "", "trad", 4, 0, 0),
    ("fi", "", "", 9, 0, 0),
    ("fr", "CA", "", 0, 1, 0),
    ("he", "", "", 0, 0, 3),
    ("ja", "", "", 0, 0, 4),
    ("lt", "", "", 11, 0, 0),
    ("nb", "", "", 8, 0, 0),
    ("nn", "", "", 8, 0, 0),
    ("no", "", "", 8, 0, 0),
    ("pl", "", "", 5, 0, 0),
    ("ro", "", "", 12, 0, 0),
    ("ru", "", "", 0, 0, 1),
    ("sk", "", "", 10, 0, 0),
    ("sv", "", "", 2, 0, 0),
    ("tr", "", "", 7, 0, 0),
    ("zh", "", "", 13, 0, 5),
    ("zh", "", "pinyin", 13, 0, 5),
    ("zh", "", "stroke", 14, 0, 5),
    ("zh", "HK", "", 14, 0, 5),
    ("zh", "Hant", "", 14, 0, 5),
    ("zh", "TW", "", 14, 0, 5),
)


def build_bdat_collation_section(allowed: set[str] | None) -> tuple[bytes, int]:
    """Builds Section 15 (24 B/entry: lang:u64, qual:u32, co:u64, tid:u8, flags:u8, reorder:u8, pad:u8)."""
    rows: list[tuple[tuple[int, int, int], bytes]] = []
    for lang, qual, co, tid, flags, reorder in BDAT_COLLATION_PROFILES:
        tag = f"{lang}-{qual}" if qual else lang
        if allowed is not None and tag not in allowed and lang not in allowed:
            continue
        lr = pack_lang_u64(lang)
        qr = pack_qual_u32(qual) if qual else 0
        cr = pack_lang_u64(co) if co else 0
        rec = struct.pack("<QIQBBBB", lr, qr, cr, tid, flags, reorder, 0)
        assert len(rec) == 24
        rows.append(((lr, qr, cr), rec))
    rows.sort(key=lambda kv: kv[0])
    return b"".join(r for _, r in rows), len(rows)


def _pack_u24_le(v: int) -> bytes:
    return bytes([v & 0xFF, (v >> 8) & 0xFF, (v >> 16) & 0xFF])


def _pack_ranges_u24(ranges: list[list[int]]) -> bytes:
    buf = bytearray()
    for a, b in ranges:
        buf.extend(_pack_u24_le(a))
        buf.extend(_pack_u24_le(b))
    return bytes(buf)


def render_unicode_casing_blood(text_ir: dict) -> str:
    """Emits `data/unicode_casing.blood` (Unicode 18.0.0 SpecialCasing, Cased, Case_Ignorable, Soft_Dotted, CCC)."""
    casing = text_ir["casing"]
    nfd = text_ir["nfd"]

    pool = StringPool()
    spec_strs: list[tuple[int, str, str, str]] = []
    for cp, low, tit, up in casing["special_uncond"]:
        ls = "".join(chr(c) for c in low)
        ts = "".join(chr(c) for c in tit)
        us = "".join(chr(c) for c in up)
        pool.add(ls)
        pool.add(ts)
        pool.add(us)
        spec_strs.append((cp, ls, ts, us))
    pool.pack()
    spec_buf = bytearray()
    for cp, ls, ts, us in spec_strs:
        lo, ll = pool.ref(ls)
        to, tl = pool.ref(ts)
        uo, ul = pool.ref(us)
        assert ll <= 255 and tl <= 255 and ul <= 255
        spec_buf.extend(
            pack_u32_le(cp)
            + pack_u16_le(lo) + bytes([ll])
            + pack_u16_le(to) + bytes([tl])
            + pack_u16_le(uo) + bytes([ul])
        )
    spec_pool = pool.raw_bytes()
    cased_tbl = _pack_ranges_u24(casing["cased_ranges"])
    ign_tbl = _pack_ranges_u24(casing["ignorable_ranges"])
    sd_tbl = _pack_ranges_u24(casing["soft_dotted_ranges"])

    ccc_buf = bytearray()
    prev_end = 0x0300
    for start, count, val in nfd["ccc_runs"]:
        delta = start - prev_end
        has_cnt = 1 if count > 1 else 0
        if 0 <= delta < 126:
            ccc_buf.append((has_cnt << 7) | delta)
        elif 0 <= delta <= 0xFFFF:
            ccc_buf.append((has_cnt << 7) | 126)
            ccc_buf.extend(pack_u16_le(delta))
        else:
            ccc_buf.append((has_cnt << 7) | 127)
            ccc_buf.extend(_pack_u24_le(start))
        if has_cnt:
            ccc_buf.append(count - 1)
        ccc_buf.append(val)
        prev_end = start + count
    ccc_tbl = bytes(ccc_buf)
    # Self-verify CCC delta stream lossless round-trip
    _dec_ccc: list[list[int]] = []
    _p, _pe = 0, 0x0300
    while _p < len(ccc_tbl):
        _h = ccc_tbl[_p]; _p += 1
        _hc = _h >> 7; _dc = _h & 0x7F
        if _dc < 126:
            _st = _pe + _dc
        elif _dc == 126:
            _st = _pe + int.from_bytes(ccc_tbl[_p : _p + 2], "little"); _p += 2
        else:
            _st = ccc_tbl[_p] | (ccc_tbl[_p + 1] << 8) | (ccc_tbl[_p + 2] << 16); _p += 3
        _cnt = (ccc_tbl[_p] + 1) if _hc else 1
        if _hc:
            _p += 1
        _cv = ccc_tbl[_p]; _p += 1
        _dec_ccc.append([_st, _cnt, _cv])
        _pe = _st + _cnt
    assert _dec_ccc == nfd["ccc_runs"], "CCC delta stream roundtrip mismatch"

    n_spec = len(casing["special_uncond"])
    n_cased = len(casing["cased_ranges"])
    n_ign = len(casing["ignorable_ranges"])
    n_sd = len(casing["soft_dotted_ranges"])
    n_ccc = len(nfd["ccc_runs"])

    lines = [
        f"/// @generated by tools/cldrgen from Unicode {text_ir['unicode_version']} UCD. DO NOT EDIT.",
        f"/// Tree-shakeable SpecialCasing ({n_spec}), Cased ({n_cased}), Case_Ignorable ({n_ign}), Soft_Dotted ({n_sd}), CCC ({n_ccc} runs).",
        "namespace i18n",
        "",
        f"priv const CASING_SPECIAL_TBL: [u8; {len(spec_buf)}] = {format_blood_bytes_literal(bytes(spec_buf))}",
        f"priv const CASING_SPECIAL_POOL: [u8; {len(spec_pool)}] = {format_blood_bytes_literal(spec_pool)}",
        f"priv const CASING_CASED_TBL: [u8; {len(cased_tbl)}] = {format_blood_bytes_literal(cased_tbl)}",
        f"priv const CASING_IGN_TBL: [u8; {len(ign_tbl)}] = {format_blood_bytes_literal(ign_tbl)}",
        f"priv const CASING_SOFT_DOTTED_TBL: [u8; {len(sd_tbl)}] = {format_blood_bytes_literal(sd_tbl)}",
        f"priv const UNICODE_CCC_TBL: [u8; {len(ccc_tbl)}] = {format_blood_bytes_literal(ccc_tbl)}",
        "",
        "priv fn read_u24_le(buf: [u8], off: u64) -> u32 {",
        "    buf[off].to_u32() | (buf[off + 1u64].to_u32() << 8u32) | (buf[off + 2u64].to_u32() << 16u32)",
        "}",
        "",
        "priv fn u24_range_contains(tbl: [u8], count: u64, cp: u32) -> bool {",
        "    let lo = 0u64; let hi = count",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 6u64",
        "        let a = read_u24_le(tbl, off)",
        "        let b = read_u24_le(tbl, off + 3u64)",
        "        if cp < a { hi = mid } else if cp > b { lo = mid + 1u64 } else { return true }",
        "    }",
        "    false",
        "}",
        "",
        "priv fn unicode_is_cased(cp: u32) -> bool {",
        "    if cp < 128u32 { return (cp >= 65u32 && cp <= 90u32) || (cp >= 97u32 && cp <= 122u32) }",
        f"    u24_range_contains(CASING_CASED_TBL, {n_cased}u64, cp)",
        "}",
        "",
        "priv fn unicode_is_case_ignorable(cp: u32) -> bool {",
        "    if cp == 39u32 || cp == 46u32 || cp == 58u32 { return true }",
        "    if cp < 128u32 { return false }",
        f"    u24_range_contains(CASING_IGN_TBL, {n_ign}u64, cp)",
        "}",
        "",
        "priv fn unicode_is_soft_dotted(cp: u32) -> bool {",
        "    if cp == 105u32 || cp == 106u32 { return true }",
        "    if cp < 128u32 { return false }",
        f"    u24_range_contains(CASING_SOFT_DOTTED_TBL, {n_sd}u64, cp)",
        "}",
        "",
        "priv fn unicode_ccc(cp: u32) -> u8 {",
        "    if cp < 0x0300u32 { return 0u8 }",
        "    let pos = 0u64; let prev_end = 0x0300u32",
        f"    let n = {len(ccc_tbl)}u64",
        "    while pos < n {",
        "        let h = UNICODE_CCC_TBL[pos]; pos = pos + 1u64",
        "        let dc = h & 0x7Fu8",
        "        let start: u32 = if dc < 126u8 { prev_end + dc.to_u32() }",
        "            else if dc == 126u8 { let v = prev_end + read_u16_le(UNICODE_CCC_TBL, pos).to_u32(); pos = pos + 2u64; v }",
        "            else { let v = read_u24_le(UNICODE_CCC_TBL, pos); pos = pos + 3u64; v }",
        "        let cnt: u32 = if (h & 0x80u8) != 0u8 { let c = UNICODE_CCC_TBL[pos].to_u32() + 1u32; pos = pos + 1u64; c } else { 1u32 }",
        "        let val = UNICODE_CCC_TBL[pos]; pos = pos + 1u64",
        "        if cp < start { return 0u8 }",
        "        prev_end = start + cnt",
        "        if cp < prev_end { return val }",
        "    }",
        "    0u8",
        "}",
        "",
        "priv fn unicode_special_casing_span(cp: u32, mode: u8) -> Option<(u64, u64)> {",
        "    if cp < 0x00DFu32 { return .None }",
        f"    let lo = 0u64; let hi = {n_spec}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 13u64",
        "        let cur = read_u32_le(CASING_SPECIAL_TBL, off)",
        "        if cur == cp {",
        "            let foff = off + 4u64 + mode.to_u64() * 3u64",
        "            return .Some((read_u16_le(CASING_SPECIAL_TBL, foff).to_u64(), CASING_SPECIAL_TBL[foff + 2u64].to_u64()))",
        "        }",
        "        if cur < cp { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
    ]
    return "\n".join(lines)


def render_unicode_break_blood(text_ir: dict) -> str:
    """Emits `data/unicode_break.blood` (Unicode 18.0.0 UAX #29 WB/SB 3-stage tables + CLDR 48.2 suppressions)."""
    br = text_ir["breaks"]
    wb = br["wb"]
    sb = br["sb"]

    wb_top = bytes(wb["top"])
    wb_mid = b"".join(pack_u16_le(v) for row in wb["mid"] for v in row)
    wb_leaf = bytes(v for row in wb["leaf"] for v in row)

    sb_top = bytes(sb["top"])
    sb_mid = b"".join(pack_u16_le(v) for row in sb["mid"] for v in row)
    sb_leaf_buf = bytearray()
    for row in sb["leaf"]:
        for i in range(0, len(row), 2):
            sb_leaf_buf.append((row[i] & 0x0F) | ((row[i + 1] & 0x0F) << 4))
    sb_leaf = bytes(sb_leaf_buf)

    sup_pool = StringPool()
    sup_locs = sorted(br["suppressions"].keys())
    for loc in sup_locs:
        for tok in br["suppressions"][loc]:
            sup_pool.add(tok)
    sup_pool.pack()
    sup_idx = bytearray()
    sup_recs = bytearray()
    sup_count = 0
    for loc in sup_locs:
        l3 = pack_lang3_u32(loc)
        s0 = sup_count
        for tok in br["suppressions"][loc]:
            so, sl = sup_pool.ref(tok)
            assert sl <= 255
            sup_recs.extend(pack_u16_le(so) + bytes([sl]))
            sup_count += 1
        sup_idx.extend(
            bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
            + pack_u16_le(s0) + pack_u16_le(sup_count)
        )
    sup_strs = sup_pool.raw_bytes()

    lines = [
        f"/// @generated by tools/cldrgen from Unicode {text_ir['unicode_version']} UAX #29 & CLDR {CLDR_VERSION}. DO NOT EDIT.",
        f"/// Independently tree-shakeable WB ({len(wb_top)+len(wb_mid)+len(wb_leaf)} B), SB ({len(sb_top)+len(sb_mid)+len(sb_leaf)} B), and {sup_count} suppressions.",
        "namespace i18n",
        "",
        f"priv const WB_TOP: [u8; {len(wb_top)}] = {format_blood_bytes_literal(wb_top)}",
        f"priv const WB_MID: [u8; {len(wb_mid)}] = {format_blood_bytes_literal(wb_mid)}",
        f"priv const WB_LEAF: [u8; {len(wb_leaf)}] = {format_blood_bytes_literal(wb_leaf)}",
        f"priv const SB_TOP: [u8; {len(sb_top)}] = {format_blood_bytes_literal(sb_top)}",
        f"priv const SB_MID: [u8; {len(sb_mid)}] = {format_blood_bytes_literal(sb_mid)}",
        f"priv const SB_LEAF: [u8; {len(sb_leaf)}] = {format_blood_bytes_literal(sb_leaf)}",
        f"priv const SB_SUP_IDX: [u8; {len(sup_idx)}] = {format_blood_bytes_literal(bytes(sup_idx))}",
        f"priv const SB_SUP_RECS: [u8; {len(sup_recs)}] = {format_blood_bytes_literal(bytes(sup_recs))}",
        f"priv const SB_SUP_POOL: [u8; {len(sup_strs)}] = {format_blood_bytes_literal(sup_strs)}",
        "",
        "priv fn unicode_word_break_class(cp: u32) -> u8 {",
        "    if cp > 0x10FFFFu32 { return 0u8 }",
        "    let c = cp.to_u64()",
        "    let top = WB_TOP[c >> 11u64].to_u64()",
        "    let mid_off = (top * 64u64 + ((c >> 5u64) & 63u64)) * 2u64",
        "    let leaf = read_u16_le(WB_MID, mid_off).to_u64()",
        "    WB_LEAF[leaf * 32u64 + (c & 31u64)]",
        "}",
        "",
        "priv fn unicode_sentence_break_class(cp: u32) -> u8 {",
        "    if cp > 0x10FFFFu32 { return 0u8 }",
        "    let c = cp.to_u64()",
        "    let top = SB_TOP[c >> 11u64].to_u64()",
        "    let mid_off = (top * 64u64 + ((c >> 5u64) & 63u64)) * 2u64",
        "    let leaf = read_u16_le(SB_MID, mid_off).to_u64()",
        "    let lane = c & 31u64",
        "    let b = SB_LEAF[leaf * 16u64 + (lane >> 1u64)]",
        "    if (lane & 1u64) == 0u64 { b & 0x0Fu8 } else { b >> 4u8 }",
        "}",
        "",
        "priv fn cldr_sb_sup_range(lang: Language) -> (u64, u64) {",
        "    let .Some(k1) = lang_to_key24(lang) else { return (0u64, 0u64) }",
        f"    let lo = 0u64; let hi = {len(sup_locs)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 7u64",
        "        let cl = read_u24_be(SB_SUP_IDX, off)",
        "        if cl == k1 { return (read_u16_le(SB_SUP_IDX, off + 3u64).to_u64(), read_u16_le(SB_SUP_IDX, off + 5u64).to_u64()) }",
        "        if cl < k1 { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_is_sentence_suppression(lang: Language, raw: [u8], start: u64, len: u64) -> bool {",
        "    let (s0, e0) = cldr_sb_sup_range(lang)",
        "    if s0 >= e0 || len == 0u64 || len > 32u64 { return false }",
        "    let lo = s0; let hi = e0",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let roff = mid * 3u64",
        "        let poff = read_u16_le(SB_SUP_RECS, roff).to_u64()",
        "        let plen = SB_SUP_RECS[roff + 2u64].to_u64()",
        "        let ord = bytes_cmp_pool(raw, start, len, SB_SUP_POOL, poff, plen)",
        "        if ord == 0i32 { return true }",
        "        if ord > 0i32 { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    false",
        "}",
        "",
    ]
    return "\n".join(lines)


def render_cldr_collation_blood(text_ir: dict) -> str:
    """Emits `data/cldr_collation.blood` (CLDR 48.2 DUCET, contractions, NFD decompositions, and tailorings)."""
    col = text_ir["collation"]
    nfd = text_ir["nfd"]

    ascii_items = ", ".join(f"0x{v:08X}u32" for v in col["ascii_ces"])
    # Drop unreachable ASCII entries (< 128, handled by UCA_ASCII_CE), trimming any run crossing 128.
    filtered_ducet: list[int] = []
    for rec in col["ducet_recs"]:
        cp = rec & 0x1FFFFF
        is_multi = (rec >> 21) & 1
        if is_multi:
            if cp >= 128:
                filtered_ducet.append(rec)
        else:
            cnt_m1 = (rec >> 23) & 0x1FF
            end_cp = cp + cnt_m1
            if end_cp < 128:
                continue
            if cp < 128:
                step = (rec >> 22) & 1
                base_ce = (rec >> 32) & 0xFFFFFFFF
                shift = 128 - cp
                new_ce = base_ce + shift * step
                new_cnt_m1 = end_cp - 128
                rec = 128 | (step << 22) | (new_cnt_m1 << 23) | (new_ce << 32)
            filtered_ducet.append(rec)
    ducet_recs = b"".join(struct.pack("<Q", v) for v in filtered_ducet)
    multi_ces = b"".join(struct.pack("<I", v) for v in col["multi_ces"])
    contr_recs = b"".join(
        _pack_u24_le(r[0]) + _pack_u24_le(r[1]) + _pack_u24_le(r[2]) + pack_u16_le(r[3]) + bytes([r[4]])
        for r in col["contr_rows"]
    )
    contr_ces = b"".join(struct.pack("<I", v) for v in col["contr_ces"])

    nfd_keys = bytearray()
    nfd_vals = bytearray()
    v_idx = 0
    for cp, seq in nfd["decomp"]:
        nfd_keys.extend(_pack_u24_le(cp) + pack_u16_le(v_idx) + bytes([len(seq)]))
        for sub in seq:
            nfd_vals.extend(_pack_u24_le(sub))
            v_idx += 1

    # Pack tailoring rules (ID 1..12 matching TAILOR_ORDER).
    t_rules_map = col["tailorings"]["rules"]
    t_idx = bytearray()
    t_recs = bytearray()
    t_ces = bytearray()
    t_rec_cnt = 0
    t_ce_cnt = 0
    for name in TAILOR_ORDER:
        s0 = t_rec_cnt
        for c0, c1, c2, ces in t_rules_map[name]:
            t_recs.extend(_pack_u24_le(c0) + _pack_u24_le(c1) + _pack_u24_le(c2) + pack_u16_le(t_ce_cnt) + bytes([len(ces)]))
            for ce in ces:
                t_ces.extend(struct.pack("<I", ce))
                t_ce_cnt += 1
            t_rec_cnt += 1
        t_idx.extend(pack_u16_le(s0) + pack_u16_le(t_rec_cnt))

    n_ducet = len(filtered_ducet)
    n_contr = len(col["contr_rows"])
    n_nfd = len(nfd["decomp"])

    lines = [
        f"/// @generated by tools/cldrgen from CLDR {CLDR_VERSION} allkeys_CLDR (UCA {text_ir['uca_version']}) & Unicode {text_ir['unicode_version']}. DO NOT EDIT.",
        f"/// Tree-shakeable DUCET ({n_ducet} recs, {len(col['multi_ces'])} multi CEs, {n_contr} contractions), NFD ({n_nfd}), and {len(TAILOR_ORDER)} tailorings.",
        "namespace i18n",
        "",
        f"priv const UCA_ASCII_CE: [u32; 128] = [{ascii_items}]",
        f"priv const UCA_DUCET_RECS: [u8; {len(ducet_recs)}] = {format_blood_bytes_literal(ducet_recs)}",
        f"priv const UCA_MULTI_CES: [u8; {len(multi_ces)}] = {format_blood_bytes_literal(multi_ces)}",
        f"priv const UCA_CONTR_RECS: [u8; {len(contr_recs)}] = {format_blood_bytes_literal(contr_recs)}",
        f"priv const UCA_CONTR_CES: [u8; {len(contr_ces)}] = {format_blood_bytes_literal(contr_ces)}",
        f"priv const UNICODE_NFD_KEYS: [u8; {len(nfd_keys)}] = {format_blood_bytes_literal(bytes(nfd_keys))}",
        f"priv const UNICODE_NFD_VALS: [u8; {len(nfd_vals)}] = {format_blood_bytes_literal(bytes(nfd_vals))}",
        f"priv const CLDR_TAILOR_IDX: [u8; {len(t_idx)}] = {format_blood_bytes_literal(bytes(t_idx))}",
        f"priv const CLDR_TAILOR_RECS: [u8; {len(t_recs)}] = {format_blood_bytes_literal(bytes(t_recs))}",
        f"priv const CLDR_TAILOR_CES: [u8; {len(t_ces)}] = {format_blood_bytes_literal(bytes(t_ces))}",
        "",
        f"priv const UCA_DUCET_REC_COUNT: u64 = {n_ducet}u64",
        f"priv const UCA_CONTR_REC_COUNT: u64 = {n_contr}u64",
        f"priv const UNICODE_NFD_COUNT: u64 = {n_nfd}u64",
        f"priv const CLDR_TAILOR_TABLE_COUNT: u64 = {len(TAILOR_ORDER)}u64",
        "",
    ]
    return "\n".join(lines)


def render_cldr_collation_han_blood(text_ir: dict) -> str:
    """Emits `data/cldr_collation_han.blood` (independently tree-shakeable CLDR 48.2 zh pinyin & stroke ranks)."""
    t = text_ir["collation"]["tailorings"]
    py_bytes = b"".join(pack_u16_le(v) for v in t["zh_pinyin"])
    st_bytes = b"".join(pack_u16_le(v) for v in t["zh_stroke"])
    lines = [
        f"/// @generated by tools/cldrgen from CLDR {CLDR_VERSION} collation/zh.xml (pinyin & stroke short). DO NOT EDIT.",
        "/// Independently tree-shakeable O(1) Han rank tables for U+4E00..=U+9FFF.",
        "namespace i18n",
        "",
        f"priv const CLDR_ZH_PINYIN_RANKS: [u8; {len(py_bytes)}] = {format_blood_bytes_literal(py_bytes)}",
        f"priv const CLDR_ZH_STROKE_RANKS: [u8; {len(st_bytes)}] = {format_blood_bytes_literal(st_bytes)}",
        "",
        "priv fn cldr_zh_han_rank(cp: u32, stroke: bool) -> u16 {",
        "    if cp < 0x4E00u32 || cp > 0x9FFFu32 { return 0u16 }",
        "    let off = (cp - 0x4E00u32).to_u64() * 2u64",
        "    if stroke { read_u16_le(CLDR_ZH_STROKE_RANKS, off) } else { read_u16_le(CLDR_ZH_PINYIN_RANKS, off) }",
        "}",
        "",
    ]
    return "\n".join(lines)
