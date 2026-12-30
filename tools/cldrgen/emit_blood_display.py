"""Compact, tree-shakeable Blood table emitter for CLDR v48 DisplayNames (`data/cldr_display.blood`)."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_DISPLAY_LANG_TARGETS,
    CORE_DISPLAY_REGIONS,
    CORE_DISPLAY_SCRIPTS,
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_script_u32,
    pack_u16_le,
    pack_u32_le,
)
from cldr_compress import CompressedStringPool

_ZH_HANT_KEY24 = pack_lang3_u32("zh") | 0x01
_ZH_HANS_KEY24 = pack_lang3_u32("zh") | 0x01
_ZH_HANT_DISP_KEY24 = pack_lang3_u32("zh") | 0x02
_SR_LATN_KEY24 = pack_lang3_u32("sr") | 0x01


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

    # 4. Region names (4 B/entry: did(6) | r10(10) | so(11) | sl(5)) + BPE pool
    def _pack_reg10(rc: str) -> int:
        if rc == "001":
            return 676
        if rc == "150":
            return 677
        if rc == "419":
            return 678
        assert len(rc) == 2 and "A" <= rc[0] <= "Z" and "A" <= rc[1] <= "Z", f"unsupported core region {rc!r}"
        return (ord(rc[0]) - 65) * 26 + (ord(rc[1]) - 65)

    reg_pool = CompressedStringPool(max_phrases=80)
    reg_items: list[tuple[int, str]] = []
    for dloc, regs in sorted(core_reg_disp.items()):
        did = dloc_to_id[dloc]
        assert did < 64
        t_map = dn_all.get(dloc, {}).get("t", {})
        for rc in sorted(set(regs)):
            text = t_map.get(rc)
            if text:
                reg_pool.add(text)
                key16 = (did << 10) | _pack_reg10(rc)
                reg_items.append((key16, text))
    reg_d1, reg_d2o, reg_d2b, reg_str = reg_pool.tables()
    reg_items.sort(key=lambda kv: kv[0])
    reg_buf = bytearray()
    for key16, text in reg_items:
        so, sl = reg_pool.ref(text)
        assert so < 2048 and sl < 32, f"region 4B overflow: so={so} sl={sl}"
        reg_buf.extend(pack_u16_le(key16) + pack_u16_le(so | (sl << 11)))
    reg_buf = bytes(reg_buf)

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
        "    let r10: u32 = if reg.raw == 0x30303100u32 { 676u32 } else if reg.raw == 0x31353000u32 { 677u32 } else if reg.raw == 0x34313900u32 { 678u32 } else {",
        "        let c0 = (reg.raw >> 24u32) & 0xFFu32; let c1 = (reg.raw >> 16u32) & 0xFFu32",
        "        if (reg.raw & 0xFFFFu32) != 0u32 || c0 < 65u32 || c0 > 90u32 || c1 < 65u32 || c1 > 90u32 { return .None }",
        "        (c0 - 65u32) * 26u32 + (c1 - 65u32)",
        "    }",
        f"    let want = ((disp_id.to_u32() << 10u32) | r10).to_u16(); let lo = 0u64; let hi = {len(reg_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 4u64; let cur = read_u16_le(CLDR_DISP_REGIONS, off)",
        "        if cur == want {",
        "            let sl_so = read_u16_le(CLDR_DISP_REGIONS, off + 2u64).to_u64()",
        "            return .Some(cldr_bpe_str(CLDR_DISP_REG_D1, CLDR_DISP_REG_D2_OFF, CLDR_DISP_REG_D2_BUF, CLDR_DISP_REG_STRS, sl_so & 0x7FFu64, sl_so >> 11u64))",
        "        }",
        "        if cur < want { lo = mid + 1u64 } else { hi = mid }",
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
