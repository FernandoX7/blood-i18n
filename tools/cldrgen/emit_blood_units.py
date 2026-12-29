"""Compact, independently tree-shakeable Blood emitters for CLDR v48 units, ranges, skeletons, and intervals."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_BASE_UNIT_KEYS,
    CLDR_VERSION,
    CORE_DATE_LOCALES,
    CORE_UNIT_LOCALES,
    DATE_INTERVAL_GROUPS,
    DATE_SKELETON_KEYS,
    PLURAL_CAT_TO_ID,
    UNIT_WIDTHS,
    UNIT_WIDTH_TO_ID,
    format_blood_bytes_literal,
    split_locale_key,
)
from emit_blood_core import StringPool, pack_lang3_u32, pack_u16_le, pack_u32_le


def _encode_unit_prefix(pat: str) -> tuple[int, str]:
    """Prefix-codes common '{0} ', '{0}', '{0}\\u00A0', '{0}\\u202F' unit patterns to shrink UTF-8 string pools."""
    if pat.startswith("{0} ") and "{0}" not in pat[4:]:
        return 1, pat[4:]
    if pat.startswith("{0}\u00a0") and "{0}" not in pat[4:]:
        return 3, pat[4:]
    if pat.startswith("{0}\u202f") and "{0}" not in pat[4:]:
        return 4, pat[4:]
    if pat.startswith("{0}") and "{0}" not in pat[3:]:
        return 2, pat[3:]
    return 0, pat


def _resolve_locale_dict(table: dict[str, dict], loc: str) -> dict:
    if loc in table:
        return table[loc]
    if "-" in loc:
        parent = loc.rsplit("-", 1)[0]
        if parent in table:
            return table[parent]
    return {}


def _fallback_locale_dict(table: dict[str, dict], loc: str) -> dict:
    if "-" in loc:
        return _resolve_locale_dict(table, loc.split("-", 1)[0])
    return _resolve_locale_dict(table, "en")


def _build_unit_width_tables(
    ir_units: dict[str, dict],
    loc_keys: list[tuple[int, int, str]],
    width: str,
) -> tuple[bytes, bytes, bytes, int]:
    pool = StringPool()
    en_w = _resolve_locale_dict(ir_units, "en").get(width, {})
    idx_buf = bytearray()
    rec_buf = bytearray()
    rec_count = 0
    for l3, qr, loc in loc_keys:
        w_map = _resolve_locale_dict(ir_units, loc).get(width, {})
        fb_w = _fallback_locale_dict(ir_units, loc).get(width, {})
        start_i = rec_count
        for uid, ukey in enumerate(CLDR_BASE_UNIT_KEYS):
            pats = w_map.get(ukey)
            if not pats:
                continue
            fb_pats = fb_w.get(ukey) or en_w.get(ukey)
            if loc != "en" and pats == fb_pats:
                continue
            if "*" in pats:
                pfx, body = _encode_unit_prefix(pats["*"])
                so, sl = pool.intern(body)
                assert sl <= 255, f"unit suffix too long ({sl}): {body!r}"
                rec_buf.extend(bytes([uid, (pfx << 4) | 0x0F]) + pack_u16_le(so) + bytes([sl]))
                rec_count += 1
            else:
                other_pat = pats.get("other")
                for cname, pat in sorted(pats.items()):
                    if cname not in PLURAL_CAT_TO_ID:
                        continue
                    if cname != "other" and other_pat is not None and pat == other_pat:
                        continue
                    pfx, body = _encode_unit_prefix(pat)
                    so, sl = pool.intern(body)
                    assert sl <= 255, f"unit suffix too long ({sl}): {body!r}"
                    cid = PLURAL_CAT_TO_ID[cname]
                    rec_buf.extend(bytes([uid, (pfx << 4) | cid]) + pack_u16_le(so) + bytes([sl]))
                    rec_count += 1
        idx_buf.extend(
            bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
            + pack_u32_le(qr) + pack_u16_le(start_i) + pack_u16_le(rec_count)
        )
    pool_bytes = pool.raw_bytes()
    assert len(pool_bytes) <= 65535, f"unit {width} pool exceeds u16: {len(pool_bytes)}"
    return bytes(idx_buf), bytes(rec_buf), pool_bytes, rec_count


def render_cldr_units_blood(ir: dict) -> str:
    """Emits `data/cldr_units.blood` with independent Short/Narrow/Long/Per pools for WASM tree-shaking."""
    ir_units: dict[str, dict] = ir["units"]
    loc_keys: list[tuple[int, int, str]] = []
    for loc in sorted(set(CORE_UNIT_LOCALES)):
        parts = loc.split("-")
        loc_keys.append((pack_lang3_u32(parts[0]), split_locale_key(loc)[1], loc))
    loc_keys.sort(key=lambda x: (x[0], x[1]))

    s_idx, s_rec, s_str, s_n = _build_unit_width_tables(ir_units, loc_keys, "short")
    n_idx, n_rec, n_str, n_n = _build_unit_width_tables(ir_units, loc_keys, "narrow")
    l_idx, l_rec, l_str, l_n = _build_unit_width_tables(ir_units, loc_keys, "long")

    # Independent `per` compound patterns (11 B/rec: lang3, qual, width, off:u16, len:u8).
    per_pool = StringPool()
    en_per = _resolve_locale_dict(ir_units, "en").get("per", {})
    per_rows: list[tuple[tuple[int, int, int], bytes]] = []
    for l3, qr, loc in loc_keys:
        pmap = _resolve_locale_dict(ir_units, loc).get("per", {})
        fb_per = _fallback_locale_dict(ir_units, loc).get("per", {})
        for width in UNIT_WIDTHS:
            wid = UNIT_WIDTH_TO_ID[width]
            pat = pmap.get(width)
            if not pat:
                continue
            if loc != "en" and pat == (fb_per.get(width) or en_per.get(width)):
                continue
            so, sl = per_pool.intern(pat)
            assert sl <= 255
            rec = (
                bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
                + pack_u32_le(qr) + bytes([wid]) + pack_u16_le(so) + bytes([sl])
            )
            per_rows.append(((l3, qr, wid), rec))
    per_rows.sort(key=lambda kv: kv[0])
    per_tbl = b"".join(r for _, r in per_rows)
    per_str = per_pool.raw_bytes()

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Independently tree-shakeable CLDR unit pools: short ({s_n}), narrow ({n_n}), long ({l_n}), per ({len(per_rows)}) across {len(loc_keys)} locales.",
        "namespace i18n",
        "",
        f"priv const CLDR_UNIT_S_IDX: [u8; {len(s_idx)}] = {format_blood_bytes_literal(s_idx)}",
        f"priv const CLDR_UNIT_S_RECS: [u8; {len(s_rec)}] = {format_blood_bytes_literal(s_rec)}",
        f"priv const CLDR_UNIT_S_STRS: [u8; {len(s_str)}] = {format_blood_bytes_literal(s_str)}",
        f"priv const CLDR_UNIT_N_IDX: [u8; {len(n_idx)}] = {format_blood_bytes_literal(n_idx)}",
        f"priv const CLDR_UNIT_N_RECS: [u8; {len(n_rec)}] = {format_blood_bytes_literal(n_rec)}",
        f"priv const CLDR_UNIT_N_STRS: [u8; {len(n_str)}] = {format_blood_bytes_literal(n_str)}",
        f"priv const CLDR_UNIT_L_IDX: [u8; {len(l_idx)}] = {format_blood_bytes_literal(l_idx)}",
        f"priv const CLDR_UNIT_L_RECS: [u8; {len(l_rec)}] = {format_blood_bytes_literal(l_rec)}",
        f"priv const CLDR_UNIT_L_STRS: [u8; {len(l_str)}] = {format_blood_bytes_literal(l_str)}",
        f"priv const CLDR_UNIT_PER_TBL: [u8; {len(per_tbl)}] = {format_blood_bytes_literal(per_tbl)}",
        f"priv const CLDR_UNIT_PER_STRS: [u8; {len(per_str)}] = {format_blood_bytes_literal(per_str)}",
        "",
        "priv fn cldr_unit_loc_range_in(idx_tbl: [u8], lang: Language, qual_raw: u32) -> (u64, u64) {",
        "    let .Some(k1) = lang_to_key24(lang) else { return (0u64, 0u64) }",
        f"    let lo = 0u64; let hi = {len(loc_keys)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 11u64",
        "        let cl = read_u24_be(idx_tbl, off)",
        "        let cq = read_u32_le(idx_tbl, off + 3u64)",
        "        if cl == k1 && cq == qual_raw {",
        "            return (read_u16_le(idx_tbl, off + 7u64).to_u64(), read_u16_le(idx_tbl, off + 9u64).to_u64())",
        "        }",
        "        if cl < k1 || (cl == k1 && cq < qual_raw) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_unit_rec_in(recs: [u8], start: u64, end: u64, uid: u8, want_cat: u8) -> Option<(u8, u64, u64)> {",
        "    let lo = start; let hi = end",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        if recs[mid * 5u64] < uid { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    let fb: Option<(u8, u64, u64)> = .None",
        "    let i = lo",
        "    while i < end {",
        "        let off = i * 5u64",
        "        if recs[off] != uid { break }",
        "        let cp = recs[off + 1u64]",
        "        let cat = cp & 0x0Fu8",
        "        let pfx = cp >> 4u8",
        "        let so = read_u16_le(recs, off + 2u64).to_u64()",
        "        let sl = recs[off + 4u64].to_u64()",
        "        if cat == want_cat || cat == 0x0Fu8 { return .Some((pfx, so, sl)) }",
        "        if cat == 5u8 { fb = .Some((pfx, so, sl)) }",
        "        i = i + 1u64",
        "    }",
        "    fb",
        "}",
        "",
        "priv fn cldr_unit_lookup_in(idx_tbl: [u8], recs: [u8], locale: Locale, uid: u8, cat: PluralCategory) -> (u8, u64, u64) {",
        "    let want = plural_category_index(cat).to_u8()",
        "    if locale.script is .Some(s) {",
        "        let (s0, e0) = cldr_unit_loc_range_in(idx_tbl, locale.language, s.raw)",
        "        if s0 < e0 {",
        "            if cldr_unit_rec_in(recs, s0, e0, uid, want) is .Some(v) { return v }",
        "        }",
        "    }",
        "    let (s1, e1) = cldr_unit_loc_range_in(idx_tbl, locale.language, 0u32)",
        "    if s1 < e1 {",
        "        if cldr_unit_rec_in(recs, s1, e1, uid, want) is .Some(v) { return v }",
        "    }",
        "    let (se, ee) = cldr_unit_loc_range_in(idx_tbl, LANG_EN, 0u32)",
        "    cldr_unit_rec_in(recs, se, ee, uid, want) ?? (0u8, 0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_unit_short_span(locale: Locale, uid: u8, cat: PluralCategory) -> (u8, u64, u64) {",
        "    cldr_unit_lookup_in(CLDR_UNIT_S_IDX, CLDR_UNIT_S_RECS, locale, uid, cat)",
        "}",
        "",
        "priv fn cldr_unit_narrow_span(locale: Locale, uid: u8, cat: PluralCategory) -> (u8, u64, u64) {",
        "    cldr_unit_lookup_in(CLDR_UNIT_N_IDX, CLDR_UNIT_N_RECS, locale, uid, cat)",
        "}",
        "",
        "priv fn cldr_unit_long_span(locale: Locale, uid: u8, cat: PluralCategory) -> (u8, u64, u64) {",
        "    cldr_unit_lookup_in(CLDR_UNIT_L_IDX, CLDR_UNIT_L_RECS, locale, uid, cat)",
        "}",
        "",
        "priv fn cldr_unit_per_search(lang: Language, qual_raw: u32, wid: u8) -> Option<(u64, u64)> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        f"    let lo = 0u64; let hi = {len(per_rows)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 11u64",
        "        let cl = read_u24_be(CLDR_UNIT_PER_TBL, off)",
        "        let cq = read_u32_le(CLDR_UNIT_PER_TBL, off + 3u64)",
        "        let cw = CLDR_UNIT_PER_TBL[off + 7u64]",
        "        if cl == k1 && cq == qual_raw && cw == wid {",
        "            return .Some((read_u16_le(CLDR_UNIT_PER_TBL, off + 8u64).to_u64(), CLDR_UNIT_PER_TBL[off + 10u64].to_u64()))",
        "        }",
        "        if cl < k1 || (cl == k1 && (cq < qual_raw || (cq == qual_raw && cw < wid))) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_unit_per_span(locale: Locale, wid: u8) -> (u64, u64) {",
        "    if locale.script is .Some(s) {",
        "        if cldr_unit_per_search(locale.language, s.raw, wid) is .Some(v) { return v }",
        "    }",
        "    if cldr_unit_per_search(locale.language, 0u32, wid) is .Some(v) { return v }",
        "    cldr_unit_per_search(LANG_EN, 0u32, wid) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_unit_per_str(locale: Locale, wid: u8) -> str {",
        "    let (off, len) = cldr_unit_per_span(locale, wid)",
        "    cldr_pool_str(CLDR_UNIT_PER_STRS, off, len)",
        "}",
        "",
    ]
    return "\n".join(lines)


def render_cldr_ranges_skeletons_blood(ir: dict) -> str:
    """Emits `data/cldr_ranges_skeletons.blood` with independent Ranges, Skeletons, and Intervals pools."""
    ir_ranges: dict[str, dict] = ir["ranges"]
    ir_skels: dict[str, dict] = ir["skeletons"]
    ir_ivs: dict[str, dict] = ir["intervals"]
    loc_keys: list[tuple[int, int, str]] = []
    for loc in sorted(set(CORE_DATE_LOCALES) | {"zh-Hant", "en-GB"}):
        parts = loc.split("-")
        loc_keys.append((pack_lang3_u32(parts[0]), split_locale_key(loc)[1], loc))
    loc_keys.sort(key=lambda x: (x[0], x[1]))

    # 1. Independent Pool: Range patterns & time separators (13 B/loc).
    rng_pool = StringPool()
    rng_buf = bytearray()
    for l3, qr, loc in loc_keys:
        ne = _resolve_locale_dict(ir_ranges, loc)
        rng_s = ne.get("rng", "{0}\u2013{1}")
        tsep_s = ne.get("tsep", ":")
        ro, rl = rng_pool.intern(rng_s)
        to, tl = rng_pool.intern(tsep_s)
        rng_buf.extend(
            bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
            + pack_u32_le(qr) + pack_u16_le(ro) + bytes([rl]) + pack_u16_le(to) + bytes([tl])
        )
    rng_strs = rng_pool.raw_bytes()

    # 2. Independent Pool: Date/time availableFormats skeletons (dedup vs en).
    sk_pool = StringPool()
    en_sk = _resolve_locale_dict(ir_skels, "en")
    sk_idx = bytearray()
    sk_rec = bytearray()
    sk_n = 0
    for l3, qr, loc in loc_keys:
        sk_map = _resolve_locale_dict(ir_skels, loc)
        fb_sk = _fallback_locale_dict(ir_skels, loc)
        s0 = sk_n
        for sid, sk_key in enumerate(DATE_SKELETON_KEYS):
            val = sk_map.get(sk_key)
            if not val:
                continue
            if loc != "en" and val == (fb_sk.get(sk_key) or en_sk.get(sk_key)):
                continue
            so, sl = sk_pool.intern(val)
            assert sl <= 255
            sk_rec.extend(bytes([sid]) + pack_u16_le(so) + bytes([sl]))
            sk_n += 1
        sk_idx.extend(
            bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
            + pack_u32_le(qr) + pack_u16_le(s0) + pack_u16_le(sk_n)
        )
    sk_strs = sk_pool.raw_bytes()

    # 3. Independent Pool: Date/time intervalFormats (dedup vs en).
    iv_pool = StringPool()
    en_iv = _resolve_locale_dict(ir_ivs, "en")
    iv_idx = bytearray()
    iv_rec = bytearray()
    iv_n = 0
    for l3, qr, loc in loc_keys:
        iv_map = _resolve_locale_dict(ir_ivs, loc)
        fb_iv = _fallback_locale_dict(ir_ivs, loc)
        s0 = iv_n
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
                so, sl = iv_pool.intern(val)
                assert sl <= 255
                iv_rec.extend(bytes([kid, did]) + pack_u16_le(so) + bytes([sl]))
                iv_n += 1
        fb = iv_map.get("fb")
        fb_parent = fb_iv.get("fb") or en_iv.get("fb")
        if isinstance(fb, str) and fb and (loc == "en" or fb != fb_parent):
            so, sl = iv_pool.intern(fb)
            assert sl <= 255
            iv_rec.extend(bytes([7, 0]) + pack_u16_le(so) + bytes([sl]))
            iv_n += 1
        iv_idx.extend(
            bytes([(l3 >> 16) & 0xFF, (l3 >> 8) & 0xFF, l3 & 0xFF])
            + pack_u32_le(qr) + pack_u16_le(s0) + pack_u16_le(iv_n)
        )
    iv_strs = iv_pool.raw_bytes()

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Tree-shakeable ranges/timeSeps ({len(loc_keys)}), skeletons ({sk_n}), and date intervals ({iv_n}) across {len(loc_keys)} locales.",
        "namespace i18n",
        "",
        f"priv const CLDR_RANGE_TBL: [u8; {len(rng_buf)}] = {format_blood_bytes_literal(bytes(rng_buf))}",
        f"priv const CLDR_RANGE_STRS: [u8; {len(rng_strs)}] = {format_blood_bytes_literal(rng_strs)}",
        f"priv const CLDR_SKEL_IDX: [u8; {len(sk_idx)}] = {format_blood_bytes_literal(bytes(sk_idx))}",
        f"priv const CLDR_SKEL_RECS: [u8; {len(sk_rec)}] = {format_blood_bytes_literal(bytes(sk_rec))}",
        f"priv const CLDR_SKEL_STRS: [u8; {len(sk_strs)}] = {format_blood_bytes_literal(sk_strs)}",
        f"priv const CLDR_IV_IDX: [u8; {len(iv_idx)}] = {format_blood_bytes_literal(bytes(iv_idx))}",
        f"priv const CLDR_IV_RECS: [u8; {len(iv_rec)}] = {format_blood_bytes_literal(bytes(iv_rec))}",
        f"priv const CLDR_IV_STRS: [u8; {len(iv_strs)}] = {format_blood_bytes_literal(iv_strs)}",
        "",
        "priv fn cldr_range_row_in(lang: Language, qual_raw: u32) -> Option<u64> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        f"    let lo = 0u64; let hi = {len(loc_keys)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 13u64",
        "        let cl = read_u24_be(CLDR_RANGE_TBL, off)",
        "        let cq = read_u32_le(CLDR_RANGE_TBL, off + 3u64)",
        "        if cl == k1 && cq == qual_raw { return .Some(off) }",
        "        if cl < k1 || (cl == k1 && cq < qual_raw) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_range_row_for(locale: Locale) -> u64 {",
        "    if locale.r#region is .Some(r) {",
        "        if cldr_range_row_in(locale.language, r.raw) is .Some(v) { return v }",
        "    }",
        "    if locale.script is .Some(s) {",
        "        if cldr_range_row_in(locale.language, s.raw) is .Some(v) { return v }",
        "    }",
        "    if cldr_range_row_in(locale.language, 0u32) is .Some(v) { return v }",
        "    cldr_range_row_in(LANG_EN, 0u32) ?? 0u64",
        "}",
        "",
        "priv fn cldr_range_span(locale: Locale) -> (u64, u64) {",
        "    let row = cldr_range_row_for(locale)",
        "    (read_u16_le(CLDR_RANGE_TBL, row + 7u64).to_u64(), CLDR_RANGE_TBL[row + 9u64].to_u64())",
        "}",
        "",
        "priv fn cldr_range_pattern(locale: Locale) -> str {",
        "    let (off, len) = cldr_range_span(locale)",
        "    cldr_pool_str(CLDR_RANGE_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_time_sep_span(locale: Locale) -> (u64, u64) {",
        "    let row = cldr_range_row_for(locale)",
        "    (read_u16_le(CLDR_RANGE_TBL, row + 10u64).to_u64(), CLDR_RANGE_TBL[row + 12u64].to_u64())",
        "}",
        "",
        "priv fn cldr_time_separator(locale: Locale) -> str {",
        "    let (off, len) = cldr_time_sep_span(locale)",
        "    cldr_pool_str(CLDR_RANGE_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_rs_loc_range_in(idx_tbl: [u8], lang: Language, qual_raw: u32) -> (u64, u64) {",
        "    let .Some(k1) = lang_to_key24(lang) else { return (0u64, 0u64) }",
        f"    let lo = 0u64; let hi = {len(loc_keys)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 11u64",
        "        let cl = read_u24_be(idx_tbl, off)",
        "        let cq = read_u32_le(idx_tbl, off + 3u64)",
        "        if cl == k1 && cq == qual_raw {",
        "            return (read_u16_le(idx_tbl, off + 7u64).to_u64(), read_u16_le(idx_tbl, off + 9u64).to_u64())",
        "        }",
        "        if cl < k1 || (cl == k1 && cq < qual_raw) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (0u64, 0u64)",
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
        "    if locale.r#region is .Some(r) {",
        "        let (s0, e0) = cldr_rs_loc_range_in(CLDR_SKEL_IDX, locale.language, r.raw)",
        "        if s0 < e0 { if cldr_skel_rec_in(s0, e0, sid) is .Some(v) { return v } }",
        "    }",
        "    if locale.script is .Some(s) {",
        "        let (s1, e1) = cldr_rs_loc_range_in(CLDR_SKEL_IDX, locale.language, s.raw)",
        "        if s1 < e1 { if cldr_skel_rec_in(s1, e1, sid) is .Some(v) { return v } }",
        "    }",
        "    let (s2, e2) = cldr_rs_loc_range_in(CLDR_SKEL_IDX, locale.language, 0u32)",
        "    if s2 < e2 { if cldr_skel_rec_in(s2, e2, sid) is .Some(v) { return v } }",
        "    let (se, ee) = cldr_rs_loc_range_in(CLDR_SKEL_IDX, LANG_EN, 0u32)",
        "    cldr_skel_rec_in(se, ee, sid) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_skeleton_str(locale: Locale, sid: u8) -> str {",
        "    let (off, len) = cldr_skeleton_span(locale, sid)",
        "    cldr_pool_str(CLDR_SKEL_STRS, off, len)",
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
        "    if locale.r#region is .Some(r) {",
        "        let (s0, e0) = cldr_rs_loc_range_in(CLDR_IV_IDX, locale.language, r.raw)",
        "        if s0 < e0 { if cldr_iv_rec_in(s0, e0, kind, diff) is .Some(v) { return v } }",
        "    }",
        "    if locale.script is .Some(s) {",
        "        let (s1, e1) = cldr_rs_loc_range_in(CLDR_IV_IDX, locale.language, s.raw)",
        "        if s1 < e1 { if cldr_iv_rec_in(s1, e1, kind, diff) is .Some(v) { return v } }",
        "    }",
        "    let (s2, e2) = cldr_rs_loc_range_in(CLDR_IV_IDX, locale.language, 0u32)",
        "    if s2 < e2 { if cldr_iv_rec_in(s2, e2, kind, diff) is .Some(v) { return v } }",
        "    let (se, ee) = cldr_rs_loc_range_in(CLDR_IV_IDX, LANG_EN, 0u32)",
        "    cldr_iv_rec_in(se, ee, kind, diff) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_interval_str(locale: Locale, kind: u8, diff: u8) -> str {",
        "    let (off, len) = cldr_interval_span(locale, kind, diff)",
        "    cldr_pool_str(CLDR_IV_STRS, off, len)",
        "}",
        "",
    ]
    return "\n".join(lines)
