"""Compact Blood table emitter for CLDR v48 numbering systems, symbols, and compact patterns."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_BASE_LOCALES,
    CORE_REGIONAL_LOCALES,
    NS_TO_ID,
    PLURAL_CAT_TO_ID,
    escape_blood_str,
    format_blood_bytes_literal,
    pack_lang_u64,
    pack_region_u32,
    split_locale_key,
    try_split_locale_key,
)
from emit_blood_core import StringPool, pack_lang3_u32, pack_u16_le, pack_u32_le


def _resolve_num_entry(ir_numbers: dict[str, dict], loc: str) -> dict | None:
    if loc in ir_numbers:
        return ir_numbers[loc]
    if "-" in loc:
        parent = loc.rsplit("-", 1)[0]
        if parent in ir_numbers:
            return ir_numbers[parent]
    return None


def render_cldr_numbers_blood(ir: dict) -> str:
    """Emits `data/cldr_numbers.blood`: default NS, number symbols, minus signs, pluralized compact."""
    ir_nums: dict[str, dict] = ir["numbers"]

    # 1. All non-latn defaultNumberingSystem entries (8 B/entry: lang3 (3B), qual (4B), ns_id (1B))
    ns_rows: dict[tuple[int, int], int] = {}
    for loc, entry in sorted(ir_nums.items()):
        if entry["ns"] == "latn":
            continue
        parsed = try_split_locale_key(loc)
        if parsed is None:
            continue
        parts = loc.split("-")
        ns_rows[(pack_lang3_u32(parts[0]), parsed[1])] = NS_TO_ID[entry["ns"]]
    sorted_ns = sorted(ns_rows.items())
    ns_buf = b"".join(
        bytes([(k[0] >> 16) & 0xFF, (k[0] >> 8) & 0xFF, k[0] & 0xFF]) + pack_u32_le(k[1]) + bytes([v])
        for k, v in sorted_ns
    )

    # 2. Core number symbols (28 B/entry)
    pool = StringPool()
    core_num_locs = sorted(set(CORE_BASE_LOCALES) | set(CORE_REGIONAL_LOCALES))
    sym_rows: dict[tuple[int, int, int], bytes] = {}
    for loc in core_num_locs:
        entry = _resolve_num_entry(ir_nums, loc)
        if not entry:
            continue
        parts = loc.split("-")
        l3 = pack_lang3_u32(parts[0])
        qr = split_locale_key(loc)[1]
        gp, gs, gm = entry["grp"]
        pp = int(entry["pp"])
        psep_o, psep_l = pool.intern(entry["ps"])
        for ns_name, syms in sorted(entry["sym"].items()):
            if ns_name not in NS_TO_ID:
                continue
            ns_id = NS_TO_ID[ns_name]
            do, dl = pool.intern(syms["dec"])
            go, gl = pool.intern(syms["grp"])
            mo, ml = pool.intern(syms["min"])
            po, pl = pool.intern(syms["pct"])
            rec = (
                bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
                + pack_u32_le(qr)
                + bytes([ns_id, pp, gp, gs, gm])
                + pack_u16_le(do) + bytes([dl])
                + pack_u16_le(go) + bytes([gl])
                + pack_u16_le(mo) + bytes([ml])
                + pack_u16_le(po) + bytes([pl])
                + pack_u16_le(psep_o) + bytes([psep_l, 0])
            )
            assert len(rec) == 28
            sym_rows[(l3, qr, ns_id)] = rec

    dedup_sym_rows = [
        (k, rec) for k, rec in sorted(sym_rows.items())
        if not (k[1] != 0 and (k[0], 0, k[2]) in sym_rows and sym_rows[(k[0], 0, k[2])][7:] == rec[7:])
    ]
    sym_buf = b"".join(r for _, r in dedup_sym_rows)

    # 3. Core pluralized short compact patterns
    cmp_locs = sorted(set(CORE_BASE_LOCALES) | {"zh-Hant", "pt-PT", "es-MX", "es-AR", "bn-IN"})
    cmp_loc_keys: list[tuple[int, int, str]] = []
    for loc in cmp_locs:
        entry = _resolve_num_entry(ir_nums, loc)
        if entry and entry["cmp"]:
            parts = loc.split("-")
            cmp_loc_keys.append((pack_lang3_u32(parts[0]), split_locale_key(loc)[1], loc))
    cmp_loc_keys.sort(key=lambda x: (x[0], x[1]))

    cmp_idx_buf = bytearray()
    cmp_pat_buf = bytearray()
    pat_count = 0
    for l3, qr, loc in cmp_loc_keys:
        entry = _resolve_num_entry(ir_nums, loc)
        assert entry is not None
        start_i = pat_count
        for exp_s, cmap in sorted(entry["cmp"].items(), key=lambda kv: int(kv[0])):
            ev = int(exp_s)
            if "*" in cmap:
                so, sl = pool.intern(cmap["*"])
                cmp_pat_buf.extend(bytes([ev, 0xFF]) + pack_u16_le(so) + bytes([sl]))
                pat_count += 1
            else:
                for cname, suf in sorted(cmap.items()):
                    so, sl = pool.intern(suf)
                    cmp_pat_buf.extend(bytes([ev, PLURAL_CAT_TO_ID[cname]]) + pack_u16_le(so) + bytes([sl]))
                    pat_count += 1
        cmp_idx_buf.extend(
            bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
            + pack_u32_le(qr) + pack_u16_le(start_i) + pack_u16_le(pat_count)
        )

    # 4. Mechanically generated O(1) static-literal fast path for core locales (zero binary searches,
    #    zero UTF-8 pool decoding). Mathematically identical to CLDR_DEFAULT_NS + CLDR_NUM_SYMS.
    def _num_sym_lit(loc_key: str) -> str:
        entry = _resolve_num_entry(ir_nums, loc_key)
        assert entry is not None
        ns_name = entry["ns"]
        syms = entry["sym"][ns_name]
        pp_map = {0: ".Suffix", 1: ".SuffixSpaced", 2: ".Prefix"}
        ns_enum = {"latn": ".Latn", "arab": ".Arab", "arabext": ".ArabExt", "deva": ".Deva", "beng": ".Beng"}
        gp, gs, gm = entry["grp"]
        return (
            f"NumberSymbols {{ decimal_sep: {escape_blood_str(syms['dec'])}, "
            f"group_sep: {escape_blood_str(syms['grp'])}, "
            f"minus_sign: {escape_blood_str(syms['min'])}, "
            f"percent_sign: {escape_blood_str(syms['pct'])}, "
            f"percent_placement: {pp_map[int(entry['pp'])]}, "
            f"percent_sep: {escape_blood_str(entry['ps'])}, "
            f"grouping: GroupingSpec {{ primary: {gp}u8, secondary: {gs}u8, min_digits: {gm}u8 }}, "
            f"numbering_system: {ns_enum[ns_name]} }}"
        )

    qual_langs: set[int] = set()
    for (l3, q), _ in sorted_ns:
        if q != 0:
            qual_langs.add(l3)
    for (l3, q, _), _ in dedup_sym_rows:
        if q != 0:
            qual_langs.add(l3)

    unqualified_fast_langs = (
        "fr", "nl", "ja", "zh", "ko", "hi", "he", "fa", "pl", "ru",
        "uk", "tr", "id", "vi", "sv", "da", "nb", "fi", "cs", "sk",
        "sl", "ro", "hu", "el", "th", "bn",
    )
    grouped_unqual: dict[str, list[int]] = {}
    for lang in unqualified_fast_langs:
        assert pack_lang3_u32(lang) not in qual_langs, f"{lang} has unexpected regional/script override"
        lit = _num_sym_lit(lang)
        grouped_unqual.setdefault(lit, []).append(pack_lang_u64(lang))

    fast_num_lines = [
        "priv fn cldr_fast_num_sym(locale: Locale) -> Option<NumberSymbols> {",
        "    if locale.script.is_some() { return .None }",
        "    let reg = locale.r#region",
        "    match locale.language.raw {",
        f"        0x{pack_lang_u64('en'):016X}u64 => .Some(if reg == .Some(Region {{ raw: 0x{pack_region_u32('IN'):08X}u32 }}) {{ {_num_sym_lit('en-IN')} }} else {{ {_num_sym_lit('en')} }})",
        f"        0x{pack_lang_u64('de'):016X}u64 => .Some(if reg == .Some(Region {{ raw: 0x{pack_region_u32('CH'):08X}u32 }}) {{ {_num_sym_lit('de-CH')} }} else {{ {_num_sym_lit('de')} }})",
        f"        0x{pack_lang_u64('it'):016X}u64 => .Some(if reg == .Some(Region {{ raw: 0x{pack_region_u32('CH'):08X}u32 }}) {{ {_num_sym_lit('it-CH')} }} else {{ {_num_sym_lit('it')} }})",
        f"        0x{pack_lang_u64('pt'):016X}u64 => .Some(if reg == .Some(Region {{ raw: 0x{pack_region_u32('PT'):08X}u32 }}) {{ {_num_sym_lit('pt-PT')} }} else {{ {_num_sym_lit('pt')} }})",
        f"        0x{pack_lang_u64('es'):016X}u64 => match reg {{ .None | .Some(Region {{ raw: 0x{pack_region_u32('ES'):08X}u32 }}) => .Some({_num_sym_lit('es')}), .Some(Region {{ raw: 0x{pack_region_u32('MX'):08X}u32 }}) | .Some(Region {{ raw: 0x{pack_region_u32('US'):08X}u32 }}) => .Some({_num_sym_lit('es-MX')}), _ => .None }}",
        f"        0x{pack_lang_u64('ar'):016X}u64 => match reg {{ .None => .Some({_num_sym_lit('ar')}), .Some(Region {{ raw: 0x{pack_region_u32('SA'):08X}u32 }}) => .Some({_num_sym_lit('ar-SA')}), .Some(Region {{ raw: 0x{pack_region_u32('EG'):08X}u32 }}) => .Some({_num_sym_lit('ar-EG')}), .Some(Region {{ raw: 0x{pack_region_u32('MA'):08X}u32 }}) => .Some({_num_sym_lit('ar-MA')}), _ => .None }}",
    ]
    for lit, raw_langs in sorted(grouped_unqual.items(), key=lambda kv: min(kv[1])):
        pat = " | ".join(f"0x{r:016X}u64" for r in sorted(raw_langs))
        fast_num_lines.append(f"        {pat} => .Some({lit})")
    fast_num_lines.extend(["        _ => .None", "    }", "}", ""])

    pool_bytes = pool.raw_bytes()
    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// CLDR v48 numbering systems ({len(sorted_ns)}), core symbols ({len(dedup_sym_rows)}), pluralized compact ({pat_count}).",
        "namespace i18n",
        "",
        f"priv const CLDR_DEFAULT_NS: [u8; {len(ns_buf)}] = {format_blood_bytes_literal(ns_buf)}",
        f"priv const CLDR_NUM_SYMS: [u8; {len(sym_buf)}] = {format_blood_bytes_literal(sym_buf)}",
        f"priv const CLDR_COMPACT_IDX: [u8; {len(cmp_idx_buf)}] = {format_blood_bytes_literal(bytes(cmp_idx_buf))}",
        f"priv const CLDR_COMPACT_PATS: [u8; {len(cmp_pat_buf)}] = {format_blood_bytes_literal(bytes(cmp_pat_buf))}",
        f"priv const CLDR_NUM_STRS: [u8; {len(pool_bytes)}] = {format_blood_bytes_literal(pool_bytes)}",
        "",
        *fast_num_lines,
        "priv fn cldr_lookup_default_ns_key(lang: Language, qual_raw: u32) -> Option<u8> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        f"    let lo = 0u64; let hi = {len(sorted_ns)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 8u64",
        "        let cl = read_u24_be(CLDR_DEFAULT_NS, off)",
        "        let cq = read_u32_le(CLDR_DEFAULT_NS, off + 3u64)",
        "        if cl == k1 && cq == qual_raw { return .Some(CLDR_DEFAULT_NS[off + 7u64]) }",
        "        if cl < k1 || (cl == k1 && cq < qual_raw) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_lookup_num_sym_key(lang: Language, qual_raw: u32, ns_id: u8) -> Option<u64> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        f"    let lo = 0u64; let hi = {len(dedup_sym_rows)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 28u64",
        "        let cl = read_u24_be(CLDR_NUM_SYMS, off)",
        "        let cq = read_u32_le(CLDR_NUM_SYMS, off + 3u64)",
        "        let cn = CLDR_NUM_SYMS[off + 7u64]",
        "        if cl == k1 && cq == qual_raw && cn == ns_id { return .Some(off) }",
        "        if cl < k1 || (cl == k1 && (cq < qual_raw || (cq == qual_raw && cn < ns_id))) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_decode_num_sym(off: u64, ns: NumberingSystem) -> NumberSymbols {",
        "    let pp: PercentPlacement = match CLDR_NUM_SYMS[off + 8u64] { 1u8 => .SuffixSpaced, 2u8 => .Prefix, _ => .Suffix }",
        "    let grp = GroupingSpec { primary: CLDR_NUM_SYMS[off + 9u64], secondary: CLDR_NUM_SYMS[off + 10u64], min_digits: CLDR_NUM_SYMS[off + 11u64] }",
        "    NumberSymbols {",
        "        decimal_sep: cldr_pool_str(CLDR_NUM_STRS, read_u16_le(CLDR_NUM_SYMS, off + 12u64).to_u64(), CLDR_NUM_SYMS[off + 14u64].to_u64())",
        "        group_sep: cldr_pool_str(CLDR_NUM_STRS, read_u16_le(CLDR_NUM_SYMS, off + 15u64).to_u64(), CLDR_NUM_SYMS[off + 17u64].to_u64())",
        "        minus_sign: cldr_pool_str(CLDR_NUM_STRS, read_u16_le(CLDR_NUM_SYMS, off + 18u64).to_u64(), CLDR_NUM_SYMS[off + 20u64].to_u64())",
        "        percent_sign: cldr_pool_str(CLDR_NUM_STRS, read_u16_le(CLDR_NUM_SYMS, off + 21u64).to_u64(), CLDR_NUM_SYMS[off + 23u64].to_u64())",
        "        percent_placement: pp",
        "        percent_sep: cldr_pool_str(CLDR_NUM_STRS, read_u16_le(CLDR_NUM_SYMS, off + 24u64).to_u64(), CLDR_NUM_SYMS[off + 26u64].to_u64())",
        "        grouping: grp",
        "        numbering_system: ns",
        "    }",
        "}",
        "",
        "priv fn cldr_compact_range_for(lang: Language, qual_raw: u32) -> (u64, u64) {",
        "    let .Some(k1) = lang_to_key24(lang) else { return (0u64, 0u64) }",
        f"    let lo = 0u64; let hi = {len(cmp_loc_keys)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 11u64",
        "        let cl = read_u24_be(CLDR_COMPACT_IDX, off)",
        "        let cq = read_u32_le(CLDR_COMPACT_IDX, off + 3u64)",
        "        if cl == k1 && cq == qual_raw {",
        "            return (read_u16_le(CLDR_COMPACT_IDX, off + 7u64).to_u64(), read_u16_le(CLDR_COMPACT_IDX, off + 9u64).to_u64())",
        "        }",
        "        if cl < k1 || (cl == k1 && cq < qual_raw) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_compact_suffix_at(start: u64, end: u64, exp: u8, cat: PluralCategory) -> str {",
        "    let want_cat = plural_category_index(cat).to_u8()",
        "    let fb_off = 0u64; let fb_len = 0u64",
        "    let i = start",
        "    while i < end {",
        "        let off = i * 5u64",
        "        if CLDR_COMPACT_PATS[off] == exp {",
        "            let pc = CLDR_COMPACT_PATS[off + 1u64]",
        "            let so = read_u16_le(CLDR_COMPACT_PATS, off + 2u64).to_u64()",
        "            let sl = CLDR_COMPACT_PATS[off + 4u64].to_u64()",
        "            if pc == want_cat || pc == 0xFFu8 { return cldr_pool_str(CLDR_NUM_STRS, so, sl) }",
        "            if pc == 5u8 { fb_off = so; fb_len = sl }",
        "        }",
        "        i = i + 1u64",
        "    }",
        "    if fb_len > 0u64 { cldr_pool_str(CLDR_NUM_STRS, fb_off, fb_len) } else { \"\" }",
        "}",
        "",
        "priv fn cldr_compact_exps_for(start: u64, end: u64, mut out_exps: [u8; 8]) -> u64 {",
        "    let count = 0u64; let last_exp = 0u8; let i = end",
        "    while i > start && count < 8u64 {",
        "        i = i - 1u64",
        "        let exp = CLDR_COMPACT_PATS[i * 5u64]",
        "        if exp != last_exp { out_exps[count] = exp; count = count + 1u64; last_exp = exp }",
        "    }",
        "    count",
        "}",
        "",
    ]
    return "\n".join(lines)
