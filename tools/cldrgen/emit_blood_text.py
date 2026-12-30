"""Compact, tree-shakeable Blood table emitter for CLDR v48 date symbols."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_DATE_LOCALES,
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_region_u32,
    pack_u16_le,
)
from cldr_compress import CompressedStringPool

_ZH_HANT_KEY24 = pack_lang3_u32("zh") | 0x01
_EN_GB_KEY24 = pack_lang3_u32("en") | 0x01

_DATE_FALLBACK_KIND = {
    0: 0, 1: 1, 2: 0, 3: 1, 4: 4, 5: 5, 6: 4, 7: 5,
    8: 8, 9: 9, 10: 8, 11: 9, 12: 12, 13: 13, 14: 14,
}


def _date_loc_key24(loc: str) -> int:
    return _ZH_HANT_KEY24 if loc == "zh-Hant" else (_EN_GB_KEY24 if loc == "en-GB" else pack_lang3_u32(loc))


def _build_date_mw_bitpacked(
    emitted: dict[str, dict[tuple[int, int], str]],
    locs: list[str],
    ref_fn,
    pool_bytes: bytes,
) -> tuple[bytes, bytes, int, int]:
    """Packs months/weekdays into O(1) popcount-indexed 18-bit records (zero scan loops)."""
    active_locs = sorted(
        ((_date_loc_key24(loc), loc) for loc in locs if emitted.get(loc)),
        key=lambda kv: kv[0],
    )
    idx_buf = bytearray()
    bit_acc = 0
    bit_len = 0
    rec_buf = bytearray()
    rec_count = 0

    def push_bits18(val: int) -> None:
        nonlocal bit_acc, bit_len
        bit_acc |= (val & 0x3FFFF) << bit_len
        bit_len += 18
        while bit_len >= 8:
            rec_buf.append(bit_acc & 0xFF)
            bit_acc >>= 8
            bit_len -= 8

    for k24, loc in active_locs:
        base_rec = rec_count
        m_mask = 0
        w_mask = 0
        loc_map = emitted[loc]
        # Months first (kind 0..3, idx 0..11 -> bit 0..47)
        for kind in range(4):
            for idx in range(12):
                text = loc_map.get((kind, idx))
                if text is not None:
                    so, sl = ref_fn(text)
                    assert so < 8192 and sl < 32, f"mw18 overflow: {loc} so={so} sl={sl}"
                    m_mask |= 1 << (kind * 12 + idx)
                    push_bits18(so | (sl << 13))
                    rec_count += 1
        # Weekdays next (kind 4..7, idx 0..6 -> bit 0..27)
        for kind in range(4, 8):
            for idx in range(7):
                text = loc_map.get((kind, idx))
                if text is not None:
                    so, sl = ref_fn(text)
                    assert so < 8192 and sl < 32, f"mw18 overflow: {loc} so={so} sl={sl}"
                    w_mask |= 1 << ((kind - 4) * 7 + idx)
                    push_bits18(so | (sl << 13))
                    rec_count += 1
        idx_buf.extend(
            bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF])
            + pack_u16_le(base_rec)
            + m_mask.to_bytes(6, "little")
            + w_mask.to_bytes(4, "little")
        )
    if bit_len > 0:
        rec_buf.append(bit_acc & 0xFF)
    # 3 trailing pad bytes ensure read_u32_le(CLDR_MW_RECS, bit_off >> 3) is always in-bounds.
    rec_buf.extend(b"\x00\x00\x00")
    assert len(pool_bytes) < 8192, f"mw pool exceeds 13-bit offset: {len(pool_bytes)}"
    # Verify 100% lossless O(1) popcount decode for every emitted locale & slot.
    for i_loc, (_, loc) in enumerate(active_locs):
        ro = i_loc * 15
        base = int.from_bytes(idx_buf[ro + 3 : ro + 5], "little")
        mm = int.from_bytes(idx_buf[ro + 5 : ro + 11], "little")
        wm = int.from_bytes(idx_buf[ro + 11 : ro + 15], "little")
        m_tot = mm.bit_count()
        for (kid, idx), text in emitted[loc].items():
            if kid < 4:
                bit = kid * 12 + idx
                assert (mm >> bit) & 1
                ri = base + (mm & ((1 << bit) - 1)).bit_count()
            else:
                bit = (kid - 4) * 7 + idx
                assert (wm >> bit) & 1
                ri = base + m_tot + (wm & ((1 << bit) - 1)).bit_count()
            bo = (ri * 18) >> 3
            sh = (ri * 18) & 7
            v = (int.from_bytes(rec_buf[bo : bo + 4], "little") >> sh) & 0x3FFFF
            assert (v & 0x1FFF, v >> 13) == ref_fn(text), f"mw18 mismatch {loc} {kid}/{idx}"
    return bytes(idx_buf), bytes(rec_buf), rec_count, len(active_locs)


def _build_date_dp_table(
    emitted: dict[str, dict[tuple[int, int], str]],
    locs: list[str],
    ref_fn,
    pool_bytes: bytes,
) -> tuple[bytes, int, int]:
    """Packs dayPeriods into 7B fixed rows: [k24(3), am_off(1), am_len(1), pm_off(1), pm_len(1)]."""
    assert len(pool_bytes) <= 255, f"dp pool exceeds u8: {len(pool_bytes)}"
    active_locs = sorted(
        ((_date_loc_key24(loc), loc) for loc in locs if emitted.get(loc)),
        key=lambda kv: kv[0],
    )
    tbl = bytearray()
    rec_count = 0
    for k24, loc in active_locs:
        am = emitted[loc].get((14, 0))
        pm = emitted[loc].get((14, 1))
        am_o, am_l = ref_fn(am) if am is not None else (0, 0)
        pm_o, pm_l = ref_fn(pm) if pm is not None else (0, 0)
        if am is not None:
            assert 1 <= am_l <= 255
            rec_count += 1
        if pm is not None:
            assert 1 <= pm_l <= 255
            rec_count += 1
        tbl.extend(bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF, am_o, am_l, pm_o, pm_l]))
    return bytes(tbl), rec_count, len(active_locs)


def _build_date_group(
    ir_dates: dict[str, dict],
    locs: list[str],
    kind_keys: tuple[tuple[int, str], ...],
    compress: bool = False,
    mode: str = "qed4",
) -> tuple[bytes, bytes, bytes, bytes, bytes, bytes, int, int]:
    """Builds compact date symbol group, omitting exact fallback-identical rows."""
    emitted: dict[str, dict[tuple[int, int], str]] = {}

    def sim_lookup(loc: str, kind: int, idx: int) -> str | None:
        fb = _DATE_FALLBACK_KIND[kind]
        wide_fb = (fb & ~1) if (kind < 8 and (fb & 1) == 1) else fb
        chain = [loc]
        if "-" in loc:
            chain.append(loc.split("-", 1)[0])
        if "en" not in chain:
            chain.append("en")
        for cur in chain:
            cur_map = emitted.get(cur)
            if not cur_map:
                continue
            if (kind, idx) in cur_map:
                return cur_map[(kind, idx)]
            if fb != kind and (fb, idx) in cur_map:
                return cur_map[(fb, idx)]
            if wide_fb != fb and (wide_fb, idx) in cur_map:
                return cur_map[(wide_fb, idx)]
        return None

    # Process "en" first, then base locales, then qualified locales; emit wide before abbr, format before standalone.
    order = ["en"] + [l for l in locs if l != "en" and "-" not in l] + [l for l in locs if "-" in l]
    ordered_kinds = sorted(kind_keys, key=lambda kf: (0 if _DATE_FALLBACK_KIND[kf[0]] == kf[0] else 1, kf[0] & 1, kf[0]))

    for loc in order:
        if loc not in ir_dates:
            continue
        d = ir_dates[loc]
        loc_map: dict[tuple[int, int], str] = {}
        emitted[loc] = loc_map
        for kid, field in ordered_kinds:
            vals = d.get(field)
            if not vals:
                continue
            for idx, text in enumerate(vals):
                if sim_lookup(loc, kid, idx) != text:
                    loc_map[(kid, idx)] = text

    for loc in locs:
        d = ir_dates[loc]
        for kid, field in kind_keys:
            vals = d.get(field)
            if not vals:
                continue
            for idx, text in enumerate(vals):
                got = sim_lookup(loc, kid, idx)
                assert got == text, f"date dedup mismatch {loc} kind={kid} idx={idx}: {got!r} != {text!r}"

    if compress:
        cpool = CompressedStringPool(max_phrases=120)
        for loc_map in emitted.values():
            for text in loc_map.values():
                cpool.add(text)
        d1, d2_off, d2_buf, pool_bytes = cpool.tables()
        ref_fn = cpool.ref
    else:
        pool = StringPool()
        for loc_map in emitted.values():
            for text in loc_map.values():
                pool.add(text)
        pool.pack()
        d1, d2_off, d2_buf, pool_bytes = b"", b"", b"", pool.raw_bytes()
        ref_fn = pool.ref

    if mode == "mw18":
        idx_b, rec_b, rc, lc = _build_date_mw_bitpacked(emitted, locs, ref_fn, pool_bytes)
        return idx_b, rec_b, d1, d2_off, d2_buf, pool_bytes, rc, lc
    if mode == "dp7":
        tbl_b, rc, lc = _build_date_dp_table(emitted, locs, ref_fn, pool_bytes)
        return tbl_b, b"", d1, d2_off, d2_buf, pool_bytes, rc, lc

    active_locs = sorted(
        ((_date_loc_key24(loc), loc) for loc in locs if emitted.get(loc)),
        key=lambda kv: kv[0],
    )
    idx_buf = bytearray()
    rec_buf = bytearray()
    rec_count = 0
    for k24, loc in active_locs:
        start_i = rec_count
        for (kid, idx), text in sorted(emitted[loc].items()):
            so, sl = ref_fn(text)
            assert 0 <= kid <= 15 and 0 <= idx <= 15 and sl <= 255
            rec_buf.extend(bytes([(kid << 4) | idx]) + pack_u16_le(so) + bytes([sl]))
            rec_count += 1
        idx_buf.extend(
            bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF])
            + pack_u16_le(start_i) + pack_u16_le(rec_count)
        )
    assert len(pool_bytes) <= 65535, f"date pool exceeds u16: {len(pool_bytes)}"
    return bytes(idx_buf), bytes(rec_buf), d1, d2_off, d2_buf, pool_bytes, rec_count, len(active_locs)


def render_cldr_dates_blood(ir: dict) -> str:
    """Emits `data/cldr_dates.blood` split into tree-shakeable months/weekdays vs quarters/eras/dayPeriods."""
    ir_dates: dict[str, dict] = ir["dates"]
    base_locs = [loc for loc in sorted(set(CORE_DATE_LOCALES) | {"zh-Hant"}) if loc in ir_dates]
    dp_locs = [loc for loc in sorted(set(CORE_DATE_LOCALES) | {"zh-Hant", "en-GB"}) if loc in ir_dates]

    mw_kinds = (
        (0, "mf_w"), (1, "mf_a"), (2, "ms_w"), (3, "ms_a"),
        (4, "df_w"), (5, "df_a"), (6, "ds_w"), (7, "ds_a"),
    )
    qe_kinds = (
        (8, "qf_w"), (9, "qf_a"), (10, "qs_w"), (11, "qs_a"),
        (12, "e_w"), (13, "e_a"),
    )
    dp_kinds = ((14, "dp"),)
    mw_idx, mw_rec, mw_d1, mw_d2o, mw_d2b, mw_str, mw_n, mw_lc = _build_date_group(ir_dates, base_locs, mw_kinds, compress=True, mode="mw18")
    qed_idx, qed_rec, _, _, _, qed_str, qed_n, qed_lc = _build_date_group(ir_dates, base_locs, qe_kinds, compress=False, mode="qed4")
    dp_tbl, _, _, _, _, dp_str, dp_n, dp_lc = _build_date_group(ir_dates, dp_locs, dp_kinds, compress=False, mode="dp7")

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Tree-shakeable months/weekdays ({mw_n}), quarters/eras ({qed_n}), and dayPeriods ({dp_n}) across {len(base_locs)} locales.",
        "namespace i18n",
        "",
        f"priv const CLDR_MW_IDX: [u8; {len(mw_idx)}] = {format_blood_bytes_literal(mw_idx)}",
        f"priv const CLDR_MW_RECS: [u8; {len(mw_rec)}] = {format_blood_bytes_literal(mw_rec)}",
        f"priv const CLDR_MW_D1: [u8; {len(mw_d1)}] = {format_blood_bytes_literal(mw_d1)}",
        f"priv const CLDR_MW_D2_OFF: [u8; {len(mw_d2o)}] = {format_blood_bytes_literal(mw_d2o)}",
        f"priv const CLDR_MW_D2_BUF: [u8; {len(mw_d2b)}] = {format_blood_bytes_literal(mw_d2b)}",
        f"priv const CLDR_MW_STRS: [u8; {len(mw_str)}] = {format_blood_bytes_literal(mw_str)}",
        f"priv const CLDR_QED_IDX: [u8; {len(qed_idx)}] = {format_blood_bytes_literal(qed_idx)}",
        f"priv const CLDR_QED_RECS: [u8; {len(qed_rec)}] = {format_blood_bytes_literal(qed_rec)}",
        f"priv const CLDR_QED_STRS: [u8; {len(qed_str)}] = {format_blood_bytes_literal(qed_str)}",
        f"priv const CLDR_DP_TBL: [u8; {len(dp_tbl)}] = {format_blood_bytes_literal(dp_tbl)}",
        f"priv const CLDR_DP_STRS: [u8; {len(dp_str)}] = {format_blood_bytes_literal(dp_str)}",
        "",
        "priv fn cldr_mw_find_row(key: u32) -> Option<u64> {",
        f"    let lo = 0u64; let hi = {mw_lc}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let ro = mid * 15u64",
        "        let cur = read_u24_be(CLDR_MW_IDX, ro)",
        "        if cur == key { return .Some(ro) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_mw_slot(ro: u64, kind: u8, idx: u8) -> Option<(u64, u64)> {",
        "    let base = read_u16_le(CLDR_MW_IDX, ro + 3u64).to_u64()",
        "    let mm = read_u32_le(CLDR_MW_IDX, ro + 5u64).to_u64() | (read_u16_le(CLDR_MW_IDX, ro + 9u64).to_u64() << 32u64)",
        "    let ri: u64 = if kind < 4u8 {",
        "        let bit = kind.to_u64() * 12u64 + idx.to_u64()",
        "        if ((mm >> bit) & 1u64) == 0u64 { return .None }",
        "        base + std.u64.popcount(mm & ((1u64 << bit) - 1u64))",
        "    } else {",
        "        let wm = read_u32_le(CLDR_MW_IDX, ro + 11u64).to_u64()",
        "        let bit = (kind - 4u8).to_u64() * 7u64 + idx.to_u64()",
        "        if ((wm >> bit) & 1u64) == 0u64 { return .None }",
        "        base + std.u64.popcount(mm) + std.u64.popcount(wm & ((1u64 << bit) - 1u64))",
        "    }",
        "    let bo = ri * 18u64",
        "    let v = (read_u32_le(CLDR_MW_RECS, bo >> 3u64) >> (bo & 7u64).to_u32()) & 0x3FFFFu32",
        "    .Some(((v & 0x1FFFu32).to_u64(), (v >> 13u32).to_u64()))",
        "}",
        "",
        "priv fn cldr_mw_try(ro: u64, kind: u8, fb: u8, wide_fb: u8, idx: u8) -> Option<(u64, u64)> {",
        "    if cldr_mw_slot(ro, kind, idx) is .Some(v) { return .Some(v) }",
        "    if fb != kind { if cldr_mw_slot(ro, fb, idx) is .Some(v) { return .Some(v) } }",
        "    if wide_fb != fb { if cldr_mw_slot(ro, wide_fb, idx) is .Some(v) { return .Some(v) } }",
        "    .None",
        "}",
        "",
        "priv fn cldr_mw_span(locale: Locale, kind: u8, fallback_kind: u8, idx: u8) -> (u64, u64) {",
        "    let wide_fb: u8 = if (fallback_kind & 1u8) == 1u8 { fallback_kind & 0xFEu8 } else { fallback_kind }",
        "    if locale.language == LANG_ZH && locale.script == .Some(SCR_HANT) {",
        f"        if cldr_mw_find_row(0x{_ZH_HANT_KEY24:06X}u32) is .Some(r0) {{ if cldr_mw_try(r0, kind, fallback_kind, wide_fb, idx) is .Some(v) {{ return v }} }}",
        "    }",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        "        if cldr_mw_find_row(k1) is .Some(r1) { if cldr_mw_try(r1, kind, fallback_kind, wide_fb, idx) is .Some(v) { return v } }",
        "    }",
        f"    if cldr_mw_find_row(0x{pack_lang3_u32('en'):06X}u32) is .Some(re) {{ if cldr_mw_try(re, kind, fallback_kind, wide_fb, idx) is .Some(v) {{ return v }} }}",
        "    (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_dp_find(key: u32, idx: u8) -> Option<(u64, u64)> {",
        f"    let lo = 0u64; let hi = {dp_lc}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let ro = mid * 7u64",
        "        let cur = read_u24_be(CLDR_DP_TBL, ro)",
        "        if cur == key {",
        "            let eo = ro + (if idx == 0u8 { 3u64 } else { 5u64 })",
        "            let sl = CLDR_DP_TBL[eo + 1u64].to_u64()",
        "            if sl > 0u64 { return .Some((CLDR_DP_TBL[eo].to_u64(), sl)) }",
        "            return .None",
        "        }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_dp_span(locale: Locale, idx: u8) -> (u64, u64) {",
        "    if locale.language == LANG_ZH && locale.script == .Some(SCR_HANT) {",
        f"        if cldr_dp_find(0x{_ZH_HANT_KEY24:06X}u32, idx) is .Some(v) {{ return v }}",
        "    } else if locale.language == LANG_EN && locale.r#region == .Some(Region { raw: "
        + f"0x{pack_region_u32('GB'):08X}u32 }}) {{",
        f"        if cldr_dp_find(0x{_EN_GB_KEY24:06X}u32, idx) is .Some(v) {{ return v }}",
        "    }",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        "        if cldr_dp_find(k1, idx) is .Some(v) { return v }",
        "    }",
        f"    cldr_dp_find(0x{pack_lang3_u32('en'):06X}u32, idx) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_date_span_in(recs: [u8], start: u64, end: u64, kind: u8, idx: u8) -> Option<(u64, u64)> {",
        "    let key: u8 = (kind << 4u8) | idx",
        "    let lo = start; let hi = end",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 4u64",
        "        let cur = recs[off]",
        "        if cur == key {",
        "            return .Some((read_u16_le(recs, off + 1u64).to_u64(), recs[off + 3u64].to_u64()))",
        "        }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_date_span_try(recs: [u8], s: u64, e: u64, kind: u8, fb: u8, wide_fb: u8, idx: u8) -> Option<(u64, u64)> {",
        "    if cldr_date_span_in(recs, s, e, kind, idx) is .Some(v) { return .Some(v) }",
        "    if fb != kind { if cldr_date_span_in(recs, s, e, fb, idx) is .Some(v) { return .Some(v) } }",
        "    if wide_fb != fb { if cldr_date_span_in(recs, s, e, wide_fb, idx) is .Some(v) { return .Some(v) } }",
        "    .None",
        "}",
        "",
        "priv fn cldr_date_span_from(idx_tbl: [u8], idx_cnt: u64, recs: [u8], locale: Locale, kind: u8, fallback_kind: u8, idx: u8) -> (u64, u64) {",
        "    let wide_fb: u8 = if kind < 8u8 && (fallback_kind & 1u8) == 1u8 { fallback_kind & 0xFEu8 } else { fallback_kind }",
        "    let qual_key: u32 = if locale.language == LANG_ZH && locale.script == .Some(SCR_HANT) { "
        + f"0x{_ZH_HANT_KEY24:06X}u32 }} else if locale.language == LANG_EN && locale.r#region == .Some(Region {{ raw: 0x{pack_region_u32('GB'):08X}u32 }}) {{ 0x{_EN_GB_KEY24:06X}u32 }} else {{ 0u32 }}",
        "    if qual_key != 0u32 {",
        "        let (s0, e0) = cldr_idx7_range(idx_tbl, idx_cnt, qual_key)",
        "        if s0 < e0 { if cldr_date_span_try(recs, s0, e0, kind, fallback_kind, wide_fb, idx) is .Some(v) { return v } }",
        "    }",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        "        let (s1, e1) = cldr_idx7_range(idx_tbl, idx_cnt, k1)",
        "        if s1 < e1 { if cldr_date_span_try(recs, s1, e1, kind, fallback_kind, wide_fb, idx) is .Some(v) { return v } }",
        "    }",
        f"    let (se, ee) = cldr_idx7_range(idx_tbl, idx_cnt, 0x{pack_lang3_u32('en'):06X}u32)",
        "    cldr_date_span_try(recs, se, ee, kind, fallback_kind, wide_fb, idx) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_mw_symbol(locale: Locale, kind: u8, fallback_kind: u8, idx: u8) -> str {",
        "    let (off, len) = cldr_mw_span(locale, kind, fallback_kind, idx)",
        "    cldr_bpe_str(CLDR_MW_D1, CLDR_MW_D2_OFF, CLDR_MW_D2_BUF, CLDR_MW_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_push_mw_symbol_into(locale: Locale, kind: u8, fallback_kind: u8, idx: u8, mut out: std.bytes.Bytes) {",
        "    let (off, len) = cldr_mw_span(locale, kind, fallback_kind, idx)",
        "    cldr_bpe_write_into(CLDR_MW_D1, CLDR_MW_D2_OFF, CLDR_MW_D2_BUF, CLDR_MW_STRS, off, len, mut out)",
        "}",
        "",
        "priv fn cldr_qed_span(locale: Locale, kind: u8, fallback_kind: u8, idx: u8) -> (u64, u64) {",
        f"    cldr_date_span_from(CLDR_QED_IDX, {qed_lc}u64, CLDR_QED_RECS, locale, kind, fallback_kind, idx)",
        "}",
        "",
        "priv fn cldr_qed_symbol(locale: Locale, kind: u8, fallback_kind: u8, idx: u8) -> str {",
        "    let (off, len) = cldr_qed_span(locale, kind, fallback_kind, idx)",
        "    cldr_pool_str(CLDR_QED_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_dp_symbol(locale: Locale, idx: u8) -> str {",
        "    let (off, len) = cldr_dp_span(locale, idx)",
        "    cldr_pool_str(CLDR_DP_STRS, off, len)",
        "}",
        "",
    ]
    return "\n".join(lines)
