"""Compact, tree-shakeable Blood table emitters for CLDR v48 date symbols and DisplayNames."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_DATE_LOCALES,
    CORE_DISPLAY_LANG_TARGETS,
    CORE_DISPLAY_REGIONS,
    CORE_DISPLAY_SCRIPTS,
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_region_u32,
    pack_script_u32,
    pack_u16_le,
    pack_u32_le,
)
from cldr_compress import CompressedStringPool

_ZH_HANT_KEY24 = pack_lang3_u32("zh") | 0x01
_ZH_HANS_KEY24 = pack_lang3_u32("zh") | 0x01
_ZH_HANT_DISP_KEY24 = pack_lang3_u32("zh") | 0x02
_SR_LATN_KEY24 = pack_lang3_u32("sr") | 0x01
_EN_GB_KEY24 = pack_lang3_u32("en") | 0x01

_DATE_FALLBACK_KIND = {
    0: 0, 1: 1, 2: 0, 3: 1, 4: 4, 5: 5, 6: 4, 7: 5,
    8: 8, 9: 9, 10: 8, 11: 9, 12: 12, 13: 13, 14: 14,
}


def _date_loc_key24(loc: str) -> int:
    return _ZH_HANT_KEY24 if loc == "zh-Hant" else (_EN_GB_KEY24 if loc == "en-GB" else pack_lang3_u32(loc))


def _build_date_group(
    ir_dates: dict[str, dict],
    locs: list[str],
    kind_keys: tuple[tuple[int, str], ...],
    compress: bool = False,
) -> tuple[bytes, bytes, bytes, bytes, bytes, bytes, int, int]:
    """Builds compact 7B-indexed date symbol group, omitting exact fallback-identical rows."""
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
    mw_idx, mw_rec, mw_d1, mw_d2o, mw_d2b, mw_str, mw_n, mw_lc = _build_date_group(ir_dates, base_locs, mw_kinds, compress=True)
    qed_idx, qed_rec, _, _, _, qed_str, qed_n, qed_lc = _build_date_group(ir_dates, base_locs, qe_kinds, compress=False)
    dp_idx, dp_rec, _, _, _, dp_str, dp_n, dp_lc = _build_date_group(ir_dates, dp_locs, dp_kinds, compress=False)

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
        f"priv const CLDR_DP_IDX: [u8; {len(dp_idx)}] = {format_blood_bytes_literal(dp_idx)}",
        f"priv const CLDR_DP_RECS: [u8; {len(dp_rec)}] = {format_blood_bytes_literal(dp_rec)}",
        f"priv const CLDR_DP_STRS: [u8; {len(dp_str)}] = {format_blood_bytes_literal(dp_str)}",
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
        f"    let (off, len) = cldr_date_span_from(CLDR_MW_IDX, {mw_lc}u64, CLDR_MW_RECS, locale, kind, fallback_kind, idx)",
        "    cldr_bpe_str(CLDR_MW_D1, CLDR_MW_D2_OFF, CLDR_MW_D2_BUF, CLDR_MW_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_push_mw_symbol_into(locale: Locale, kind: u8, fallback_kind: u8, idx: u8, mut out: std.bytes.Bytes) {",
        f"    let (off, len) = cldr_date_span_from(CLDR_MW_IDX, {mw_lc}u64, CLDR_MW_RECS, locale, kind, fallback_kind, idx)",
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
        "priv fn cldr_dp_span(locale: Locale, idx: u8) -> (u64, u64) {",
        f"    cldr_date_span_from(CLDR_DP_IDX, {dp_lc}u64, CLDR_DP_RECS, locale, 14u8, 14u8, idx)",
        "}",
        "",
        "priv fn cldr_dp_symbol(locale: Locale, idx: u8) -> str {",
        "    let (off, len) = cldr_dp_span(locale, idx)",
        "    cldr_pool_str(CLDR_DP_STRS, off, len)",
        "}",
        "",
    ]
    return "\n".join(lines)


def render_cldr_display_blood(ir: dict) -> str:
    """Emits `data/cldr_display.blood` with independent tree-shakeable string pools per marker."""
    dn_all: dict[str, dict[str, dict[str, str]]] = ir["display_names"]
    cur_codes = sorted(ir["currencies"].keys())
    cur_to_idx = {c: idx for idx, c in enumerate(cur_codes)}

    core_reg_disp: dict[str, tuple[str, ...]] = {
        "en": CORE_DISPLAY_REGIONS,
        "zh-Hant": ("US", "GB", "DE", "FR", "ES", "JP", "CN", "TW", "HK", "MO", "SG", "BR", "IN", "RU", "SA", "IL", "KR"),
        "de": ("US", "GB", "DE", "AT", "CH", "FR", "ES", "IT", "NL", "PL", "BR", "IN", "RU", "SA", "MX", "CA", "AU", "TR", "KR", "SI", "LT"),
        "fr": ("US", "GB", "DE", "CH", "BE", "ES", "IT", "NL", "PL", "JP", "CN", "BR", "IN", "RU", "SA", "IL", "MX", "KR"),
        "es": ("US", "GB", "DE", "CH", "FR", "ES", "MX", "IT", "NL", "PL", "JP", "BR", "RU", "SA", "KR", "419"),
        "pt": ("US", "GB", "DE", "FR", "ES", "IT", "JP", "BR", "IN", "RU", "SA", "MX"),
        "ja": ("US", "GB", "DE", "FR", "ES", "JP", "CN", "TW", "BR", "IN", "RU", "SA", "IL", "KR"),
        "zh": ("US", "GB", "DE", "FR", "ES", "JP", "CN", "TW", "HK", "SG", "BR", "IN", "RU", "SA", "IL", "KR"),
        "ru": ("US", "GB", "DE", "FR", "ES", "JP", "CN", "BR", "IN", "RU", "SA", "IL"),
        "ar": ("US", "GB", "DE", "FR", "ES", "JP", "CN", "BR", "IN", "RU", "SA", "EG", "AE", "IL", "MA", "TN", "JO", "KW", "IQ"),
        "he": ("IL", "US"), "ko": ("KR", "US"), "hi": ("IN",), "pl": ("PL",),
        "it": ("IT", "CH"), "nl": ("NL", "BE"), "tr": ("TR",), "sv": ("SE",),
        "da": ("DK",), "fi": ("FI",), "nb": ("NO",), "nn": ("NO",),
        "cs": ("CZ",), "ro": ("RO",), "uk": ("UA",), "vi": ("VN",),
        "th": ("TH",), "el": ("GR",), "hu": ("HU",), "sl": ("SI",),
        "lt": ("LT",), "fa": ("IR",), "ur": ("PK",), "cy": ("GB",), "bn": ("BD", "IN"),
    }
    disp_keys: list[tuple[int, str]] = sorted(
        ((_ZH_HANT_KEY24 if dloc == "zh-Hant" else pack_lang3_u32(dloc), dloc) for dloc in core_reg_disp),
        key=lambda x: x[0],
    )
    dloc_to_id = {dloc: i for i, (_, dloc) in enumerate(disp_keys)}
    disp_loc_buf = b"".join(bytes([(k >> 16) & 0xFF, (k >> 8) & 0xFF, k & 0xFF]) for k, _ in disp_keys)

    # 1. Endonyms (6 B/entry: key24(3) + off(2) + len(1))
    endo_overrides = {
        "en": "English", "es": "Espa\u00f1ol", "fr": "Fran\u00e7ais", "de": "Deutsch",
        "pt": "Portugu\u00eas", "nl": "Nederlands", "pl": "Polski", "it": "Italiano",
        "ru": "\u0420\u0443\u0441\u0441\u043a\u0438\u0439", "tr": "T\u00fcrk\u00e7e",
        "id": "Bahasa Indonesia", "vi": "Ti\u1ebfng Vi\u1ec7t", "sv": "Svenska",
        "da": "Dansk", "fi": "Suomi", "uk": "\u0423\u043a\u0440\u0430\u0457\u043d\u0441\u044c\u043a\u0430",
        "cs": "\u010ce\u0161tina", "ro": "Rom\u00e2n\u0103", "nb": "Norsk bokm\u00e5l",
        "no": "Norsk bokm\u00e5l", "nn": "Norsk nynorsk", "cy": "Cymraeg",
        "sl": "Sloven\u0161\u010dina", "lt": "Lietuvi\u0173", "lv": "Latvie\u0161u",
        "et": "Eesti", "el": "\u0395\u03bb\u03bb\u03b7\u03bd\u03b9\u03ba\u03ac",
        "hu": "Magyar", "sk": "Sloven\u010dina", "bg": "\u0411\u044a\u043b\u0433\u0430\u0440\u0441\u043a\u0438",
        "hr": "Hrvatski", "sr": "\u0421\u0440\u043f\u0441\u043a\u0438", "sr-Latn": "Srpski",
        "bs": "Bosanski", "ca": "Catal\u00e0", "ms": "Bahasa Melayu", "az": "Az\u0259rbaycan",
        "uz": "O\u02bbzbek", "zh": "\u7b80\u4f53\u4e2d\u6587", "zh-Hans": "\u7b80\u4f53\u4e2d\u6587",
        "zh-Hant": "\u7e41\u9ad4\u4e2d\u6587", "yue": "\u7cb5\u8a9e",
    }
    def _tgt_key24(tag: str) -> int:
        if tag == "zh-Hans":
            return _ZH_HANS_KEY24
        if tag == "zh-Hant":
            return _ZH_HANT_DISP_KEY24
        if tag == "sr-Latn":
            return _SR_LATN_KEY24
        return pack_lang3_u32(tag)

    endo_pool = StringPool()
    endo_items: list[tuple[int, str]] = []
    for tag in sorted(set(CORE_DISPLAY_LANG_TARGETS) | {"zh-Hans", "zh-Hant", "sr-Latn"}):
        text = endo_overrides.get(tag) or ir["endonyms"].get(tag)
        if text:
            endo_pool.add(text)
            endo_items.append((_tgt_key24(tag), text))
    endo_pool.pack()
    endo_items.sort(key=lambda kv: kv[0])
    endo_buf = b"".join(
        bytes([(k >> 16) & 0xFF, (k >> 8) & 0xFF, k & 0xFF])
        + pack_u16_le(endo_pool.ref(text)[0]) + bytes([endo_pool.ref(text)[1]])
        for k, text in endo_items
    )
    endo_str = endo_pool.raw_bytes()

    # 2. Language names (7 B/entry: disp_id(1) + key24(3) + off(2) + len(1))
    lang_pool = StringPool()
    major_disp = ("en", "de", "fr", "es", "pt", "ja", "zh", "ru", "ar")
    en_targets = sorted(set(CORE_DISPLAY_LANG_TARGETS) | {"zh-Hans", "zh-Hant"})
    maj_targets = (
        "en", "es", "fr", "de", "ja", "pt", "it", "nl", "ko", "pl",
        "ru", "tr", "ar", "he", "hi", "cy", "sl", "lt", "zh", "zh-Hans", "zh-Hant",
    )
    lang_items: list[tuple[tuple[int, int], str]] = []
    for dloc in major_disp:
        did = dloc_to_id[dloc]
        d_map = dn_all.get(dloc, {}).get("l", {})
        for tgt in (en_targets if dloc == "en" else sorted(set(maj_targets))):
            text = d_map.get(tgt)
            if text:
                lang_pool.add(text)
                lang_items.append(((did, _tgt_key24(tgt)), text))
    lang_pool.pack()
    lang_items.sort(key=lambda kv: kv[0])
    lang_buf = b"".join(
        bytes([did, (tk >> 16) & 0xFF, (tk >> 8) & 0xFF, tk & 0xFF])
        + pack_u16_le(lang_pool.ref(text)[0]) + bytes([lang_pool.ref(text)[1]])
        for (did, tk), text in lang_items
    )
    lang_str = lang_pool.raw_bytes()

    # 3. Script names (8 B/entry)
    scr_pool = StringPool()
    scr_items: list[tuple[tuple[int, int], str]] = []
    for dloc in major_disp:
        did = dloc_to_id[dloc]
        s_map = dn_all.get(dloc, {}).get("s", {})
        s_tgts = CORE_DISPLAY_SCRIPTS if dloc == "en" else ("Arab", "Beng", "Cyrl", "Deva", "Grek", "Hans", "Hant", "Hebr", "Jpan", "Kore", "Latn")
        for sc in sorted(set(s_tgts)):
            text = s_map.get(sc)
            if text:
                scr_pool.add(text)
                scr_items.append(((did, pack_script_u32(sc)), text))
    scr_pool.pack()
    scr_items.sort(key=lambda kv: kv[0])
    scr_buf = b"".join(
        bytes([did]) + pack_u32_le(sr) + pack_u16_le(scr_pool.ref(text)[0]) + bytes([scr_pool.ref(text)[1]])
        for (did, sr), text in scr_items
    )
    scr_str = scr_pool.raw_bytes()

    # 4. Region names (7 B/entry: did(1) + reg24(3) + off(2) + len(1)) + BPE pool
    reg_pool = CompressedStringPool(max_phrases=80)
    reg_items: list[tuple[tuple[int, int], str]] = []
    for dloc, regs in sorted(core_reg_disp.items()):
        did = dloc_to_id[dloc]
        t_map = dn_all.get(dloc, {}).get("t", {})
        for rc in sorted(set(regs)):
            text = t_map.get(rc)
            if text:
                reg_pool.add(text)
                rr = pack_region_u32(rc)
                assert (rr & 0xFF) == 0
                reg_items.append(((did, rr >> 8), text))
    reg_d1, reg_d2o, reg_d2b, reg_str = reg_pool.tables()
    reg_items.sort(key=lambda kv: kv[0])
    reg_buf = b"".join(
        bytes([did, (r24 >> 16) & 0xFF, (r24 >> 8) & 0xFF, r24 & 0xFF])
        + pack_u16_le(reg_pool.ref(text)[0]) + bytes([reg_pool.ref(text)[1]])
        for (did, r24), text in reg_items
    )

    # 5. Localized currency names (5 B/entry: disp_id(1) + cur_idx(1) + off(2) + len(1))
    cur_pool = StringPool()
    cur_items: list[tuple[tuple[int, int], str]] = []
    cur_tgts = ("USD", "EUR", "GBP", "JPY", "CNY", "INR", "BRL", "KRW", "CHF", "RUB", "PLN", "TRY", "MXN", "SAR", "ILS")
    for dloc in ("de", "fr", "es", "pt", "ja", "zh", "ru", "ar"):
        did = dloc_to_id[dloc]
        c_map = dn_all.get(dloc, {}).get("c", {})
        for cc in sorted(cur_tgts):
            text = c_map.get(cc)
            if text:
                cur_pool.add(text)
                cur_items.append(((did, cur_to_idx[cc]), text))
    cur_pool.pack()
    cur_items.sort(key=lambda kv: kv[0])
    cur_buf = b"".join(
        bytes([did, cidx]) + pack_u16_le(cur_pool.ref(text)[0]) + bytes([cur_pool.ref(text)[1]])
        for (did, cidx), text in cur_items
    )
    cur_str = cur_pool.raw_bytes()

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Tree-shakeable DisplayNames: {len(endo_items)} endonyms, {len(lang_items)} langs, {len(scr_items)} scripts, {len(reg_items)} regions, {len(cur_items)} currencies.",
        "namespace i18n",
        "",
        f"priv const CLDR_DISP_LOCS: [u8; {len(disp_loc_buf)}] = {format_blood_bytes_literal(disp_loc_buf)}",
        f"priv const CLDR_DISP_ENDONYMS: [u8; {len(endo_buf)}] = {format_blood_bytes_literal(endo_buf)}",
        f"priv const CLDR_DISP_ENDO_STRS: [u8; {len(endo_str)}] = {format_blood_bytes_literal(endo_str)}",
        f"priv const CLDR_DISP_LANGS: [u8; {len(lang_buf)}] = {format_blood_bytes_literal(lang_buf)}",
        f"priv const CLDR_DISP_LANG_STRS: [u8; {len(lang_str)}] = {format_blood_bytes_literal(lang_str)}",
        f"priv const CLDR_DISP_SCRIPTS: [u8; {len(scr_buf)}] = {format_blood_bytes_literal(scr_buf)}",
        f"priv const CLDR_DISP_SCR_STRS: [u8; {len(scr_str)}] = {format_blood_bytes_literal(scr_str)}",
        f"priv const CLDR_DISP_REGIONS: [u8; {len(reg_buf)}] = {format_blood_bytes_literal(reg_buf)}",
        f"priv const CLDR_DISP_REG_D1: [u8; {len(reg_d1)}] = {format_blood_bytes_literal(reg_d1)}",
        f"priv const CLDR_DISP_REG_D2_OFF: [u8; {len(reg_d2o)}] = {format_blood_bytes_literal(reg_d2o)}",
        f"priv const CLDR_DISP_REG_D2_BUF: [u8; {len(reg_d2b)}] = {format_blood_bytes_literal(reg_d2b)}",
        f"priv const CLDR_DISP_REG_STRS: [u8; {len(reg_str)}] = {format_blood_bytes_literal(reg_str)}",
        f"priv const CLDR_DISP_CURS: [u8; {len(cur_buf)}] = {format_blood_bytes_literal(cur_buf)}",
        f"priv const CLDR_DISP_CUR_STRS: [u8; {len(cur_str)}] = {format_blood_bytes_literal(cur_str)}",
        "",
        "priv fn cldr_disp_locale_id(lang: Language, qual_raw: u32) -> Option<u8> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        "    let key: u32 = if qual_raw == 0u32 { k1 }",
        f"        else if k1 == 0x{pack_lang3_u32('zh'):06X}u32 && qual_raw == 0x{pack_script_u32('Hant'):08X}u32 {{ 0x{_ZH_HANT_KEY24:06X}u32 }}",
        "        else { return .None }",
        f"    let lo = 0u64; let hi = {len(disp_keys)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u24_be(CLDR_DISP_LOCS, mid * 3u64)",
        "        if cur == key { return .Some(mid.to_u8()) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_disp_tgt_key24(lang: Language, scr_raw: u32) -> Option<u32> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        "    if scr_raw == 0u32 { return .Some(k1) }",
        f"    if k1 == 0x{pack_lang3_u32('zh'):06X}u32 && scr_raw == 0x{pack_script_u32('Hans'):08X}u32 {{ return .Some(0x{_ZH_HANS_KEY24:06X}u32) }}",
        f"    if k1 == 0x{pack_lang3_u32('zh'):06X}u32 && scr_raw == 0x{pack_script_u32('Hant'):08X}u32 {{ return .Some(0x{_ZH_HANT_DISP_KEY24:06X}u32) }}",
        f"    if k1 == 0x{pack_lang3_u32('sr'):06X}u32 && scr_raw == 0x{pack_script_u32('Latn'):08X}u32 {{ return .Some(0x{_SR_LATN_KEY24:06X}u32) }}",
        "    .None",
        "}",
        "",
        "priv fn cldr_disp_endonym(lang: Language, scr_raw: u32) -> Option<str> {",
        "    let .Some(key) = cldr_disp_tgt_key24(lang, scr_raw) else { return .None }",
        f"    let lo = 0u64; let hi = {len(endo_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 6u64; let cur = read_u24_be(CLDR_DISP_ENDONYMS, off)",
        "        if cur == key { return .Some(cldr_pool_str(CLDR_DISP_ENDO_STRS, read_u16_le(CLDR_DISP_ENDONYMS, off + 3u64).to_u64(), CLDR_DISP_ENDONYMS[off + 5u64].to_u64())) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "priv fn cldr_disp_lang(disp_id: u8, tgt: Language, tgt_scr: u32) -> Option<str> {",
        "    let .Some(tk) = cldr_disp_tgt_key24(tgt, tgt_scr) else { return .None }",
        f"    let lo = 0u64; let hi = {len(lang_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 7u64; let cd = CLDR_DISP_LANGS[off]; let ctk = read_u24_be(CLDR_DISP_LANGS, off + 1u64)",
        "        if cd == disp_id && ctk == tk { return .Some(cldr_pool_str(CLDR_DISP_LANG_STRS, read_u16_le(CLDR_DISP_LANGS, off + 4u64).to_u64(), CLDR_DISP_LANGS[off + 6u64].to_u64())) }",
        "        if cd < disp_id || (cd == disp_id && ctk < tk) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "priv fn cldr_disp_u32_search(tbl: [u8], pool: [u8], count: u64, disp_id: u8, key: u32) -> Option<str> {",
        "    let lo = 0u64; let hi = count",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 8u64; let cd = tbl[off]; let ck = read_u32_le(tbl, off + 1u64)",
        "        if cd == disp_id && ck == key { return .Some(cldr_pool_str(pool, read_u16_le(tbl, off + 5u64).to_u64(), tbl[off + 7u64].to_u64())) }",
        "        if cd < disp_id || (cd == disp_id && ck < key) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        f"priv fn cldr_disp_script(disp_id: u8, scr: Script) -> Option<str> {{ cldr_disp_u32_search(CLDR_DISP_SCRIPTS, CLDR_DISP_SCR_STRS, {len(scr_items)}u64, disp_id, scr.raw) }}",
        "priv fn cldr_disp_region(disp_id: u8, reg: Region) -> Option<str> {",
        f"    let r24 = reg.raw >> 8u32; let lo = 0u64; let hi = {len(reg_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 7u64; let cd = CLDR_DISP_REGIONS[off]; let cr = read_u24_be(CLDR_DISP_REGIONS, off + 1u64)",
        "        if cd == disp_id && cr == r24 { return .Some(cldr_bpe_str(CLDR_DISP_REG_D1, CLDR_DISP_REG_D2_OFF, CLDR_DISP_REG_D2_BUF, CLDR_DISP_REG_STRS, read_u16_le(CLDR_DISP_REGIONS, off + 4u64).to_u64(), CLDR_DISP_REGIONS[off + 6u64].to_u64())) }",
        "        if cd < disp_id || (cd == disp_id && cr < r24) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "priv fn cldr_disp_currency(disp_id: u8, code: CurrencyCode) -> Option<str> {",
        f"    let cidx = currency_code_to_index(code); let lo = 0u64; let hi = {len(cur_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 5u64; let cd = CLDR_DISP_CURS[off]; let ci = CLDR_DISP_CURS[off + 1u64]",
        "        if cd == disp_id && ci == cidx { return .Some(cldr_pool_str(CLDR_DISP_CUR_STRS, read_u16_le(CLDR_DISP_CURS, off + 2u64).to_u64(), CLDR_DISP_CURS[off + 4u64].to_u64())) }",
        "        if cd < disp_id || (cd == disp_id && ci < cidx) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
    ]
    return "\n".join(lines)
