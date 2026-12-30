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
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_region_u32,
    pack_script_u32,
    pack_u16_le,
    pack_u32_le,
    split_locale_key,
    try_split_locale_key,
)

_COMPACT_QUAL_KEYS = {
    "bn-IN": (pack_lang3_u32("bn") | 0x01, pack_lang3_u32("bn"), pack_region_u32("IN")),
    "es-AR": (pack_lang3_u32("es") | 0x01, pack_lang3_u32("es"), pack_region_u32("AR")),
    "es-MX": (pack_lang3_u32("es") | 0x02, pack_lang3_u32("es"), pack_region_u32("MX")),
    "pt-PT": (pack_lang3_u32("pt") | 0x01, pack_lang3_u32("pt"), pack_region_u32("PT")),
    "zh-Hant": (pack_lang3_u32("zh") | 0x01, pack_lang3_u32("zh"), pack_script_u32("Hant")),
}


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

    # 2. Core number symbols (20 B/entry: u8 offsets inside the <256B symbol prefix of CLDR_NUM_STRS)
    pool = StringPool()
    core_num_locs = sorted(set(CORE_BASE_LOCALES) | set(CORE_REGIONAL_LOCALES))
    for loc in core_num_locs:
        entry = _resolve_num_entry(ir_nums, loc)
        if not entry:
            continue
        pool.add(entry["ps"])
        for ns_name, syms in sorted(entry["sym"].items()):
            if ns_name not in NS_TO_ID:
                continue
            pool.add(syms["dec"])
            pool.add(syms["grp"])
            pool.add(syms["min"])
            pool.add(syms["pct"])
    pool.pack()

    sym_sets: dict[bytes, int] = {}
    sym_set_list: list[bytes] = []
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
        psep_o, psep_l = pool.ref(entry["ps"])
        for ns_name, syms in sorted(entry["sym"].items()):
            if ns_name not in NS_TO_ID:
                continue
            ns_id = NS_TO_ID[ns_name]
            do, dl = pool.ref(syms["dec"])
            go, gl = pool.ref(syms["grp"])
            mo, ml = pool.ref(syms["min"])
            po, pl = pool.ref(syms["pct"])
            assert max(do, go, mo, po, psep_o) <= 255, "number symbol pool prefix exceeds u8"
            assert 0 <= pp <= 3 and 0 <= gp <= 7 and 0 <= gs <= 7 and 0 <= gm <= 3
            flags = (pp << 6) | (gp << 3) | gs
            payload = bytes([flags, gm, do, dl, go, gl, mo, ml, po, pl, psep_o, psep_l])
            set_id = sym_sets.get(payload)
            if set_id is None:
                set_id = len(sym_set_list)
                assert set_id < 256, "too many unique number symbol sets"
                sym_sets[payload] = set_id
                sym_set_list.append(payload)
            rec = (
                bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
                + pack_u32_le(qr)
                + bytes([ns_id, set_id])
            )
            assert len(rec) == 9
            sym_rows[(l3, qr, ns_id)] = rec

    dedup_sym_rows = [
        (k, rec) for k, rec in sorted(sym_rows.items())
        if not (k[1] != 0 and (k[0], 0, k[2]) in sym_rows and sym_rows[(k[0], 0, k[2])][8] == rec[8])
    ]
    sym_buf = b"".join(r for _, r in dedup_sym_rows)
    sym_sets_buf = b"".join(sym_set_list)

    # 3. Core pluralized short compact patterns (7 B/loc index using compact 3-byte keys)
    cmp_locs = sorted(set(CORE_BASE_LOCALES) | set(_COMPACT_QUAL_KEYS))
    cmp_loc_keys: list[tuple[int, str]] = []
    for loc in cmp_locs:
        entry = _resolve_num_entry(ir_nums, loc)
        if entry and entry["cmp"]:
            k24 = _COMPACT_QUAL_KEYS[loc][0] if loc in _COMPACT_QUAL_KEYS else pack_lang3_u32(loc)
            cmp_loc_keys.append((k24, loc))
            for cmap in entry["cmp"].values():
                for suf in cmap.values():
                    pool.add(suf)
    pool.pack()
    cmp_loc_keys.sort(key=lambda x: x[0])

    cmp_idx_buf = bytearray()
    cmp_pat_buf = bytearray()
    pat_count = 0
    for k24, loc in cmp_loc_keys:
        entry = _resolve_num_entry(ir_nums, loc)
        assert entry is not None
        start_i = pat_count
        for exp_s, cmap in sorted(entry["cmp"].items(), key=lambda kv: int(kv[0])):
            ev = int(exp_s)
            if "*" in cmap:
                so, sl = pool.ref(cmap["*"])
                assert 0 <= ev <= 15
                cmp_pat_buf.extend(bytes([(ev << 4) | 0x0F]) + pack_u16_le(so) + bytes([sl]))
                pat_count += 1
            else:
                for cname, suf in sorted(cmap.items()):
                    so, sl = pool.ref(suf)
                    assert 0 <= ev <= 15
                    cmp_pat_buf.extend(bytes([(ev << 4) | PLURAL_CAT_TO_ID[cname]]) + pack_u16_le(so) + bytes([sl]))
                    pat_count += 1
        cmp_idx_buf.extend(
            bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF])
            + pack_u16_le(start_i) + pack_u16_le(pat_count)
        )

    # 4. Mechanically generated bit-packed O(1) fast path for core locales (1 shared constructor,
    #    zero binary searches, zero UTF-8 pool validation; verified at codegen time against tables).
    _DEC_BITS = {".": 0, ",": 1, "\u066b": 2}
    _GRP_BITS = {",": 0, ".": 1, "'": 2, "\u00a0": 3, "\u202f": 4, "\u066c": 5}
    _MIN_BITS = {"-": 0, "\u2212": 1}
    _PCT_BITS = {"%": 0, "\u066a": 1}

    def _fast_sym_desc(loc_key: str) -> int:
        entry = _resolve_num_entry(ir_nums, loc_key)
        assert entry is not None
        ns_name = entry["ns"]
        syms = entry["sym"][ns_name]
        gp, gs, gm = entry["grp"]
        pp = int(entry["pp"])
        assert gp == 3 and gs in (2, 3) and gm in (1, 2) and pp in (0, 1, 2)
        assert entry["ps"] == ("\u00a0" if pp == 1 else ""), f"unexpected percent_sep for {loc_key}: {entry['ps']!r}"
        return (
            0x4000
            | _DEC_BITS[syms["dec"]]
            | (_GRP_BITS[syms["grp"]] << 2)
            | (_MIN_BITS[syms["min"]] << 5)
            | (_PCT_BITS[syms["pct"]] << 6)
            | (pp << 7)
            | ((1 if gs == 2 else 0) << 9)
            | ((1 if gm == 2 else 0) << 10)
            | (NS_TO_ID[ns_name] << 11)
        )

    def _reg_overrides_for(lang: str) -> set[int]:
        l3 = pack_lang3_u32(lang)
        re_ns = {q for (k_l3, q), _ in sorted_ns if k_l3 == l3 and q != 0 and (q & 0xFFFF) == 0}
        re_sy = {k[1] for k, _ in dedup_sym_rows if k[0] == l3 and k[1] != 0 and (k[1] & 0xFFFF) == 0}
        return re_ns | re_sy

    assert _reg_overrides_for("en") == {pack_region_u32("IN")}
    assert _reg_overrides_for("de") == {pack_region_u32("CH")}
    uncond_fast_langs = ("fr", "hi", "ja", "zh", "ko", "he", "nl", "id", "ru", "pl", "fi", "sv", "tr")
    for ul in uncond_fast_langs:
        assert not _reg_overrides_for(ul), f"unexpected regional override for {ul}: {_reg_overrides_for(ul)}"
    fa_uncond = not _reg_overrides_for("fa")

    uncond_groups: dict[int, list[str]] = {}
    for ul in uncond_fast_langs:
        uncond_groups.setdefault(_fast_sym_desc(ul), []).append(ul)
    if fa_uncond:
        uncond_groups.setdefault(_fast_sym_desc("fa"), []).append("fa")

    fast_arms: list[str] = [
        f"        0x{pack_lang3_u32('en'):06X}u32 => if reg == .Some(Region {{ raw: 0x{pack_region_u32('IN'):08X}u32 }}) {{ 0x{_fast_sym_desc('en-IN'):04X}u16 }} else {{ 0x{_fast_sym_desc('en'):04X}u16 }}",
        f"        0x{pack_lang3_u32('de'):06X}u32 => if reg == .Some(Region {{ raw: 0x{pack_region_u32('CH'):08X}u32 }}) {{ 0x{_fast_sym_desc('de-CH'):04X}u16 }} else {{ 0x{_fast_sym_desc('de'):04X}u16 }}",
        f"        0x{pack_lang3_u32('es'):06X}u32 => match reg {{ .None | .Some(Region {{ raw: 0x{pack_region_u32('ES'):08X}u32 }}) => 0x{_fast_sym_desc('es'):04X}u16, .Some(Region {{ raw: 0x{pack_region_u32('MX'):08X}u32 }}) | .Some(Region {{ raw: 0x{pack_region_u32('US'):08X}u32 }}) => 0x{_fast_sym_desc('es-MX'):04X}u16, _ => 0u16 }}",
        f"        0x{pack_lang3_u32('ar'):06X}u32 => match reg {{ .None => 0x{_fast_sym_desc('ar'):04X}u16, .Some(Region {{ raw: 0x{pack_region_u32('SA'):08X}u32 }}) | .Some(Region {{ raw: 0x{pack_region_u32('EG'):08X}u32 }}) => 0x{_fast_sym_desc('ar-SA'):04X}u16, _ => 0u16 }}",
    ]
    if not fa_uncond:
        fast_arms.append(
            f"        0x{pack_lang3_u32('fa'):06X}u32 => match reg {{ .None | .Some(Region {{ raw: 0x{pack_region_u32('IR'):08X}u32 }}) => 0x{_fast_sym_desc('fa'):04X}u16, _ => 0u16 }}"
        )
    for desc, langs in sorted(uncond_groups.items()):
        pat = " | ".join(f"0x{pack_lang3_u32(l):06X}u32" for l in langs)
        fast_arms.append(f"        {pat} => 0x{desc:04X}u16")

    fast_num_lines = [
        "priv fn cldr_fast_num_sym(locale: Locale) -> Option<NumberSymbols> {",
        "    if locale.script.is_some() { return .None }",
        "    let .Some(k) = lang_to_key24(locale.language) else { return .None }",
        "    let reg = locale.r#region",
        "    let d: u16 = match k {",
        *fast_arms,
        "        _ => 0u16",
        "    }",
        "    if d == 0u16 { return .None }",
        "    let pp_bits = (d >> 7u16) & 3u16",
        "    .Some(NumberSymbols {",
        "        decimal_sep: match d & 3u16 { 1u16 => \",\", 2u16 => \"\\u{066B}\", _ => \".\" }",
        "        group_sep: match (d >> 2u16) & 7u16 { 1u16 => \".\", 2u16 => \"'\", 3u16 => NBSP, 4u16 => NNBSP, 5u16 => \"\\u{066C}\", _ => \",\" }",
        "        minus_sign: if ((d >> 5u16) & 1u16) != 0u16 { \"\\u{2212}\" } else { \"-\" }",
        "        percent_sign: if ((d >> 6u16) & 1u16) != 0u16 { \"\\u{066A}\" } else { \"%\" }",
        "        percent_placement: match pp_bits { 1u16 => .SuffixSpaced, 2u16 => .Prefix, _ => .Suffix }",
        "        percent_sep: if pp_bits == 1u16 { NBSP } else { \"\" }",
        "        grouping: GroupingSpec { primary: 3u8, secondary: if ((d >> 9u16) & 1u16) != 0u16 { 2u8 } else { 3u8 }, min_digits: if ((d >> 10u16) & 1u16) != 0u16 { 2u8 } else { 1u8 } }",
        "        numbering_system: numbering_system_from_id(((d >> 11u16) & 7u16).to_u8())",
        "    })",
        "}",
        "",
    ]

    pool_bytes = pool.raw_bytes()
    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// CLDR v48 numbering systems ({len(sorted_ns)}), core symbols ({len(dedup_sym_rows)} -> {len(sym_set_list)} sets), pluralized compact ({pat_count}).",
        "namespace i18n",
        "",
        f"priv const CLDR_DEFAULT_NS: [u8; {len(ns_buf)}] = {format_blood_bytes_literal(ns_buf)}",
        f"priv const CLDR_NUM_SYMS: [u8; {len(sym_buf)}] = {format_blood_bytes_literal(sym_buf)}",
        f"priv const CLDR_NUM_SYM_SETS: [u8; {len(sym_sets_buf)}] = {format_blood_bytes_literal(sym_sets_buf)}",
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
        "        let off = mid * 9u64",
        "        let cl = read_u24_be(CLDR_NUM_SYMS, off)",
        "        let cq = read_u32_le(CLDR_NUM_SYMS, off + 3u64)",
        "        let cn = CLDR_NUM_SYMS[off + 7u64]",
        "        if cl == k1 && cq == qual_raw && cn == ns_id { return .Some(CLDR_NUM_SYMS[off + 8u64].to_u64() * 12u64) }",
        "        if cl < k1 || (cl == k1 && (cq < qual_raw || (cq == qual_raw && cn < ns_id))) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_decode_num_sym(off: u64, ns: NumberingSystem) -> NumberSymbols {",
        "    let fl = CLDR_NUM_SYM_SETS[off]",
        "    let pp: PercentPlacement = match fl >> 6u8 { 1u8 => .SuffixSpaced, 2u8 => .Prefix, _ => .Suffix }",
        "    let grp = GroupingSpec { primary: (fl >> 3u8) & 7u8, secondary: fl & 7u8, min_digits: CLDR_NUM_SYM_SETS[off + 1u64] }",
        "    NumberSymbols {",
        "        decimal_sep: cldr_pool_str(CLDR_NUM_STRS, CLDR_NUM_SYM_SETS[off + 2u64].to_u64(), CLDR_NUM_SYM_SETS[off + 3u64].to_u64())",
        "        group_sep: cldr_pool_str(CLDR_NUM_STRS, CLDR_NUM_SYM_SETS[off + 4u64].to_u64(), CLDR_NUM_SYM_SETS[off + 5u64].to_u64())",
        "        minus_sign: cldr_pool_str(CLDR_NUM_STRS, CLDR_NUM_SYM_SETS[off + 6u64].to_u64(), CLDR_NUM_SYM_SETS[off + 7u64].to_u64())",
        "        percent_sign: cldr_pool_str(CLDR_NUM_STRS, CLDR_NUM_SYM_SETS[off + 8u64].to_u64(), CLDR_NUM_SYM_SETS[off + 9u64].to_u64())",
        "        percent_placement: pp",
        "        percent_sep: cldr_pool_str(CLDR_NUM_STRS, CLDR_NUM_SYM_SETS[off + 10u64].to_u64(), CLDR_NUM_SYM_SETS[off + 11u64].to_u64())",
        "        grouping: grp",
        "        numbering_system: ns",
        "    }",
        "}",
        "",
        "priv fn cldr_compact_range_for(lang: Language, qual_raw: u32) -> (u64, u64) {",
        "    let .Some(k1) = lang_to_key24(lang) else { return (0u64, 0u64) }",
        "    let key: u32 = if qual_raw == 0u32 { k1 }",
        *[
            f"        else if k1 == 0x{bl:06X}u32 && qual_raw == 0x{qr:08X}u32 {{ 0x{k24:06X}u32 }}"
            for _, (k24, bl, qr) in sorted(_COMPACT_QUAL_KEYS.items())
        ],
        "        else { return (0u64, 0u64) }",
        f"    cldr_idx7_range(CLDR_COMPACT_IDX, {len(cmp_loc_keys)}u64, key)",
        "}",
        "",
        "priv fn cldr_compact_suffix_at(start: u64, end: u64, exp: u8, cat: PluralCategory) -> str {",
        "    let want_cat = plural_category_index(cat).to_u8()",
        "    let fb_off = 0u64; let fb_len = 0u64",
        "    let i = start",
        "    while i < end {",
        "        let off = i * 4u64",
        "        let ec = CLDR_COMPACT_PATS[off]",
        "        if (ec >> 4u8) == exp {",
        "            let pc = ec & 0x0Fu8",
        "            let so = read_u16_le(CLDR_COMPACT_PATS, off + 1u64).to_u64()",
        "            let sl = CLDR_COMPACT_PATS[off + 3u64].to_u64()",
        "            if pc == want_cat || pc == 0x0Fu8 { return cldr_pool_str(CLDR_NUM_STRS, so, sl) }",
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
        "        let exp = CLDR_COMPACT_PATS[i * 4u64] >> 4u8",
        "        if exp != last_exp { out_exps[count] = exp; count = count + 1u64; last_exp = exp }",
        "    }",
        "    count",
        "}",
        "",
    ]
    return "\n".join(lines)
