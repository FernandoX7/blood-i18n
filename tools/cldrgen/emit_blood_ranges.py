"""Compact, independently tree-shakeable Blood emitter for CLDR v48 ranges, skeletons, and intervals."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_DATE_LOCALES,
    DATE_INTERVAL_GROUPS,
    DATE_SKELETON_KEYS,
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_region_u32,
    pack_u16_le,
)
from emit_blood_units import (
    _EN_GB_KEY24,
    _ZH_HANT_KEY24,
    _fallback_locale_dict,
    _resolve_locale_dict,
    _rs_loc_key24,
)


def render_cldr_ranges_skeletons_blood(ir: dict) -> str:
    """Emits `data/cldr_ranges_skeletons.blood` with tiny independent range/tsep pool + merged skel/iv pool."""
    ir_ranges: dict[str, dict] = ir["ranges"]
    ir_skels: dict[str, dict] = ir["skeletons"]
    ir_ivs: dict[str, dict] = ir["intervals"]
    loc_keys = sorted(
        ((_rs_loc_key24(loc), loc) for loc in set(CORE_DATE_LOCALES) | {"zh-Hant", "en-GB"}),
        key=lambda x: x[0],
    )

    # 1. Tiny independent Pool: Range patterns & time separators (9 B/loc; omit en-identical rows).
    rng_pool = StringPool()
    en_rng_e = _resolve_locale_dict(ir_ranges, "en")
    en_rng_s, en_tsep_s = en_rng_e.get("rng", "{0}\u2013{1}"), en_rng_e.get("tsep", ":")
    rng_items: list[tuple[int, str, str]] = []
    for k24, loc in loc_keys:
        ne = _resolve_locale_dict(ir_ranges, loc)
        fb_e = _fallback_locale_dict(ir_ranges, loc)
        rng_s = ne.get("rng", "{0}\u2013{1}")
        tsep_s = ne.get("tsep", ":")
        fb_rng = fb_e.get("rng", en_rng_s)
        fb_tsep = fb_e.get("tsep", en_tsep_s)
        if loc != "en" and rng_s == fb_rng and tsep_s == fb_tsep:
            continue
        rng_pool.add(rng_s)
        rng_pool.add(tsep_s)
        rng_items.append((k24, rng_s, tsep_s))
    rng_pool.pack()
    rng_buf = bytearray()
    for k24, rng_s, tsep_s in rng_items:
        ro, rl = rng_pool.ref(rng_s)
        to, tl = rng_pool.ref(tsep_s)
        rng_buf.extend(
            bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF])
            + pack_u16_le(ro) + bytes([rl]) + pack_u16_le(to) + bytes([tl])
        )
    rng_strs = rng_pool.raw_bytes()

    # 2 & 3. Shared overlap-packed pool for Date skeletons & intervalFormats (dedup vs fallback/en).
    sk_iv_pool = StringPool()
    en_sk = _resolve_locale_dict(ir_skels, "en")
    sk_per_loc: list[tuple[int, list[tuple[int, str]]]] = []
    for k24, loc in loc_keys:
        sk_map = _resolve_locale_dict(ir_skels, loc)
        fb_sk = _fallback_locale_dict(ir_skels, loc)
        recs: list[tuple[int, str]] = []
        for sid, sk_key in enumerate(DATE_SKELETON_KEYS):
            val = sk_map.get(sk_key)
            if not val:
                continue
            if loc != "en" and val == (fb_sk.get(sk_key) or en_sk.get(sk_key)):
                continue
            sk_iv_pool.add(val)
            recs.append((sid, val))
        if recs:
            sk_per_loc.append((k24, recs))

    en_iv = _resolve_locale_dict(ir_ivs, "en")
    iv_per_loc: list[tuple[int, list[tuple[int, int, str]]]] = []
    for k24, loc in loc_keys:
        iv_map = _resolve_locale_dict(ir_ivs, loc)
        fb_iv = _fallback_locale_dict(ir_ivs, loc)
        recs_iv: list[tuple[int, int, str]] = []
        for kid, grp_name, diff_keys in DATE_INTERVAL_GROUPS:
            g_obj = iv_map.get(grp_name, {})
            fb_g = fb_iv.get(grp_name, {})
            en_g = en_iv.get(grp_name, {})
            if not isinstance(g_obj, dict):
                continue
            for did, dk in enumerate(diff_keys):
                val = g_obj.get(dk)
                if not val:
                    continue
                parent_val = fb_g.get(dk) if isinstance(fb_g, dict) else None
                en_val = en_g.get(dk) if isinstance(en_g, dict) else None
                if loc != "en" and val == (parent_val or en_val):
                    continue
                sk_iv_pool.add(val)
                recs_iv.append((kid, did, val))
        fb = iv_map.get("fb")
        fb_parent = fb_iv.get("fb") or en_iv.get("fb")
        if isinstance(fb, str) and fb and (loc == "en" or fb != fb_parent):
            sk_iv_pool.add(fb)
            recs_iv.append((7, 0, fb))
        if recs_iv:
            iv_per_loc.append((k24, recs_iv))

    sk_iv_pool.pack()
    sk_iv_strs = sk_iv_pool.raw_bytes()
    assert len(sk_iv_strs) <= 65535, f"merged skel/iv pool exceeds u16: {len(sk_iv_strs)}"

    sk_idx = bytearray()
    sk_rec = bytearray()
    sk_n = 0
    for k24, recs in sk_per_loc:
        s0 = sk_n
        for sid, val in recs:
            so, sl = sk_iv_pool.ref(val)
            assert sl <= 255
            sk_rec.extend(bytes([sid]) + pack_u16_le(so) + bytes([sl]))
            sk_n += 1
        sk_idx.extend(bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF]) + pack_u16_le(s0) + pack_u16_le(sk_n))

    iv_idx = bytearray()
    iv_rec = bytearray()
    iv_n = 0
    for k24, recs_iv in iv_per_loc:
        s0 = iv_n
        for kid, did, val in recs_iv:
            so, sl = sk_iv_pool.ref(val)
            assert sl <= 255
            iv_rec.extend(bytes([kid, did]) + pack_u16_le(so) + bytes([sl]))
            iv_n += 1
        iv_idx.extend(bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF]) + pack_u16_le(s0) + pack_u16_le(iv_n))

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Tree-shakeable ranges/timeSeps ({len(rng_items)}), skeletons ({sk_n}), and date intervals ({iv_n}) across {len(loc_keys)} locales.",
        "namespace i18n",
        "",
        f"priv const CLDR_RANGE_TBL: [u8; {len(rng_buf)}] = {format_blood_bytes_literal(bytes(rng_buf))}",
        f"priv const CLDR_RANGE_STRS: [u8; {len(rng_strs)}] = {format_blood_bytes_literal(rng_strs)}",
        f"priv const CLDR_SKEL_IDX: [u8; {len(sk_idx)}] = {format_blood_bytes_literal(bytes(sk_idx))}",
        f"priv const CLDR_SKEL_RECS: [u8; {len(sk_rec)}] = {format_blood_bytes_literal(bytes(sk_rec))}",
        f"priv const CLDR_IV_IDX: [u8; {len(iv_idx)}] = {format_blood_bytes_literal(bytes(iv_idx))}",
        f"priv const CLDR_IV_RECS: [u8; {len(iv_rec)}] = {format_blood_bytes_literal(bytes(iv_rec))}",
        f"priv const CLDR_SKEL_IV_STRS: [u8; {len(sk_iv_strs)}] = {format_blood_bytes_literal(sk_iv_strs)}",
        "",
        "priv fn cldr_rs_qual_key24(locale: Locale) -> u32 {",
        f"    if locale.language == LANG_EN && locale.r#region == .Some(Region {{ raw: 0x{pack_region_u32('GB'):08X}u32 }}) {{ return 0x{_EN_GB_KEY24:06X}u32 }}",
        f"    if locale.language == LANG_ZH && locale.script == .Some(SCR_HANT) {{ return 0x{_ZH_HANT_KEY24:06X}u32 }}",
        "    0u32",
        "}",
        "",
        "priv fn cldr_range_row_key24(key: u32) -> Option<u64> {",
        f"    let lo = 0u64; let hi = {len(rng_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 9u64",
        "        let cur = read_u24_be(CLDR_RANGE_TBL, off)",
        "        if cur == key { return .Some(off) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_range_row_for(locale: Locale) -> u64 {",
        "    let qk = cldr_rs_qual_key24(locale)",
        "    if qk != 0u32 { if cldr_range_row_key24(qk) is .Some(v) { return v } }",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        "        if cldr_range_row_key24(k1) is .Some(v) { return v }",
        "    }",
        f"    cldr_range_row_key24(0x{pack_lang3_u32('en'):06X}u32) ?? 0u64",
        "}",
        "",
        "priv fn cldr_range_span(locale: Locale) -> (u64, u64) {",
        "    let row = cldr_range_row_for(locale)",
        "    (read_u16_le(CLDR_RANGE_TBL, row + 3u64).to_u64(), CLDR_RANGE_TBL[row + 5u64].to_u64())",
        "}",
        "",
        "priv fn cldr_range_pattern(locale: Locale) -> str {",
        "    let (off, len) = cldr_range_span(locale)",
        "    cldr_pool_str(CLDR_RANGE_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_time_sep_span(locale: Locale) -> (u64, u64) {",
        "    let row = cldr_range_row_for(locale)",
        "    (read_u16_le(CLDR_RANGE_TBL, row + 6u64).to_u64(), CLDR_RANGE_TBL[row + 8u64].to_u64())",
        "}",
        "",
        "priv fn cldr_time_separator(locale: Locale) -> str {",
        "    let (off, len) = cldr_time_sep_span(locale)",
        "    cldr_pool_str(CLDR_RANGE_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_skel_rec_in(start: u64, end: u64, sid: u8) -> Option<(u64, u64)> {",
        "    let lo = start; let hi = end",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 4u64",
        "        let cur = CLDR_SKEL_RECS[off]",
        "        if cur == sid { return .Some((read_u16_le(CLDR_SKEL_RECS, off + 1u64).to_u64(), CLDR_SKEL_RECS[off + 3u64].to_u64())) }",
        "        if cur < sid { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_skeleton_span(locale: Locale, sid: u8) -> (u64, u64) {",
        "    let qk = cldr_rs_qual_key24(locale)",
        "    if qk != 0u32 {",
        f"        let (s0, e0) = cldr_idx7_range(CLDR_SKEL_IDX, {len(sk_per_loc)}u64, qk)",
        "        if s0 < e0 { if cldr_skel_rec_in(s0, e0, sid) is .Some(v) { return v } }",
        "    }",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        f"        let (s1, e1) = cldr_idx7_range(CLDR_SKEL_IDX, {len(sk_per_loc)}u64, k1)",
        "        if s1 < e1 { if cldr_skel_rec_in(s1, e1, sid) is .Some(v) { return v } }",
        "    }",
        f"    let (se, ee) = cldr_idx7_range(CLDR_SKEL_IDX, {len(sk_per_loc)}u64, 0x{pack_lang3_u32('en'):06X}u32)",
        "    cldr_skel_rec_in(se, ee, sid) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_skeleton_str(locale: Locale, sid: u8) -> str {",
        "    let (off, len) = cldr_skeleton_span(locale, sid)",
        "    cldr_pool_str(CLDR_SKEL_IV_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_iv_rec_in(start: u64, end: u64, kind: u8, diff: u8) -> Option<(u64, u64)> {",
        "    let key: u16 = (kind.to_u16() << 8u16) | diff.to_u16()",
        "    let lo = start; let hi = end",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 5u64",
        "        let cur: u16 = (CLDR_IV_RECS[off].to_u16() << 8u16) | CLDR_IV_RECS[off + 1u64].to_u16()",
        "        if cur == key { return .Some((read_u16_le(CLDR_IV_RECS, off + 2u64).to_u64(), CLDR_IV_RECS[off + 4u64].to_u64())) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_interval_span(locale: Locale, kind: u8, diff: u8) -> (u64, u64) {",
        "    let qk = cldr_rs_qual_key24(locale)",
        "    if qk != 0u32 {",
        f"        let (s0, e0) = cldr_idx7_range(CLDR_IV_IDX, {len(iv_per_loc)}u64, qk)",
        "        if s0 < e0 { if cldr_iv_rec_in(s0, e0, kind, diff) is .Some(v) { return v } }",
        "    }",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        f"        let (s1, e1) = cldr_idx7_range(CLDR_IV_IDX, {len(iv_per_loc)}u64, k1)",
        "        if s1 < e1 { if cldr_iv_rec_in(s1, e1, kind, diff) is .Some(v) { return v } }",
        "    }",
        f"    let (se, ee) = cldr_idx7_range(CLDR_IV_IDX, {len(iv_per_loc)}u64, 0x{pack_lang3_u32('en'):06X}u32)",
        "    cldr_iv_rec_in(se, ee, kind, diff) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_interval_str(locale: Locale, kind: u8, diff: u8) -> str {",
        "    let (off, len) = cldr_interval_span(locale, kind, diff)",
        "    cldr_pool_str(CLDR_SKEL_IV_STRS, off, len)",
        "}",
        "",
    ]
    return "\n".join(lines)
