"""Compact Blood table emitters for CLDR v48 locales, currencies, and numbers (--profile core)."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    CORE_BASE_LOCALES,
    CORE_DISPLAY_LANG_TARGETS,
    StringPool,
    format_blood_bytes_literal,
    pack_lang3_bytes,
    pack_lang3_u32,
    pack_qual_u32,
    pack_region_u32,
    pack_script_u32,
    pack_u16_le,
    pack_u32_le,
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


def _pack_lang15_u32(k24: int) -> int:
    b0 = (k24 >> 16) & 0xFF
    b1 = (k24 >> 8) & 0xFF
    b2 = k24 & 0xFF
    c0 = b0 - 96
    c1 = b1 - 96
    c2 = (b2 - 96) if b2 != 0 else 0
    assert 1 <= c0 <= 26 and 1 <= c1 <= 26 and 0 <= c2 <= 26
    return (c0 << 10) | (c1 << 5) | c2


def render_cldr_locale_blood(ir: dict) -> str:
    """Emits `data/cldr_locale.blood`: RTL scripts/langs, aliases, and core likely subtags."""
    rtl_scripts = sorted(pack_script_u32(s) for s in ir["rtl_scripts"])
    rtl_scr_buf = b"".join(pack_u32_le(v) for v in rtl_scripts)

    rtl_langs_24 = sorted(pack_lang3_u32(l) for l in ir["rtl_languages"])
    rtl_langs = sorted(_pack_lang15_u32(v) for v in rtl_langs_24)
    rtl_lang_buf = b"".join(pack_u16_le(v) for v in rtl_langs)

    terr_rows: list[tuple[int, int]] = []
    for old_r, info in sorted(ir["aliases"]["territory"].items()):
        if len(old_r) != 2 or not old_r.isalpha() or info["w"] != "deprecated":
            continue
        rep = info["r"].split()[0]
        if len(rep) == 2 and rep.isalpha():
            terr_rows.append((pack_region_u32(old_r), pack_region_u32(rep)))
    terr_rows.sort()

    # 4 bytes/entry for plain 3-letter aliases (15-bit old | 15-bit new), plus O(1) match for
    # 2-letter aliases and the ~6 qualified 3-letter aliases.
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
    lang_fast_alias_rows = [(o, nb, q) for o, nb, q in lang_alias_rows if (o & 0xFF) == 0 or q != 0]
    lang3_plain_rows = sorted(
        (
            _pack_lang15_u32(o),
            _pack_lang15_u32((nb[0] << 16) | (nb[1] << 8) | nb[2]),
        )
        for o, nb, q in lang_alias_rows
        if (o & 0xFF) != 0 and q == 0
    )
    lang_alias_buf = b"".join(pack_u32_le(o15 | (n15 << 15)) for o15, n15 in lang3_plain_rows)

    gf_rows = sorted(
        (
            (old_t.lower(), info["r"].replace("_", "-"))
            for old_t, info in ir["aliases"]["language"].items()
            if "-" in old_t and len(old_t) <= 16
        ),
        key=lambda kv: kv[0].encode("utf-8"),
    )
    gf_pool = StringPool()
    for old_t, rep in gf_rows:
        gf_pool.add(old_t)
        gf_pool.add(rep)
    gf_pool.pack()
    gf_recs = bytearray()
    for old_t, rep in gf_rows:
        ko, kl = gf_pool.ref(old_t)
        vo, vl = gf_pool.ref(rep)
        assert ko < 1024 and kl < 32 and vo < 1024 and vl < 32
        gf_recs.extend(pack_u16_le(ko | (kl << 10)) + pack_u16_le(vo | (vl << 10)))
    gf_strs = gf_pool.raw_bytes()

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
            assert (vr & 0xFFFF) == 0, f"expected 2-letter region in likely_l: {k} -> {v}"
            likely_l.append((kl, vs, vr >> 16))
        elif len(kparts) == 2:
            tail = kparts[1]
            if len(tail) == 4 and tail.isalpha():
                assert (vr & 0xFFFF) == 0, f"expected 2-letter region in likely_ls: {k} -> {v}"
                likely_ls.append((kl, pack_script_u32(tail), vr >> 16))
            elif (len(tail) == 2 and tail.isalpha()) or (len(tail) == 3 and tail.isdigit()):
                kr = pack_region_u32(tail)
                assert (kr & 0xFFFF) == 0, f"expected 2-letter region in likely_lr: {k} -> {v}"
                likely_lr.append((kl, kr >> 16, vs))

    likely_scripts_sorted = sorted(
        {b for _, b, _ in likely_ls}
        | {c for _, _, c in likely_lr}
        | {b for _, b, _ in likely_l}
    )
    assert len(likely_scripts_sorted) <= 255
    scr_to_id = {s: idx for idx, s in enumerate(likely_scripts_sorted)}
    likely_scr_buf = b"".join(pack_u32_le(s) for s in likely_scripts_sorted)

    likely_ls_p = sorted((_pack_lang15_u32(a), scr_to_id[b], c) for a, b, c in likely_ls)
    likely_lr_p = sorted((_pack_lang15_u32(a), b, scr_to_id[c]) for a, b, c in likely_lr)
    likely_l_p = sorted((_pack_lang15_u32(a), scr_to_id[b], c) for a, b, c in likely_l)
    ls_buf = b"".join(pack_u16_le(a) + bytes([b]) + pack_u16_le(c) for a, b, c in likely_ls_p)
    lr_buf = b"".join(pack_u16_le(a) + pack_u16_le(b) + bytes([c]) for a, b, c in likely_lr_p)
    l_buf = b"".join(pack_u16_le(a) + bytes([b]) + pack_u16_le(c) for a, b, c in likely_l_p)

    rtl_lang2_keys = [k for k in rtl_langs_24 if (k & 0xFF) == 0]
    likely_lr_langs = sorted({_pack_lang15_u32(a) for a, _, _ in likely_lr})

    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// CLDR v48 RTL ({len(rtl_scripts)} scripts, {len(rtl_langs)} langs), aliases ({len(lang_alias_rows)} lang, {len(terr_rows)} terr), core likely subtags.",
        "namespace i18n",
        "",
        f"priv const CLDR_RTL_SCRIPTS: [u8; {len(rtl_scr_buf)}] = {format_blood_bytes_literal(rtl_scr_buf)}",
        f"priv const CLDR_RTL_LANGS: [u8; {len(rtl_lang_buf)}] = {format_blood_bytes_literal(rtl_lang_buf)}",
        f"priv const CLDR_LANG_ALIASES: [u8; {len(lang_alias_buf)}] = {format_blood_bytes_literal(lang_alias_buf)}",
        f"priv const CLDR_LIKELY_SCRIPTS: [u8; {len(likely_scr_buf)}] = {format_blood_bytes_literal(likely_scr_buf)}",
        f"priv const CLDR_LIKELY_LS: [u8; {len(ls_buf)}] = {format_blood_bytes_literal(ls_buf)}",
        f"priv const CLDR_LIKELY_LR: [u8; {len(lr_buf)}] = {format_blood_bytes_literal(lr_buf)}",
        f"priv const CLDR_LIKELY_L: [u8; {len(l_buf)}] = {format_blood_bytes_literal(l_buf)}",
        f"priv const CLDR_GF_RECS: [u8; {len(gf_recs)}] = {format_blood_bytes_literal(bytes(gf_recs))}",
        f"priv const CLDR_GF_STRS: [u8; {len(gf_strs)}] = {format_blood_bytes_literal(gf_strs)}",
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
        "priv fn bytes_cmp_pool(a: [u8], a_start: u64, a_len: u64, pool: [u8], p_off: u64, p_len: u64) -> i32 {",
        "    let min_n = if a_len < p_len { a_len } else { p_len }",
        "    let i = 0u64",
        "    while i < min_n {",
        "        let ca = a[a_start + i]; let cb = pool[p_off + i]",
        "        if ca < cb { return -1i32 }",
        "        if ca > cb { return 1i32 }",
        "        i = i + 1u64",
        "    }",
        "    if a_len < p_len { -1i32 } else if a_len > p_len { 1i32 } else { 0i32 }",
        "}",
        "",
        "priv fn cldr_idx7_range(idx_tbl: [u8], count: u64, key: u32) -> (u64, u64) {",
        "    let lo = 0u64; let hi = count",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64; let off = mid * 7u64",
        "        let cur = read_u24_be(idx_tbl, off)",
        "        if cur == key { return (read_u16_le(idx_tbl, off + 3u64).to_u64(), read_u16_le(idx_tbl, off + 5u64).to_u64()) }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_bpe_tok_idx(b: u8) -> u64 {",
        "    if b >= 2u8 && b <= 31u8 { return (b - 2u8).to_u64() }",
        "    if b == 0x7Fu8 { return 30u64 }",
        "    if b == 0xC0u8 { return 31u64 }",
        "    if b == 0xC1u8 { return 32u64 }",
        "    if b >= 0xF5u8 { return 33u64 + (b - 0xF5u8).to_u64() }",
        "    255u64",
        "}",
        "",
        "priv fn cldr_bpe_is_literal(b: u8) -> bool {",
        "    (b >= 32u8 && b < 0x7Fu8) || (b >= 0x80u8 && b < 0xF5u8 && b != 0xC0u8 && b != 0xC1u8)",
        "}",
        "",
        "priv fn cldr_bpe_all_literal(src: [u8], off: u64, len: u64) -> bool {",
        "    let i = off; let end = off + len",
        "    while i < end {",
        "        if !cldr_bpe_is_literal(src[i]) { return false }",
        "        i = i + 1u64",
        "    }",
        "    true",
        "}",
        "",
        "priv fn cldr_bpe_decode_slow(d1: [u8], d2_off: [u8], d2_buf: [u8], src: [u8], start: u64, end: u64, mut dst: [u8], init_out: u64) -> u64 {",
        "    let stk = [0u8; 64]",
        "    let n_out = init_out",
        "    let i = start",
        "    while i < end {",
        "        let b = src[i]",
        "        i = i + 1u64",
        "        if cldr_bpe_is_literal(b) {",
        "            if n_out < dst.len() { dst[n_out] = b; n_out = n_out + 1u64 }",
        "            continue",
        "        }",
        "        let sp = 0u64",
        "        if b == 1u8 && i < end {",
        "            let pid = src[i].to_u64()",
        "            i = i + 1u64",
        "            let ps = read_u16_le(d2_off, pid * 2u64).to_u64()",
        "            let pe = read_u16_le(d2_off, (pid + 1u64) * 2u64).to_u64()",
        "            let k = pe",
        "            while k > ps && sp < 64u64 {",
        "                k = k - 1u64",
        "                stk[sp] = d2_buf[k]",
        "                sp = sp + 1u64",
        "            }",
        "        } else {",
        "            stk[0u64] = b",
        "            sp = 1u64",
        "        }",
        "        while sp > 0u64 {",
        "            sp = sp - 1u64",
        "            let cur = stk[sp]",
        "            let ti = cldr_bpe_tok_idx(cur)",
        "            if ti < 44u64 && ti * 2u64 + 1u64 < d1.len() && sp + 2u64 <= 64u64 {",
        "                stk[sp] = d1[ti * 2u64 + 1u64]",
        "                stk[sp + 1u64] = d1[ti * 2u64]",
        "                sp = sp + 2u64",
        "            } else if n_out < dst.len() {",
        "                dst[n_out] = cur",
        "                n_out = n_out + 1u64",
        "            }",
        "        }",
        "    }",
        "    n_out",
        "}",
        "",
        "priv fn cldr_bpe_decode_buf(d1: [u8], d2_off: [u8], d2_buf: [u8], src: [u8], off: u64, len: u64, mut dst: [u8]) -> u64 {",
        "    if len == 0u64 || off > src.len() || len > src.len() - off { return 0u64 }",
        "    let i = off; let end = off + len; let n_out = 0u64",
        "    while i < end {",
        "        let b = src[i]",
        "        if !cldr_bpe_is_literal(b) { return cldr_bpe_decode_slow(d1, d2_off, d2_buf, src, i, end, mut dst, n_out) }",
        "        if n_out < dst.len() { dst[n_out] = b; n_out = n_out + 1u64 }",
        "        i = i + 1u64",
        "    }",
        "    n_out",
        "}",
        "",
        "priv fn cldr_bpe_write_into(d1: [u8], d2_off: [u8], d2_buf: [u8], src: [u8], off: u64, len: u64, mut out: std.bytes.Bytes) {",
        "    if len == 0u64 || off > src.len() || len > src.len() - off { return }",
        "    if cldr_bpe_all_literal(src, off, len) { out.push_bytes(src[off..(off + len)]); return }",
        "    let buf = [0u8; 128]",
        "    let n = cldr_bpe_decode_buf(d1, d2_off, d2_buf, src, off, len, mut buf)",
        "    if n > 0u64 { out.push_bytes(buf[0u64..n]) }",
        "}",
        "",
        "priv fn cldr_bpe_str(d1: [u8], d2_off: [u8], d2_buf: [u8], src: [u8], off: u64, len: u64) -> str {",
        "    if len == 0u64 || off > src.len() || len > src.len() - off { return \"\" }",
        "    if cldr_bpe_all_literal(src, off, len) { return cldr_pool_str(src, off, len) }",
        "    let buf = [0u8; 128]",
        "    let n = cldr_bpe_decode_buf(d1, d2_off, d2_buf, src, off, len, mut buf)",
        "    if n == 0u64 { return \"\" }",
        "    (try std.bytes.to_str(buf[0u64..n])).ok() ?? \"\"",
        "}",
        "",
        "priv fn lang_to_key24(lang: Language) -> Option<u32> {",
        "    if (lang.raw & 0xFFFFFFFFFFu64) != 0u64 { .None } else { .Some(((lang.raw >> 40u64) & 0xFFFFFFu64).to_u32()) }",
        "}",
        "",
        "priv fn key24_to_lang(k: u32) -> Language { Language { raw: k.to_u64() << 40u64 } }",
        "",
        "priv fn lang_to_key15(lang: Language) -> Option<u16> {",
        "    let .Some(k24) = lang_to_key24(lang) else { return .None }",
        "    let b0 = (k24 >> 16u32) & 0xFFu32",
        "    let b1 = (k24 >> 8u32) & 0xFFu32",
        "    let b2 = k24 & 0xFFu32",
        "    if b0 < 97u32 || b0 > 122u32 || b1 < 97u32 || b1 > 122u32 { return .None }",
        "    let c2: u32 = if b2 == 0u32 { 0u32 } else if b2 >= 97u32 && b2 <= 122u32 { b2 - 96u32 } else { return .None }",
        "    .Some((((b0 - 96u32) << 10u32) | ((b1 - 96u32) << 5u32) | c2).to_u16())",
        "}",
        "",
        "priv fn key15_to_lang(k15: u32) -> Language {",
        "    let b0 = ((k15 >> 10u32) & 31u32) + 96u32",
        "    let b1 = ((k15 >> 5u32) & 31u32) + 96u32",
        "    let c2 = k15 & 31u32",
        "    let b2: u32 = if c2 == 0u32 { 0u32 } else { c2 + 96u32 }",
        "    key24_to_lang((b0 << 16u32) | (b1 << 8u32) | b2)",
        "}",
        "",
        "priv fn cldr_likely_script_id(scr: Script) -> Option<u8> {",
        f"    let lo = 0u64; let hi = {len(likely_scripts_sorted)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u32_le(CLDR_LIKELY_SCRIPTS, mid * 4u64)",
        "        if cur == scr.raw { return .Some(mid.to_u8()) }",
        "        if cur < scr.raw { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_likely_script_from_id(id: u8) -> Script {",
        "    Script { raw: read_u32_le(CLDR_LIKELY_SCRIPTS, id.to_u64() * 4u64) }",
        "}",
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
        "    let .Some(k15) = lang_to_key15(lang) else { return false }",
        f"    let lo = 0u64; let hi = {len(rtl_langs)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u16_le(CLDR_RTL_LANGS, mid * 2u64)",
        "        if cur == k15 { return true }",
        "        if cur < k15 { lo = mid + 1u64 } else { hi = mid }",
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
        "    match key {",
        *[
            (
                f"        0x{o:06X}u32 => return (key24_to_lang(0x{(nb[0] << 16) | (nb[1] << 8) | nb[2]:06X}u32), .None, .None)"
                if q == 0 else (
                    f"        0x{o:06X}u32 => return (key24_to_lang(0x{(nb[0] << 16) | (nb[1] << 8) | nb[2]:06X}u32), .Some(Script {{ raw: 0x{q:08X}u32 }}), .None)"
                    if (q & 0xFF) != 0 else
                    f"        0x{o:06X}u32 => return (key24_to_lang(0x{(nb[0] << 16) | (nb[1] << 8) | nb[2]:06X}u32), .None, .Some(Region {{ raw: 0x{q:08X}u32 }}))"
                )
            )
            for o, nb, q in lang_fast_alias_rows
        ],
        "        _ => ()",
        "    }",
        "    if (key & 0xFFu32) == 0u32 { return (lang, .None, .None) }",
        "    let .Some(k15) = lang_to_key15(lang) else { return (lang, .None, .None) }",
        "    let target = k15.to_u32()",
        f"    let lo = 0u64; let hi = {len(lang3_plain_rows)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let w = read_u32_le(CLDR_LANG_ALIASES, mid * 4u64)",
        "        let cur = w & 0x7FFFu32",
        "        if cur == target {",
        "            return (key15_to_lang((w >> 15u32) & 0x7FFFu32), .None, .None)",
        "        }",
        "        if cur < target { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (lang, .None, .None)",
        "}",
        "",
        "priv fn cldr_likely_ls(lang: Language, scr: Script) -> Option<Region> {",
        "    let .Some(k1) = lang_to_key15(lang) else { return .None }",
        "    let .Some(k2) = cldr_likely_script_id(scr) else { return .None }",
        f"    let lo = 0u64; let hi = {len(likely_ls_p)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 5u64",
        "        let c1 = read_u16_le(CLDR_LIKELY_LS, off)",
        "        let c2 = CLDR_LIKELY_LS[off + 2u64]",
        "        if c1 == k1 && c2 == k2 { return .Some(Region { raw: read_u16_le(CLDR_LIKELY_LS, off + 3u64).to_u32() << 16u32 }) }",
        "        if c1 < k1 || (c1 == k1 && c2 < k2) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_likely_lr(lang: Language, reg: Region) -> Option<Script> {",
        "    if (reg.raw & 0xFFFFu32) != 0u32 { return .None }",
        "    let .Some(k1) = lang_to_key15(lang) else { return .None }",
        "    match k1 {",
        "        " + " | ".join(f"{k}u16" for k in likely_lr_langs) + " => ()",
        "        _ => return .None",
        "    }",
        "    let k2: u16 = (reg.raw >> 16u32).to_u16()",
        f"    let lo = 0u64; let hi = {len(likely_lr_p)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 5u64",
        "        let c1 = read_u16_le(CLDR_LIKELY_LR, off)",
        "        let c2 = read_u16_le(CLDR_LIKELY_LR, off + 2u64)",
        "        if c1 == k1 && c2 == k2 { return .Some(cldr_likely_script_from_id(CLDR_LIKELY_LR[off + 4u64])) }",
        "        if c1 < k1 || (c1 == k1 && c2 < k2) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_likely_l(lang: Language) -> (Option<Script>, Option<Region>) {",
        "    let .Some(key) = lang_to_key15(lang) else { return (.None, .None) }",
        f"    let lo = 0u64; let hi = {len(likely_l_p)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 5u64",
        "        let cur = read_u16_le(CLDR_LIKELY_L, off)",
        "        if cur == key {",
        "            return (.Some(cldr_likely_script_from_id(CLDR_LIKELY_L[off + 2u64])), .Some(Region { raw: read_u16_le(CLDR_LIKELY_L, off + 3u64).to_u32() << 16u32 }))",
        "        }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (.None, .None)",
        "}",
        "",
        "priv fn cldr_grandfathered_alias(lower_hyphen: str) -> Option<str> {",
        "    let raw: [u8] = lower_hyphen",
        "    let n = raw.len()",
        f"    let lo = 0u64; let hi = {len(gf_rows)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 4u64",
        "        let kw = read_u16_le(CLDR_GF_RECS, off).to_u64()",
        "        let ord = bytes_cmp_pool(raw, 0u64, n, CLDR_GF_STRS, kw & 0x3FFu64, kw >> 10u64)",
        "        if ord == 0i32 {",
        "            let vw = read_u16_le(CLDR_GF_RECS, off + 2u64).to_u64()",
        "            return .Some(cldr_pool_str(CLDR_GF_STRS, vw & 0x3FFu64, vw >> 10u64))",
        "        }",
        "        if ord > 0i32 { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
    ]
    return "\n".join(lines)
