"""Compact, independently tree-shakeable Blood emitters for CLDR v48 units, ranges, skeletons, and intervals."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_BASE_UNIT_KEYS,
    CLDR_VERSION,
    CORE_UNIT_LOCALES,
    PLURAL_CAT_TO_ID,
    UNIT_WIDTHS,
    UNIT_WIDTH_TO_ID,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_u16_le,
)
from cldr_compress import CompressedStringPool

_EN_GB_KEY24 = pack_lang3_u32("en") | 0x01
_ZH_HANT_KEY24 = pack_lang3_u32("zh") | 0x01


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


def _rs_loc_key24(loc: str) -> int:
    if loc == "en-GB":
        return _EN_GB_KEY24
    if loc == "zh-Hant":
        return _ZH_HANT_KEY24
    return pack_lang3_u32(loc)


def _collect_unit_width_items(
    ir_units: dict[str, dict],
    loc_keys: list[tuple[int, str]],
    width: str,
    pool: CompressedStringPool,
    fallback_short: bool = False,
) -> list[tuple[int, list[tuple[int, int, str]]]]:
    en_w = _resolve_locale_dict(ir_units, "en").get(width, {})
    en_s = _resolve_locale_dict(ir_units, "en").get("short", {})
    en_n = _resolve_locale_dict(ir_units, "en").get("narrow", {})

    def _is_nospace_of(narrow_pats: dict[str, str], short_pats: dict[str, str]) -> bool:
        if not narrow_pats or not short_pats or set(narrow_pats.keys()) != set(short_pats.keys()):
            return False
        for k, sp in short_pats.items():
            spfx, sbody = _encode_unit_prefix(sp)
            npfx, nbody = _encode_unit_prefix(narrow_pats[k])
            if spfx not in (1, 3, 4) or npfx != 2 or nbody != sbody:
                return False
        return True

    def _short_stored(loc: str, ukey: str) -> dict[str, str] | None:
        s_map = _resolve_locale_dict(ir_units, loc).get("short", {})
        loc_s = s_map.get(ukey)
        if loc == "en":
            return loc_s
        return loc_s if (loc_s and loc_s != en_s.get(ukey)) else None

    per_loc: list[tuple[int, list[tuple[int, int, str]]]] = []
    for k24, loc in loc_keys:
        w_map = _resolve_locale_dict(ir_units, loc).get(width, {})
        fb_w = _fallback_locale_dict(ir_units, loc).get(width, {})
        n_map = _resolve_locale_dict(ir_units, loc).get("narrow", {})
        recs: list[tuple[int, int, str]] = []
        for uid, ukey in enumerate(CLDR_BASE_UNIT_KEYS):
            pats = w_map.get(ukey)
            if not pats:
                continue
            if width == "short":
                fb_pats = fb_w.get(ukey) or en_w.get(ukey)
                if loc != "en" and pats == fb_pats:
                    continue
                # Encode narrow == nospace(short) via pfx 5/6/7 when narrow matches nospace(pats).
                loc_n = n_map.get(ukey)
                use_nospace = loc_n is not None and _is_nospace_of(loc_n, pats)
                nospace_map = {1: 5, 3: 6, 4: 7}
                if "*" in pats:
                    pfx, body = _encode_unit_prefix(pats["*"])
                    if use_nospace:
                        pfx = nospace_map[pfx]
                    pool.add(body)
                    recs.append((uid, (pfx << 3) | 6, body))
                else:
                    other_pat = pats.get("other")
                    for cname, pat in sorted(pats.items()):
                        if cname not in PLURAL_CAT_TO_ID:
                            continue
                        if cname != "other" and other_pat is not None and pat == other_pat:
                            continue
                        pfx, body = _encode_unit_prefix(pat)
                        if use_nospace:
                            pfx = nospace_map[pfx]
                        pool.add(body)
                        recs.append((uid, (pfx << 3) | PLURAL_CAT_TO_ID[cname], body))
                continue

            if fallback_short:
                if width == "narrow":
                    s_stored = _short_stored(loc, ukey)
                    if loc == "en":
                        if en_s.get(ukey) and (pats == en_s.get(ukey) or _is_nospace_of(pats, en_s[ukey])):
                            continue
                    elif s_stored is not None:
                        if pats == s_stored or _is_nospace_of(pats, s_stored):
                            continue
                    else:
                        fb_pats = en_n.get(ukey) or en_s.get(ukey)
                        if pats == fb_pats:
                            continue
                else:
                    if loc == "en":
                        if en_s.get(ukey) and pats == en_s.get(ukey):
                            continue
                    else:
                        s_stored = _short_stored(loc, ukey)
                        if s_stored is not None:
                            if pats == s_stored:
                                continue
                        else:
                            fb_pats = en_w.get(ukey) or en_s.get(ukey)
                            if pats == fb_pats:
                                continue
            else:
                fb_pats = fb_w.get(ukey) or en_w.get(ukey)
                if loc != "en" and pats == fb_pats:
                    continue

            if "*" in pats:
                pfx, body = _encode_unit_prefix(pats["*"])
                pool.add(body)
                recs.append((uid, (pfx << 3) | 6, body))
            else:
                other_pat = pats.get("other")
                # In `long`, collapse pure {one, other} pairs where other == one + ("s"|"a") into 1 record (pfx 5/6/7).
                if width == "long" and other_pat is not None:
                    active_cats = {
                        c: p for c, p in pats.items()
                        if c in PLURAL_CAT_TO_ID and (c == "other" or p != other_pat)
                    }
                    if set(active_cats.keys()) == {"one", "other"}:
                        p1, b1 = _encode_unit_prefix(active_cats["one"])
                        p5, b5 = _encode_unit_prefix(active_cats["other"])
                        if p1 == p5 and b5.startswith(b1):
                            suf = b5[len(b1):]
                            lpfx = 5 if (p1 == 1 and suf == "s") else (6 if (p1 == 3 and suf == "s") else (7 if (p1 == 1 and suf == "a") else 0))
                            if lpfx != 0:
                                pool.add(b1)
                                recs.append((uid, (lpfx << 3) | 6, b1))
                                continue
                for cname, pat in sorted(pats.items()):
                    if cname not in PLURAL_CAT_TO_ID:
                        continue
                    if cname != "other" and other_pat is not None and pat == other_pat:
                        continue
                    pfx, body = _encode_unit_prefix(pat)
                    pool.add(body)
                    recs.append((uid, (pfx << 3) | PLURAL_CAT_TO_ID[cname], body))
        if recs:
            per_loc.append((k24, recs))
    return per_loc


def _pack_unit_width(
    per_loc: list[tuple[int, list[tuple[int, int, str]]]],
    pool: CompressedStringPool,
) -> tuple[bytes, bytes, int, int]:
    """Packs unit records into 4 bytes each: uid(6) | cat(3) | pfx(3) | so(14) | sl(6)."""
    idx_buf = bytearray()
    rec_buf = bytearray()
    rec_count = 0
    for k24, recs in per_loc:
        start_i = rec_count
        for uid, pfx_cat, body in recs:
            so, sl = pool.ref(body)
            assert uid < 64 and so < 16384 and sl < 64, f"unit rec overflow: uid={uid} so={so} sl={sl}"
            word = (uid & 0x3F) | ((pfx_cat & 0x3F) << 6) | ((so & 0x3FFF) << 12) | ((sl & 0x3F) << 26)
            rec_buf.extend(word.to_bytes(4, "little"))
            rec_count += 1
        idx_buf.extend(
            bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF])
            + pack_u16_le(start_i) + pack_u16_le(rec_count)
        )
    return bytes(idx_buf), bytes(rec_buf), rec_count, len(per_loc)


def _verify_unit_tables(
    ir_units: dict[str, dict],
    loc_keys: list[tuple[int, str]],
    s_idx: bytes, s_rec: bytes,
    n_idx: bytes, n_rec: bytes,
    l_idx: bytes, l_rec: bytes,
    d1: bytes, d2_off: bytes, d2_buf: bytes, unit_strs: bytes,
) -> None:
    en_k24 = pack_lang3_u32("en")
    pfx_map = {0: "", 1: "{0} ", 2: "{0}", 3: "{0}\u00a0", 4: "{0}\u202f"}

    def find_range(idx: bytes, k24: int) -> tuple[int, int]:
        cnt = len(idx) // 7
        for i in range(cnt):
            off = i * 7
            cur = (idx[off] << 16) | (idx[off + 1] << 8) | idx[off + 2]
            if cur == k24:
                return int.from_bytes(idx[off + 3:off + 5], "little"), int.from_bytes(idx[off + 5:off + 7], "little")
        return 0, 0

    def rec_in(recs: bytes, s: int, e: int, uid: int, want: int, mode: str) -> str | None:
        fb = None
        for i in range(s, e):
            w = int.from_bytes(recs[i * 4:i * 4 + 4], "little")
            if (w & 0x3F) != uid:
                continue
            cat = (w >> 6) & 7
            pfx = (w >> 9) & 7
            so = (w >> 12) & 0x3FFF
            sl = (w >> 26) & 0x3F
            body = CompressedStringPool._decode(d1, d2_off, d2_buf, unit_strs[so:so + sl])[0].decode("utf-8")
            suf = ""
            if mode == "short_for_narrow":
                if pfx in (5, 6, 7):
                    pfx = 2
            elif mode == "short":
                pfx = {5: 1, 6: 3, 7: 4}.get(pfx, pfx)
            elif mode == "long" and pfx >= 5:
                if want != 1:
                    suf = "a" if pfx == 7 else "s"
                pfx = 3 if pfx == 6 else 1
            val = pfx_map[pfx] + body + suf
            if cat == want or cat == 6:
                return val
            if cat == 5:
                fb = val
        return fb

    for k24, loc in loc_keys:
        for width, w_idx, w_rec in (("short", s_idx, s_rec), ("narrow", n_idx, n_rec), ("long", l_idx, l_rec)):
            w_map = _resolve_locale_dict(ir_units, loc).get(width, {})
            en_w = _resolve_locale_dict(ir_units, "en").get(width, {})
            for uid, ukey in enumerate(CLDR_BASE_UNIT_KEYS):
                pats = w_map.get(ukey) or en_w.get(ukey)
                if not pats:
                    continue
                for cname, cid in PLURAL_CAT_TO_ID.items():
                    want = pats.get("*") or pats.get(cname) or pats.get("other")
                    if width == "short":
                        s0, e0 = find_range(s_idx, k24)
                        got = rec_in(s_rec, s0, e0, uid, cid, "short")
                        if got is None:
                            se, ee = find_range(s_idx, en_k24)
                            got = rec_in(s_rec, se, ee, uid, cid, "short")
                    else:
                        s_mode = "short_for_narrow" if width == "narrow" else "short"
                        s0, e0 = find_range(w_idx, k24)
                        got = rec_in(w_rec, s0, e0, uid, cid, width)
                        if got is None and loc != "en":
                            ss, es = find_range(s_idx, k24)
                            got = rec_in(s_rec, ss, es, uid, cid, s_mode)
                        if got is None:
                            se, ee = find_range(w_idx, en_k24)
                            got = rec_in(w_rec, se, ee, uid, cid, width)
                        if got is None:
                            se, ee = find_range(s_idx, en_k24)
                            got = rec_in(s_rec, se, ee, uid, cid, s_mode)
                    assert got == want, f"unit mismatch {loc}/{width}/{ukey}/{cname}: got {got!r} != {want!r}"


def render_cldr_units_blood(ir: dict) -> str:
    """Emits `data/cldr_units.blood` with 4B bit-packed unit records and BPE+phrase-compressed pool."""
    ir_units: dict[str, dict] = ir["units"]
    loc_keys = sorted(((pack_lang3_u32(loc), loc) for loc in set(CORE_UNIT_LOCALES)), key=lambda x: x[0])

    pool = CompressedStringPool(max_phrases=200)
    s_items = _collect_unit_width_items(ir_units, loc_keys, "short", pool, fallback_short=False)
    n_items = _collect_unit_width_items(ir_units, loc_keys, "narrow", pool, fallback_short=True)
    l_items = _collect_unit_width_items(ir_units, loc_keys, "long", pool, fallback_short=True)

    en_per = _resolve_locale_dict(ir_units, "en").get("per", {})
    per_items: list[tuple[tuple[int, int], str]] = []
    for k24, loc in loc_keys:
        pmap = _resolve_locale_dict(ir_units, loc).get("per", {})
        fb_per = _fallback_locale_dict(ir_units, loc).get("per", {})
        for width in UNIT_WIDTHS:
            wid = UNIT_WIDTH_TO_ID[width]
            pat = pmap.get(width)
            if not pat:
                continue
            if loc != "en" and pat == (fb_per.get(width) or en_per.get(width)):
                continue
            pool.add(pat)
            per_items.append(((k24, wid), pat))

    d1, d2_off, d2_buf, unit_strs = pool.tables()
    assert len(unit_strs) < 16384, f"merged unit pool exceeds 14-bit offset: {len(unit_strs)}"

    s_idx, s_rec, s_n, s_lc = _pack_unit_width(s_items, pool)
    n_idx, n_rec, n_n, n_lc = _pack_unit_width(n_items, pool)
    l_idx, l_rec, l_n, l_lc = _pack_unit_width(l_items, pool)
    _verify_unit_tables(ir_units, loc_keys, s_idx, s_rec, n_idx, n_rec, l_idx, l_rec, d1, d2_off, d2_buf, unit_strs)

    per_items.sort(key=lambda kv: kv[0])
    per_tbl = b"".join(
        bytes([(k24 >> 16) & 0xFF, (k24 >> 8) & 0xFF, k24 & 0xFF, wid])
        + pack_u16_le(pool.ref(pat)[0]) + bytes([pool.ref(pat)[1]])
        for (k24, wid), pat in per_items
    )

    en_hex = f"0x{pack_lang3_u32('en'):06X}u32"
    lines = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// 4B-packed CLDR unit tables: short ({s_n}), narrow ({n_n}), long ({l_n}), per ({len(per_items)}) across {len(loc_keys)} locales.",
        "namespace i18n",
        "",
        f"priv const CLDR_UNIT_S_IDX: [u8; {len(s_idx)}] = {format_blood_bytes_literal(s_idx)}",
        f"priv const CLDR_UNIT_S_RECS: [u8; {len(s_rec)}] = {format_blood_bytes_literal(s_rec)}",
        f"priv const CLDR_UNIT_N_IDX: [u8; {len(n_idx)}] = {format_blood_bytes_literal(n_idx)}",
        f"priv const CLDR_UNIT_N_RECS: [u8; {len(n_rec)}] = {format_blood_bytes_literal(n_rec)}",
        f"priv const CLDR_UNIT_L_IDX: [u8; {len(l_idx)}] = {format_blood_bytes_literal(l_idx)}",
        f"priv const CLDR_UNIT_L_RECS: [u8; {len(l_rec)}] = {format_blood_bytes_literal(l_rec)}",
        f"priv const CLDR_UNIT_PER_TBL: [u8; {len(per_tbl)}] = {format_blood_bytes_literal(per_tbl)}",
        f"priv const CLDR_UNIT_D1: [u8; {len(d1)}] = {format_blood_bytes_literal(d1)}",
        f"priv const CLDR_UNIT_D2_OFF: [u8; {len(d2_off)}] = {format_blood_bytes_literal(d2_off)}",
        f"priv const CLDR_UNIT_D2_BUF: [u8; {len(d2_buf)}] = {format_blood_bytes_literal(d2_buf)}",
        f"priv const CLDR_UNIT_STRS: [u8; {len(unit_strs)}] = {format_blood_bytes_literal(unit_strs)}",
        "",
        "priv fn cldr_unit_rec_in(recs: [u8], start: u64, end: u64, uid: u8, want_cat: u8) -> Option<(u8, u64, u64)> {",
        "    let lo = start; let hi = end",
        "    let target = uid.to_u32()",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u32_le(recs, mid * 4u64) & 0x3Fu32",
        "        if cur < target { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    let fb: Option<(u8, u64, u64)> = .None",
        "    let i = lo",
        "    while i < end {",
        "        let w = read_u32_le(recs, i * 4u64)",
        "        if (w & 0x3Fu32) != target { break }",
        "        let cat = ((w >> 6u32) & 7u32).to_u8()",
        "        let pfx = ((w >> 9u32) & 7u32).to_u8()",
        "        let so = ((w >> 12u32) & 0x3FFFu32).to_u64()",
        "        let sl = ((w >> 26u32) & 0x3Fu32).to_u64()",
        "        if cat == want_cat || cat == 6u8 { return .Some((pfx, so, sl)) }",
        "        if cat == 5u8 { fb = .Some((pfx, so, sl)) }",
        "        i = i + 1u64",
        "    }",
        "    fb",
        "}",
        "",
        "priv fn cldr_unit_try_key(idx_tbl: [u8], idx_cnt: u64, recs: [u8], k24: u32, uid: u8, want: u8) -> Option<(u8, u64, u64)> {",
        "    let (s, e) = cldr_idx7_range(idx_tbl, idx_cnt, k24)",
        "    if s < e { return cldr_unit_rec_in(recs, s, e, uid, want) }",
        "    .None",
        "}",
        "",
        "priv fn cldr_norm_short_pfx(pfx: u8, for_narrow: bool) -> u8 {",
        "    if pfx < 5u8 { return pfx }",
        "    if for_narrow { return 2u8 }",
        "    if pfx == 5u8 { 1u8 } else if pfx == 6u8 { 3u8 } else { 4u8 }",
        "}",
        "",
        "priv fn cldr_unit_lookup_with_short_fb(idx_tbl: [u8], idx_cnt: u64, recs: [u8], locale: Locale, uid: u8, want: u8, is_narrow: bool) -> (u8, u64, u64, u8) {",
        "    if lang_to_key24(locale.language) is .Some(k1) {",
        "        if cldr_unit_try_key(idx_tbl, idx_cnt, recs, k1, uid, want) is .Some((p, o, l)) {",
        "            return cldr_decode_long_pfx(p, o, l, want, is_narrow)",
        "        }",
        f"        if k1 != {en_hex} {{",
        f"            if cldr_unit_try_key(CLDR_UNIT_S_IDX, {s_lc}u64, CLDR_UNIT_S_RECS, k1, uid, want) is .Some((p, o, l)) {{",
        "                return (cldr_norm_short_pfx(p, is_narrow), o, l, 0u8)",
        "            }",
        "        }",
        "    }",
        f"    if cldr_unit_try_key(idx_tbl, idx_cnt, recs, {en_hex}, uid, want) is .Some((p, o, l)) {{",
        "        return cldr_decode_long_pfx(p, o, l, want, is_narrow)",
        "    }",
        f"    let (p, o, l) = cldr_unit_try_key(CLDR_UNIT_S_IDX, {s_lc}u64, CLDR_UNIT_S_RECS, {en_hex}, uid, want) ?? (0u8, 0u64, 0u64)",
        "    (cldr_norm_short_pfx(p, is_narrow), o, l, 0u8)",
        "}",
        "",
        "priv fn cldr_decode_long_pfx(p: u8, o: u64, l: u64, want: u8, is_narrow: bool) -> (u8, u64, u64, u8) {",
        "    if is_narrow || p < 5u8 { return (p, o, l, 0u8) }",
        "    let suf: u8 = if want == 1u8 { 0u8 } else if p == 7u8 { 97u8 } else { 115u8 }",
        "    let np: u8 = if p == 6u8 { 3u8 } else { 1u8 }",
        "    (np, o, l, suf)",
        "}",
        "",
        "priv fn cldr_unit_span(locale: Locale, width: UnitWidth, uid: u8, cat: PluralCategory) -> (u8, u64, u64, u8) {",
        "    let want = plural_category_index(cat).to_u8()",
        "    match width {",
        "        .Short => {",
        "            if lang_to_key24(locale.language) is .Some(k1) {",
        f"                if cldr_unit_try_key(CLDR_UNIT_S_IDX, {s_lc}u64, CLDR_UNIT_S_RECS, k1, uid, want) is .Some((p, o, l)) {{",
        "                    return (cldr_norm_short_pfx(p, false), o, l, 0u8)",
        "                }",
        "            }",
        f"            let (p, o, l) = cldr_unit_try_key(CLDR_UNIT_S_IDX, {s_lc}u64, CLDR_UNIT_S_RECS, {en_hex}, uid, want) ?? (0u8, 0u64, 0u64)",
        "            (cldr_norm_short_pfx(p, false), o, l, 0u8)",
        "        }",
        f"        .Narrow => cldr_unit_lookup_with_short_fb(CLDR_UNIT_N_IDX, {n_lc}u64, CLDR_UNIT_N_RECS, locale, uid, want, true)",
        f"        .Long => cldr_unit_lookup_with_short_fb(CLDR_UNIT_L_IDX, {l_lc}u64, CLDR_UNIT_L_RECS, locale, uid, want, false)",
        "    }",
        "}",
        "",
        "priv fn cldr_unit_decode_buf(off: u64, len: u64, suf: u8, mut dst: [u8]) -> u64 {",
        "    let n = cldr_bpe_decode_buf(CLDR_UNIT_D1, CLDR_UNIT_D2_OFF, CLDR_UNIT_D2_BUF, CLDR_UNIT_STRS, off, len, mut dst)",
        "    if suf != 0u8 && n < dst.len() { dst[n] = suf; n = n + 1u64 }",
        "    n",
        "}",
        "",
        "priv fn cldr_unit_per_search(lang: Language, wid: u8) -> Option<(u64, u64)> {",
        "    let .Some(k1) = lang_to_key24(lang) else { return .None }",
        f"    let lo = 0u64; let hi = {len(per_items)}u64",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 7u64",
        "        let cl = read_u24_be(CLDR_UNIT_PER_TBL, off)",
        "        let cw = CLDR_UNIT_PER_TBL[off + 3u64]",
        "        if cl == k1 && cw == wid {",
        "            return .Some((read_u16_le(CLDR_UNIT_PER_TBL, off + 4u64).to_u64(), CLDR_UNIT_PER_TBL[off + 6u64].to_u64()))",
        "        }",
        "        if cl < k1 || (cl == k1 && cw < wid) { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    .None",
        "}",
        "",
        "priv fn cldr_unit_per_span(locale: Locale, wid: u8) -> (u64, u64) {",
        "    if cldr_unit_per_search(locale.language, wid) is .Some(v) { return v }",
        "    cldr_unit_per_search(LANG_EN, wid) ?? (0u64, 0u64)",
        "}",
        "",
        "priv fn cldr_unit_per_str(locale: Locale, wid: u8) -> str {",
        "    let (off, len) = cldr_unit_per_span(locale, wid)",
        "    cldr_bpe_str(CLDR_UNIT_D1, CLDR_UNIT_D2_OFF, CLDR_UNIT_D2_BUF, CLDR_UNIT_STRS, off, len)",
        "}",
        "",
    ]
    return "\n".join(lines)
