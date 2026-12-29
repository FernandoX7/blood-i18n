"""Compact Blood table emitters for CLDR v48 locales, currencies, and numbers (--profile core)."""

from __future__ import annotations

import struct
import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_BASE_LOCALES,
    CORE_DISPLAY_LANG_TARGETS,
    escape_blood_str,
    format_blood_bytes_literal,
    pack_qual_u32,
    pack_region_u32,
    pack_script_u32,
)

EXTRA_LIKELY_LANGS = (
    "af", "am", "as", "be", "bo", "br", "ceb", "ckb", "dv", "eu",
    "ff", "fo", "fy", "ga", "gd", "gl", "gu", "gv", "ha", "hy",
    "ig", "is", "jv", "ka", "kk", "km", "kn", "kok", "ks", "ku",
    "kw", "ky", "lb", "lo", "mg", "mi", "mk", "ml", "mn", "mt",
    "my", "ne", "nqo", "or", "ps", "qu", "rm", "rw", "sa", "sd",
    "se", "si", "sn", "so", "sq", "su", "sw", "syr", "te", "tg",
    "ti", "tk", "tt", "ug", "wo", "xh", "yi", "yo", "zu",
)


class StringPool:
    """Deterministic deduplicated UTF-8 string pool for compact static Blood tables."""

    def __init__(self) -> None:
        self._buf = bytearray()
        self._index: dict[str, tuple[int, int]] = {}

    def intern(self, text: str) -> tuple[int, int]:
        if text in self._index:
            return self._index[text]
        raw = text.encode("utf-8")
        off = len(self._buf)
        self._buf.extend(raw)
        ref = (off, len(raw))
        self._index[text] = ref
        return ref

    def raw_bytes(self) -> bytes:
        return bytes(self._buf)


def pack_u16_le(v: int) -> bytes:
    if not (0 <= v <= 0xFFFF):
        raise ValueError(f"u16 overflow: {v}")
    return struct.pack("<H", v)


def pack_u32_le(v: int) -> bytes:
    return struct.pack("<I", v)


def pack_lang3_bytes(code: str) -> bytes:
    """Packs 2..3 lowercase ASCII language bytes (big-endian order, right-padded with 0)."""
    raw = code.lower().encode("ascii")
    if not (2 <= len(raw) <= 3):
        raise ValueError(f"expected 2..3 char language code, got {code!r}")
    return bytes([raw[0], raw[1], raw[2] if len(raw) == 3 else 0])


def pack_lang3_u32(code: str) -> int:
    b = pack_lang3_bytes(code)
    return (b[0] << 16) | (b[1] << 8) | b[2]


def render_cldr_locale_blood(ir: dict) -> str:
    """Emits `data/cldr_locale.blood`: RTL scripts/langs, aliases, and core likely subtags."""
    rtl_scripts = sorted(pack_script_u32(s) for s in ir["rtl_scripts"])
    rtl_scr_buf = b"".join(pack_u32_le(v) for v in rtl_scripts)

    rtl_langs = sorted(pack_lang3_u32(l) for l in ir["rtl_languages"])
    rtl_lang_buf = b"".join(bytes([(v >> 16) & 0xFF, (v >> 8) & 0xFF, v & 0xFF]) for v in rtl_langs)

    terr_rows: list[tuple[int, int]] = []
    for old_r, info in sorted(ir["aliases"]["territory"].items()):
        if len(old_r) != 2 or not old_r.isalpha() or info["w"] != "deprecated":
            continue
        rep = info["r"].split()[0]
        if len(rep) == 2 and rep.isalpha():
            terr_rows.append((pack_region_u32(old_r), pack_region_u32(rep)))
    terr_rows.sort()
    terr_buf = b"".join(pack_u32_le(a) + pack_u32_le(b) for a, b in terr_rows)

    # 10 bytes/entry: old_lang3 (3B), new_lang3 (3B), qual_u32 (4B).
    # 2-letter aliases are dispatched by the O(1) match fast path, so only 3-letter aliases need the binary-search table.
    lang_alias_rows: list[tuple[int, bytes, int]] = []
    for old_l, info in sorted(ir["aliases"]["language"].items()):
        if "-" in old_l or "_" in old_l or not (2 <= len(old_l) <= 3) or not old_l.isalpha():
            continue
        rep_parts = info["r"].replace("_", "-").split("-")
        new_l = rep_parts[0]
        if not (2 <= len(new_l) <= 3) or not new_l.isalpha():
            continue
        qual = pack_qual_u32(rep_parts[1]) if len(rep_parts) >= 2 and len(rep_parts[1]) in (2, 3, 4) else 0
        lang_alias_rows.append((pack_lang3_u32(old_l), pack_lang3_bytes(new_l), qual))
    lang_alias_rows.sort(key=lambda x: x[0])
    lang2_alias_rows = [(o, nb, q) for o, nb, q in lang_alias_rows if (o & 0xFF) == 0]
    lang3_alias_rows = [(o, nb, q) for o, nb, q in lang_alias_rows if (o & 0xFF) != 0]
    lang_alias_buf = b"".join(
        bytes([(o >> 16) & 0xFF, (o >> 8) & 0xFF, o & 0xFF]) + nb + pack_u32_le(q)
        for o, nb, q in lang3_alias_rows
    )

    gf_rows = [
        (old_t.lower(), info["r"].replace("_", "-"))
        for old_t, info in sorted(ir["aliases"]["language"].items())
        if "-" in old_t and len(old_t) <= 16
    ]

    core_likely_set = set(CORE_BASE_LOCALES) | set(EXTRA_LIKELY_LANGS) | set(CORE_DISPLAY_LANG_TARGETS)
    likely_ls: list[tuple[int, int, int]] = []
    likely_lr: list[tuple[int, int, int]] = []
    likely_l: list[tuple[int, int, int]] = []
    for k, v in sorted(ir["likely_subtags"].items()):
        vparts = v.split("-")
        kparts = k.split("-")
        if len(vparts) < 3 or kparts[0] == "und" or not (2 <= len(kparts[0]) <= 3) or not kparts[0].isalpha():
            continue
        kl = pack_lang3_u32(kparts[0])
        vs = pack_script_u32(vparts[1])
        vr = pack_region_u32(vparts[2])
        if len(kparts) == 1 and kparts[0] in core_likely_set:
            likely_l.append((kl, vs, vr))
        elif len(kparts) == 2:
            tail = kparts[1]
            if len(tail) == 4 and tail.isalpha():
                likely_ls.append((kl, pack_script_u32(tail), vr))
            elif (len(tail) == 2 and tail.isalpha()) or (len(tail) == 3 and tail.isdigit()):
                likely_lr.append((kl, pack_region_u32(tail), vs))

    likely_ls.sort()
    likely_lr.sort()
    likely_l.sort()
    def _pack11(rows: list[tuple[int, int, int]]) -> bytes:
        return b"".join(
            bytes([(a >> 16) & 0xFF, (a >> 8) & 0xFF, a & 0xFF]) + pack_u32_le(b) + pack_u32_le(c)
            for a, b, c in rows
        )
    ls_buf, lr_buf, l_buf = _pack11(likely_ls), _pack11(likely_lr), _pack11(likely_l)

    rtl_lang2_keys = [k for k in rtl_langs if (k & 0xFF) == 0]
    likely_lr_langs = sorted({a for a, _, _ in likely_lr})

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// CLDR v48 RTL ({len(rtl_scripts)} scripts, {len(rtl_langs)} langs), aliases ({len(lang_alias_rows)} lang, {len(terr_rows)} terr), core likely subtags.",
        "namespace i18n",
        "",
        f"priv const CLDR_RTL_SCRIPTS: [u8; {len(rtl_scr_buf)}] = {format_blood_bytes_literal(rtl_scr_buf)}",
        f"priv const CLDR_RTL_LANGS: [u8; {len(rtl_lang_buf)}] = {format_blood_bytes_literal(rtl_lang_buf)}",
        f"priv const CLDR_LANG_ALIASES: [u8; {len(lang_alias_buf)}] = {format_blood_bytes_literal(lang_alias_buf)}",
        f"priv const CLDR_LIKELY_LS: [u8; {len(ls_buf)}] = {format_blood_bytes_literal(ls_buf)}",
        f"priv const CLDR_LIKELY_LR: [u8; {len(lr_buf)}] = {format_blood_bytes_literal(lr_buf)}",
        f"priv const CLDR_LIKELY_L: [u8; {len(l_buf)}] = {format_blood_bytes_literal(l_buf)}",
        "",
        "priv fn read_u16_le(buf: [u8], off: u64) -> u16 {",
        "    buf[off].to_u16() | (buf[off + 1u64].to_u16() << 8u16)",
        "}",
        "",
        "priv fn read_u24_be(buf: [u8], off: u64) -> u32 {",
        "    (buf[off].to_u32() << 16u32) | (buf[off + 1u64].to_u32() << 8u32) | buf[off + 2u64].to_u32()",
        "}",
        "",
        "priv fn read_u32_le(buf: [u8], off: u64) -> u32 {",
        "    buf[off].to_u32() | (buf[off + 1u64].to_u32() << 8u32)",
        "        | (buf[off + 2u64].to_u32() << 16u32) | (buf[off + 3u64].to_u32() << 24u32)",
        "}",
        "",
        "priv fn read_u64_le(buf: [u8], off: u64) -> u64 {",
        "    read_u32_le(buf, off).to_u64() | (read_u32_le(buf, off + 4u64).to_u64() << 32u64)",
        "}",
        "",
        "priv fn lang_to_key24(lang: Language) -> Option<u32> {",
        "    if (lang.raw & 0xFFFFFFFFFFu64) != 0u64 { .None } else { .Some(((lang.raw >> 40u64) & 0xFFFFFFu64).to_u32()) }",
        "}",
        "",
        "priv fn key24_to_lang(k: u32) -> Language { Language { raw: k.to_u64() << 40u64 } }",
        "",
        "priv fn cldr_is_rtl_script(script: Script) -> bool {",
        "    let key = script.raw",
        f"    if key == 0x{pack_script_u32('Latn'):08X}u32 || key == 0x{pack_script_u32('Hans'):08X}u32 || key == 0x{pack_script_u32('Hant'):08X}u32 || key == 0x{pack_script_u32('Cyrl'):08X}u32 {{ return false }}",
        f"    if key == 0x{pack_script_u32('Arab'):08X}u32 || key == 0x{pack_script_u32('Hebr'):08X}u32 {{ return true }}",
        f"    let lo = 0u64; let hi = {len(rtl_scripts)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u32_le(CLDR_RTL_SCRIPTS, mid * 4u64)",
        "        if cur == key { return true }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    false",
        "}",
        "",
        "priv fn cldr_is_rtl_language(lang: Language) -> bool {",
        "    let .Some(key) = lang_to_key24(lang) else { return false }",
        "    if (key & 0xFFu32) == 0u32 {",
        "        return match key {",
        "            " + " | ".join(f"0x{k:06X}u32" for k in rtl_lang2_keys) + " => true",
        "            _ => false",
        "        }",
        "    }",
        f"    let lo = 0u64; let hi = {len(rtl_langs)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u24_be(CLDR_RTL_LANGS, mid * 3u64)",
        "        if cur == key { return true }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    false",
        "}",
        "",
        "priv fn cldr_region_alias(reg: Region) -> Region {",
        "    match reg.raw {",
        *[
            "        "
            + ", ".join(f"0x{a:08X}u32 => Region {{ raw: 0x{b:08X}u32 }}" for a, b in terr_rows[i : i + 4])
            for i in range(0, len(terr_rows), 4)
        ],
        "        _ => reg",
        "    }",
        "}",
        "",
        "priv fn cldr_script_alias(scr: Script) -> Script {",
        "    if scr.raw == 0x51616169u32 { Script { raw: 0x5A696E68u32 } } else { scr }",
        "}",
        "",
        "priv fn cldr_language_alias(lang: Language) -> (Language, Option<Script>, Option<Region>) {",
        "    let .Some(key) = lang_to_key24(lang) else { return (lang, .None, .None) }",
        "    if (key & 0xFFu32) == 0u32 {",
        "        return match key {",
        *[
            (
                f"            0x{o:06X}u32 => (key24_to_lang(0x{(nb[0] << 16) | (nb[1] << 8) | nb[2]:06X}u32), .None, .None)"
                if q == 0 else (
                    f"            0x{o:06X}u32 => (key24_to_lang(0x{(nb[0] << 16) | (nb[1] << 8) | nb[2]:06X}u32), .Some(Script {{ raw: 0x{q:08X}u32 }}), .None)"
                    if (q & 0xFF) != 0 else
                    f"            0x{o:06X}u32 => (key24_to_lang(0x{(nb[0] << 16) | (nb[1] << 8) | nb[2]:06X}u32), .None, .Some(Region {{ raw: 0x{q:08X}u32 }}))"
                )
            )
            for o, nb, q in lang2_alias_rows
        ],
        "            _ => (lang, .None, .None)",
        "        }",
        "    }",
        f"    let lo = 0u64; let hi = {len(lang3_alias_rows)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 10u64",
        "        let cur = read_u24_be(CLDR_LANG_ALIASES, off)",
        "        if cur == key {",
        "            let nl = key24_to_lang(read_u24_be(CLDR_LANG_ALIASES, off + 3u64))",
        "            let q = read_u32_le(CLDR_LANG_ALIASES, off + 6u64)",
        "            if q == 0u32 { return (nl, .None, .None) }",
        "            if (q & 0xFFu32) != 0u32 { return (nl, .Some(Script { raw: q }), .None) }",
        "            return (nl, .None, .Some(Region { raw: q }))",
        "        }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (lang, .None, .None)",
        "}",
        "",
        "priv fn cldr_likely_pair_search(tbl: [u8], count: u64, lang: Language, k2: u32) -> Option<u32> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        "    let lo = 0u64; let hi = count",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 11u64",
        "        let c1 = read_u24_be(tbl, off)",
        "        let c2 = read_u32_le(tbl, off + 3u64)",
        "        if c1 == k1 && c2 == k2 { return .Some(read_u32_le(tbl, off + 7u64)) }",
        "        if c1 < k1 || (c1 == k1 && c2 < k2) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_likely_ls(lang: Language, scr: Script) -> Option<Region> {",
        f"    match cldr_likely_pair_search(CLDR_LIKELY_LS, {len(likely_ls)}u64, lang, scr.raw) {{",
        "        .Some(v) => .Some(Region { raw: v }), .None => .None",
        "    }",
        "}",
        "",
        "priv fn cldr_likely_lr(lang: Language, reg: Region) -> Option<Script> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        "    match k1 {",
        "        " + " | ".join(f"0x{k:06X}u32" for k in likely_lr_langs) + " => ()",
        "        _ => return .None",
        "    }",
        f"    match cldr_likely_pair_search(CLDR_LIKELY_LR, {len(likely_lr)}u64, lang, reg.raw) {{",
        "        .Some(v) => .Some(Script { raw: v }), .None => .None",
        "    }",
        "}",
        "",
        "priv fn cldr_likely_l(lang: Language) -> (Option<Script>, Option<Region>) {",
        "    let .Some(key) = lang_to_key24(lang) else { return (.None, .None) }",
        f"    let lo = 0u64; let hi = {len(likely_l)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 11u64",
        "        let cur = read_u24_be(CLDR_LIKELY_L, off)",
        "        if cur == key {",
        "            return (.Some(Script { raw: read_u32_le(CLDR_LIKELY_L, off + 3u64) }), .Some(Region { raw: read_u32_le(CLDR_LIKELY_L, off + 7u64) }))",
        "        }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (.None, .None)",
        "}",
        "",
        "priv fn cldr_grandfathered_alias(lower_hyphen: str) -> Option<str> {",
        "    match lower_hyphen {",
    ]
    for old_t, rep in gf_rows:
        lines.append(f"        {escape_blood_str(old_t)} => .Some({escape_blood_str(rep)})")
    lines.extend(["        _ => .None", "    }", "}", ""])
    return "\n".join(lines)


def render_cldr_currencies_blood(ir: dict) -> str:
    """Emits `data/cldr_currencies.blood`: all 166 active ISO 4217 currencies + 255 region mappings."""
    curs: dict[str, dict] = ir["currencies"]
    codes = sorted(curs.keys())
    code_to_idx = {c: idx for idx, c in enumerate(codes)}

    pool = StringPool()
    name_pool = StringPool()
    codes_buf = bytearray()
    minors_buf = bytearray()
    refs_buf = bytearray()
    name_refs_buf = bytearray()

    for c in codes:
        info = curs[c]
        codes_buf.extend(c.encode("ascii"))
        minors_buf.append(int(info["d"]))
        s_off, s_len = pool.intern(info["s"])
        n_off, n_len = pool.intern(info["n"])
        nm_off, nm_len = name_pool.intern(info["name"])
        refs_buf.extend(
            pack_u16_le(s_off) + bytes([s_len])
            + pack_u16_le(n_off) + bytes([n_len])
        )
        name_refs_buf.extend(pack_u16_le(nm_off) + bytes([nm_len]))

    reg_rows = sorted(
        (pack_region_u32(reg) >> 16, code_to_idx[cur])
        for reg, cur in ir["region_currencies"].items()
        if len(reg) == 2 and reg.isalpha() and cur in code_to_idx
    )
    reg_buf = b"".join(pack_u16_le(r) + bytes([idx]) for r, idx in reg_rows)
    pool_bytes = pool.raw_bytes()
    name_pool_bytes = name_pool.raw_bytes()
    usd_idx = code_to_idx["USD"]

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// All {len(codes)} active ISO 4217 currencies and {len(reg_rows)} territory-to-currency mappings.",
        "namespace i18n",
        "",
        f"/// Number of active ISO 4217 currencies supported by `CurrencyCode` ({len(codes)}).",
        f"pub const CLDR_CURRENCY_COUNT: u64 = {len(codes)}u64",
        f"priv const CLDR_CURRENCY_CODES: [u8; {len(codes_buf)}] = {format_blood_bytes_literal(bytes(codes_buf))}",
        f"priv const CLDR_CURRENCY_MINORS: [u8; {len(minors_buf)}] = {format_blood_bytes_literal(bytes(minors_buf))}",
        f"priv const CLDR_CURRENCY_REFS: [u8; {len(refs_buf)}] = {format_blood_bytes_literal(bytes(refs_buf))}",
        f"priv const CLDR_CURRENCY_STRS: [u8; {len(pool_bytes)}] = {format_blood_bytes_literal(pool_bytes)}",
        f"priv const CLDR_CURRENCY_NAME_REFS: [u8; {len(name_refs_buf)}] = {format_blood_bytes_literal(bytes(name_refs_buf))}",
        f"priv const CLDR_CURRENCY_NAME_STRS: [u8; {len(name_pool_bytes)}] = {format_blood_bytes_literal(name_pool_bytes)}",
        f"priv const CLDR_REGION_CURRENCIES: [u8; {len(reg_buf)}] = {format_blood_bytes_literal(reg_buf)}",
        f"priv const CLDR_USD_INDEX: u8 = {usd_idx}u8",
        "",
        "priv fn cldr_pool_str(pool: [u8], off: u64, len: u64) -> str {",
        "    if off > pool.len() || len > pool.len() - off { return \"\" }",
        "    (try std.bytes.to_str(pool[off..(off + len)])).ok() ?? \"\"",
        "}",
        "",
        "priv fn cldr_currency_find_index(b0: u8, b1: u8, b2: u8) -> Option<u8> {",
        "    let key: u32 = (b0.to_u32() << 16u32) | (b1.to_u32() << 8u32) | b2.to_u32()",
        "    let lo = 0u64; let hi = CLDR_CURRENCY_COUNT",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u24_be(CLDR_CURRENCY_CODES, mid * 3u64)",
        "        if cur == key { return .Some(mid.to_u8()) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_currency_iso_by_index(idx: u8) -> str {",
        "    let i = idx.to_u64()",
        "    if i >= CLDR_CURRENCY_COUNT { \"USD\" } else { cldr_pool_str(CLDR_CURRENCY_CODES, i * 3u64, 3u64) }",
        "}",
        "",
        "priv fn cldr_currency_minor_by_index(idx: u8) -> u8 {",
        "    let i = idx.to_u64()",
        "    if i >= CLDR_CURRENCY_COUNT { 2u8 } else { CLDR_CURRENCY_MINORS[i] }",
        "}",
        "",
        "priv fn cldr_currency_str_field(idx: u8, field: u64) -> str {",
        "    let i = idx.to_u64()",
        "    if i >= CLDR_CURRENCY_COUNT { return \"\" }",
        "    let roff = i * 6u64 + field * 3u64",
        "    let off = read_u16_le(CLDR_CURRENCY_REFS, roff).to_u64()",
        "    let len = CLDR_CURRENCY_REFS[roff + 2u64].to_u64()",
        "    cldr_pool_str(CLDR_CURRENCY_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_currency_en_name(idx: u8) -> str {",
        "    let i = idx.to_u64()",
        "    if i >= CLDR_CURRENCY_COUNT { return \"\" }",
        "    let roff = i * 3u64",
        "    let off = read_u16_le(CLDR_CURRENCY_NAME_REFS, roff).to_u64()",
        "    let len = CLDR_CURRENCY_NAME_REFS[roff + 2u64].to_u64()",
        "    cldr_pool_str(CLDR_CURRENCY_NAME_STRS, off, len)",
        "}",
        "",
        "priv fn cldr_fast_currency_meta(code: CurrencyCode) -> Option<CurrencyMeta> {",
        "    match code {",
        *[
            f"        .{c} => .Some(CurrencyMeta {{ code: .{c}, iso: {escape_blood_str(c)}, minor_units: {int(curs[c]['d'])}u8, symbol: {escape_blood_str(curs[c]['s'])}, narrow_symbol: {escape_blood_str(curs[c]['n'])} }})"
            for c in ("USD", "EUR", "GBP", "JPY", "CNY", "CHF", "CAD", "AUD", "INR", "BRL")
            if c in curs
        ],
        "        _ => .None",
        "    }",
        "}",
        "",
        "priv fn cldr_default_currency_index(reg: Region) -> u8 {",
        "    let key = reg.raw",
        "    match key {",
        *[
            "        "
            + " | ".join(f"0x{pack_region_u32(r):08X}u32" for r in sorted(regs))
            + f" => return {cidx}u8"
            for cidx, regs in sorted(
                {
                    code_to_idx[ir["region_currencies"][r]]: [
                        rr for rr in (
                            "US", "DE", "FR", "GB", "JP", "CN", "IN", "BR", "ES", "IT", "NL", "PL", "RU", "SA", "MX",
                        )
                        if rr in ir["region_currencies"] and ir["region_currencies"][rr] == ir["region_currencies"][r]
                    ]
                    for r in (
                        "US", "DE", "FR", "GB", "JP", "CN", "IN", "BR", "ES", "IT", "NL", "PL", "RU", "SA", "MX",
                    )
                    if r in ir["region_currencies"] and ir["region_currencies"][r] in code_to_idx
                }.items()
            )
        ],
        "        _ => ()",
        "    }",
        "    if (key & 0xFFFFu32) != 0u32 { return CLDR_USD_INDEX }",
        "    let key16: u16 = (key >> 16u32).to_u16()",
        f"    let lo = 0u64; let hi = {len(reg_rows)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 3u64",
        "        let cur = read_u16_le(CLDR_REGION_CURRENCIES, off)",
        "        if cur == key16 { return CLDR_REGION_CURRENCIES[off + 2u64] }",
        "        if cur < key16 { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    CLDR_USD_INDEX",
        "}",
        "",
        "/// Supported active ISO 4217 currency codes generated from Unicode CLDR 48.2.3.",
        "@derive(Copy, Eq, Ord, Hash)",
        "pub enum CurrencyCode {",
    ]
    for c in codes:
        lines.append(f"    /// {c}: {curs[c]['name']}.")
        lines.append(f"    {c}")
    lines.extend(["}", "", "priv fn currency_code_to_index(c: CurrencyCode) -> u8 {", "    match c {"])
    for i in range(0, len(codes), 12):
        lines.append("        " + ", ".join(f".{c} => {i + j}u8" for j, c in enumerate(codes[i : i + 12])))
    lines.extend(["    }", "}", "", "priv fn currency_code_from_index(idx: u8) -> CurrencyCode {", "    match idx {"])
    for i in range(0, len(codes), 12):
        lines.append("        " + ", ".join(f"{i + j}u8 => .{c}" for j, c in enumerate(codes[i : i + 12])))
    lines.extend(["        _ => .USD", "    }", "}", ""])
    return "\n".join(lines)
