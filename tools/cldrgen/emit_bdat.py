"""Encodes deterministic BDAT v1 binary CLDR v48 data packs (--profile core|full / --locales)."""

from __future__ import annotations

import struct
import sys

sys.dont_write_bytecode = True

from cldr_common import (
    BDAT_DIR_ENTRY_SIZE,
    BDAT_HEADER_SIZE,
    BDAT_MAGIC,
    BDAT_SECTION_COUNT,
    BDAT_VERSION,
    CLDR_BASE_UNIT_KEYS,
    CORE_BASE_LOCALES,
    CORE_DATE_LOCALES,
    CORE_DISPLAY_LOCALES,
    CORE_REGIONAL_LOCALES,
    CORE_UNIT_LOCALES,
    DATE_INTERVAL_GROUPS,
    DATE_SKELETON_KEYS,
    NS_TO_ID,
    PLURAL_CAT_TO_ID,
    UNIT_WIDTHS,
    UNIT_WIDTH_TO_ID,
    fnv1a_64,
    pack_iso3_u32,
    pack_lang_u64,
    pack_qual_u32,
    pack_region_u32,
    pack_script_u32,
    try_split_locale_key,
)
from emit_blood_text_p7 import build_bdat_collation_section
from emit_blood_units import _encode_unit_prefix
from plurals_compile import compile_plural_tables


class BdatStringPool:
    """Deduplicated UTF-8 string pool with 32-bit offsets and 16-bit lengths."""

    def __init__(self) -> None:
        self._buf = bytearray()
        self._map: dict[str, tuple[int, int]] = {}

    def intern(self, text: str) -> tuple[int, int]:
        if text in self._map:
            return self._map[text]
        raw = text.encode("utf-8")
        if len(raw) > 0xFFFF:
            raise ValueError(f"string exceeds u16 length: {len(raw)}")
        off = len(self._buf)
        self._buf.extend(raw)
        ref = (off, len(raw))
        self._map[text] = ref
        return ref

    def to_bytes(self) -> bytes:
        return bytes(self._buf)


def _locale_matches_filter(loc: str, allowed: set[str] | None) -> bool:
    if allowed is None:
        return True
    base = loc.split("-", 1)[0]
    return loc in allowed or base in allowed


def _parse_likely_key(k: str) -> tuple[int, int, int] | None:
    parts = k.split("-")
    if parts[0] == "und":
        kl = 0
    else:
        if not parts[0].isalpha() or len(parts[0]) > 8:
            return None
        kl = pack_lang_u64(parts[0])
    ks, kr = 0, 0
    for p in parts[1:]:
        if len(p) == 4 and p.isalpha():
            ks = pack_script_u32(p)
        elif (len(p) == 2 and p.isalpha()) or (len(p) == 3 and p.isdigit()):
            kr = pack_region_u32(p)
        else:
            return None
    return kl, ks, kr


def build_bdat(ir: dict, profile: str = "full", locales: list[str] | None = None) -> bytes:
    """Builds a deterministic BDAT v1 binary pack for profile ('core'|'full') or custom locales."""
    if locales:
        allowed: set[str] | None = {l.strip().replace("_", "-") for l in locales if l.strip()}
        allowed.add("en")
        flags = 1 << 2
    elif profile == "core":
        allowed = (
            set(CORE_BASE_LOCALES) | set(CORE_REGIONAL_LOCALES)
            | set(CORE_DATE_LOCALES) | set(CORE_DISPLAY_LOCALES) | set(CORE_UNIT_LOCALES)
        )
        flags = 1 << 0
    elif profile == "full":
        allowed = None
        flags = 1 << 1
    else:
        raise ValueError(f"unknown profile: {profile!r}")

    pool = BdatStringPool()
    ver_off, ver_len = pool.intern(ir["cldr_version"])

    # Section 1: PLURAL_LOCALES (16 B/entry: lang:u64, qual:u32, card:u8, ord:u8, range:u8, pad:u8)
    compiled_p = compile_plural_tables(
        ir["plurals_cardinal"], ir["plurals_ordinal"], ir["plural_ranges"]
    )
    card_map: dict[str, int] = compiled_p["card_map"]  # type: ignore[assignment]
    ord_map: dict[str, int] = compiled_p["ord_map"]  # type: ignore[assignment]
    range_map: dict[str, int] = compiled_p["range_map"]  # type: ignore[assignment]
    all_pkeys = sorted(set(card_map) | set(ord_map) | set(range_map))
    sec1_rows: list[tuple[tuple[int, int], bytes]] = []
    for k in all_pkeys:
        if not _locale_matches_filter(k, allowed):
            continue
        parsed_key = try_split_locale_key(k)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        rec = struct.pack(
            "<QIBBBB",
            lr, qr,
            card_map.get(k, 0xFF),
            ord_map.get(k, 0x00),
            range_map.get(k, 0xFF),
            0,
        )
        sec1_rows.append(((lr, qr), rec))
    sec1_rows.sort(key=lambda kv: kv[0])
    sec1 = b"".join(r for _, r in sec1_rows)

    # Section 2: LIKELY_SUBTAGS (32 B/entry: kl:u64, ks:u32, kr:u32, vl:u64, vs:u32, vr:u32)
    sec2_rows: list[tuple[tuple[int, int, int], bytes]] = []
    for k, v in sorted(ir["likely_subtags"].items()):
        if allowed is not None and not k.startswith("und") and not _locale_matches_filter(k, allowed):
            continue
        k_parsed = _parse_likely_key(k)
        vparts = v.split("-")
        if k_parsed is None or len(vparts) < 3 or not vparts[0].isalpha() or len(vparts[0]) > 8:
            continue
        kl, ks, kr = k_parsed
        vl = pack_lang_u64(vparts[0])
        vs = pack_script_u32(vparts[1])
        vr = pack_region_u32(vparts[2])
        rec = struct.pack("<QIIQII", kl, ks, kr, vl, vs, vr)
        sec2_rows.append(((kl, ks, kr), rec))
    sec2_rows.sort(key=lambda kv: kv[0])
    sec2 = b"".join(r for _, r in sec2_rows)

    # Section 3: CURRENCIES (32 B/entry: iso:u32, idx:u8, minor:u8, pad:u16, sym_off:u32, sym_len:u16,
    #                        pad:u16, nar_off:u32, nar_len:u16, pad:u16, name_off:u32, name_len:u16, pad:u16)
    curs: dict[str, dict] = ir["currencies"]
    cur_codes = sorted(curs.keys())
    code_to_idx = {c: i for i, c in enumerate(cur_codes)}
    sec3_rows: list[tuple[int, bytes]] = []
    for idx, c in enumerate(cur_codes):
        info = curs[c]
        iso_u = pack_iso3_u32(c)
        so, sl = pool.intern(info["s"])
        no, nl = pool.intern(info["n"])
        mo, ml = pool.intern(info["name"])
        rec = struct.pack(
            "<IBBHIHHIHHIHH",
            iso_u, idx, int(info["d"]), 0,
            so, sl, 0,
            no, nl, 0,
            mo, ml, 0,
        )
        assert len(rec) == 32
        sec3_rows.append((iso_u, rec))
    sec3_rows.sort(key=lambda kv: kv[0])
    sec3 = b"".join(r for _, r in sec3_rows)

    # Section 4: REGION_CURRENCIES (8 B/entry: reg:u32, cur_idx:u8, pad:3B)
    sec4_rows: list[tuple[int, bytes]] = []
    for reg, cur in sorted(ir["region_currencies"].items()):
        if len(reg) == 2 and reg.isalpha() and cur in code_to_idx:
            rr = pack_region_u32(reg)
            sec4_rows.append((rr, struct.pack("<IBBBB", rr, code_to_idx[cur], 0, 0, 0)))
    sec4_rows.sort(key=lambda kv: kv[0])
    sec4 = b"".join(r for _, r in sec4_rows)

    # Section 5: NUMBER_SYMBOLS (48 B/entry)
    # <QIBBBBBB H I I H H I I H H I  -> exact 48 B:
    # 0..8:lang:u64, 8..12:qual:u32, 12:ns_id:u8, 13:def_ns:u8, 14:pp:u8, 15:gp:u8, 16:gs:u8, 17:gm:u8,
    # 18..20:dec_len:u16, 20..24:dec_off:u32, 24..28:grp_off:u32, 28..30:grp_len:u16,
    # 30..32:min_len:u16, 32..36:min_off:u32, 36..40:pct_off:u32, 40..42:pct_len:u16,
    # 42..44:psep_len:u16, 44..48:psep_off:u32
    sec5_map: dict[tuple[int, int, int], bytes] = {}
    for loc, entry in sorted(ir["numbers"].items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        def_ns_id = NS_TO_ID.get(entry["ns"], 0)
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
            rec = struct.pack(
                "<QIBBBBBBHI I H H I I H H I",
                lr, qr, ns_id, def_ns_id, pp, gp, gs, gm,
                dl, do, go, gl, ml, mo, po, pl, psep_l, psep_o,
            )
            assert len(rec) == 48
            sec5_map[(lr, qr, ns_id)] = rec
    sec5_rows = sorted(sec5_map.items())
    sec5 = b"".join(r for _, r in sec5_rows)

    # Section 6: COMPACT_PATTERNS (24 B/entry: lang:u64, qual:u32, exp:u8, cat:u8, len:u16, off:u32, pad:u32)
    sec6_map: dict[tuple[int, int, int, int], bytes] = {}
    for loc, entry in sorted(ir["numbers"].items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        for exp_s, cmap in sorted(entry["cmp"].items(), key=lambda kv: int(kv[0])):
            ev = int(exp_s)
            if "*" in cmap:
                so, sl = pool.intern(cmap["*"])
                sec6_map[(lr, qr, ev, 0xFF)] = struct.pack("<QIBBHII", lr, qr, ev, 0xFF, sl, so, 0)
            else:
                for cname, suf in sorted(cmap.items()):
                    cid = PLURAL_CAT_TO_ID[cname]
                    so, sl = pool.intern(suf)
                    sec6_map[(lr, qr, ev, cid)] = struct.pack("<QIBBHII", lr, qr, ev, cid, sl, so, 0)
    sec6_rows = sorted(sec6_map.items())
    sec6 = b"".join(r for _, r in sec6_rows)

    # Section 7: DATE_SYMBOLS (24 B/entry: lang:u64, qual:u32, kind:u8, idx:u8, len:u16, off:u32, pad:u32)
    kind_keys = (
        (0, "mf_w"), (1, "mf_a"), (2, "ms_w"), (3, "ms_a"),
        (4, "df_w"), (5, "df_a"), (6, "ds_w"), (7, "ds_a"),
        (8, "qf_w"), (9, "qf_a"), (10, "qs_w"), (11, "qs_a"),
        (12, "e_w"), (13, "e_a"), (14, "dp"),
    )
    sec7_map: dict[tuple[int, int, int, int], bytes] = {}
    for loc, d in sorted(ir["dates"].items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        for kid, field in kind_keys:
            vals = d.get(field)
            if not vals:
                continue
            for idx, text in enumerate(vals):
                so, sl = pool.intern(text)
                sec7_map[(lr, qr, kid, idx)] = struct.pack("<QIBBHII", lr, qr, kid, idx, sl, so, 0)
    sec7_rows = sorted(sec7_map.items())
    sec7 = b"".join(r for _, r in sec7_rows)

    # Sections 8..11: DisplayNames (languages 32B, scripts 24B, regions 24B, currencies 24B)
    sec8_map: dict[tuple[int, int, int, int], bytes] = {}
    sec9_map: dict[tuple[int, int, int], bytes] = {}
    sec10_map: dict[tuple[int, int, int], bytes] = {}
    sec11_map: dict[tuple[int, int, int], bytes] = {}
    for dloc, ddata in sorted(ir["display_names"].items()):
        if not _locale_matches_filter(dloc, allowed):
            continue
        parsed_key = try_split_locale_key(dloc)
        if parsed_key is None:
            continue
        dl, dq = parsed_key
        for tgt, text in sorted(ddata["l"].items()):
            parts = tgt.split("-")
            if len(parts) > 2 or not parts[0].isalpha() or len(parts[0]) > 8:
                continue
            if len(parts) == 2 and not (len(parts[1]) == 4 and parts[1].isalpha()):
                continue
            tl = pack_lang_u64(parts[0])
            ts = pack_script_u32(parts[1]) if len(parts) == 2 else 0
            so, sl = pool.intern(text)
            sec8_map[(dl, dq, tl, ts)] = struct.pack("<QIQIIHH", dl, dq, tl, ts, so, sl, 0)
        for sc, text in sorted(ddata["s"].items()):
            sr = pack_script_u32(sc)
            so, sl = pool.intern(text)
            sec9_map[(dl, dq, sr)] = struct.pack("<QIIIHH", dl, dq, sr, so, sl, 0)
        for rc, text in sorted(ddata["t"].items()):
            rr = pack_region_u32(rc)
            so, sl = pool.intern(text)
            sec10_map[(dl, dq, rr)] = struct.pack("<QIIIHH", dl, dq, rr, so, sl, 0)
        for cc, text in sorted(ddata["c"].items()):
            if cc not in code_to_idx:
                continue
            cu = pack_iso3_u32(cc)
            so, sl = pool.intern(text)
            sec11_map[(dl, dq, cu)] = struct.pack("<QIIIHH", dl, dq, cu, so, sl, 0)

    sec8_rows = sorted(sec8_map.items())
    sec9_rows = sorted(sec9_map.items())
    sec10_rows = sorted(sec10_map.items())
    sec11_rows = sorted(sec11_map.items())
    sec8 = b"".join(r for _, r in sec8_rows)
    sec9 = b"".join(r for _, r in sec9_rows)
    sec10 = b"".join(r for _, r in sec10_rows)
    sec11 = b"".join(r for _, r in sec11_rows)

    # Section 12: UNIT_PATTERNS (24 B/entry: lang:u64, qual:u32, uid:u8, wid:u8, cid:u8, pfx:u8, len:u16, pad:u16, off:u32)
    sec12_map: dict[tuple[int, int, int, int, int], bytes] = {}
    for loc, udata in sorted(ir.get("units", {}).items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        for width in UNIT_WIDTHS:
            wid = UNIT_WIDTH_TO_ID[width]
            w_obj = udata.get(width, {})
            for uid, ukey in enumerate(CLDR_BASE_UNIT_KEYS):
                pats = w_obj.get(ukey)
                if not pats:
                    continue
                if "*" in pats:
                    pfx, body = _encode_unit_prefix(pats["*"])
                    so, sl = pool.intern(body)
                    sec12_map[(lr, qr, uid, wid, 0xFF)] = struct.pack("<QIBBBBHHI", lr, qr, uid, wid, 0xFF, pfx, sl, 0, so)
                else:
                    for cname, pat in sorted(pats.items()):
                        if cname not in PLURAL_CAT_TO_ID:
                            continue
                        cid = PLURAL_CAT_TO_ID[cname]
                        pfx, body = _encode_unit_prefix(pat)
                        so, sl = pool.intern(body)
                        sec12_map[(lr, qr, uid, wid, cid)] = struct.pack("<QIBBBBHHI", lr, qr, uid, wid, cid, pfx, sl, 0, so)
            per_pat = udata.get("per", {}).get(width)
            if per_pat:
                so, sl = pool.intern(per_pat)
                sec12_map[(lr, qr, 254, wid, 0xFF)] = struct.pack("<QIBBBBHHI", lr, qr, 254, wid, 0xFF, 0, sl, 0, so)
    sec12_rows = sorted(sec12_map.items())
    sec12 = b"".join(r for _, r in sec12_rows)

    # Section 13: RANGE_TIME_SEPS (24 B/entry: lang:u64, qual:u32, rng_off:u32, rng_len:u16, tsep_len:u16, tsep_off:u32)
    sec13_map: dict[tuple[int, int], bytes] = {}
    for loc, entry in sorted(ir.get("ranges", {}).items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        ro, rl = pool.intern(entry.get("rng", "{0}\u2013{1}"))
        to, tl = pool.intern(entry.get("tsep", ":"))
        sec13_map[(lr, qr)] = struct.pack("<QIIHHI", lr, qr, ro, rl, tl, to)
    sec13_rows = sorted(sec13_map.items())
    sec13 = b"".join(r for _, r in sec13_rows)

    # Section 14: DATE_SKELETONS_INTERVALS (24 B/entry: lang:u64, qual:u32, kind:u8, sub:u8, len:u16, off:u32, pad:u32)
    sec14_map: dict[tuple[int, int, int, int], bytes] = {}
    for loc, sk_map in sorted(ir.get("skeletons", {}).items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        for sid, sk_key in enumerate(DATE_SKELETON_KEYS):
            val = sk_map.get(sk_key)
            if val:
                so, sl = pool.intern(val)
                sec14_map[(lr, qr, 0, sid)] = struct.pack("<QIBBHII", lr, qr, 0, sid, sl, so, 0)
    for loc, iv_map in sorted(ir.get("intervals", {}).items()):
        if not _locale_matches_filter(loc, allowed):
            continue
        parsed_key = try_split_locale_key(loc)
        if parsed_key is None:
            continue
        lr, qr = parsed_key
        for kid, grp_name, diff_keys in DATE_INTERVAL_GROUPS:
            g_obj = iv_map.get(grp_name, {})
            if isinstance(g_obj, dict):
                for did, dk in enumerate(diff_keys):
                    val = g_obj.get(dk)
                    if val:
                        so, sl = pool.intern(val)
                        sec14_map[(lr, qr, kid, did)] = struct.pack("<QIBBHII", lr, qr, kid, did, sl, so, 0)
        fb = iv_map.get("fb")
        if isinstance(fb, str) and fb:
            so, sl = pool.intern(fb)
            sec14_map[(lr, qr, 7, 0)] = struct.pack("<QIBBHII", lr, qr, 7, 0, sl, so, 0)
    sec14_rows = sorted(sec14_map.items())
    sec14 = b"".join(r for _, r in sec14_rows)
    sec15, sec15_cnt = build_bdat_collation_section(allowed)

    sec0 = pool.to_bytes()
    sections = [
        (0, sec0, len(sec0)),
        (1, sec1, len(sec1_rows)),
        (2, sec2, len(sec2_rows)),
        (3, sec3, len(sec3_rows)),
        (4, sec4, len(sec4_rows)),
        (5, sec5, len(sec5_rows)),
        (6, sec6, len(sec6_rows)),
        (7, sec7, len(sec7_rows)),
        (8, sec8, len(sec8_rows)),
        (9, sec9, len(sec9_rows)),
        (10, sec10, len(sec10_rows)),
        (11, sec11, len(sec11_rows)),
        (12, sec12, len(sec12_rows)),
        (13, sec13, len(sec13_rows)),
        (14, sec14, len(sec14_rows)),
        (15, sec15, sec15_cnt),
    ]
    assert len(sections) == BDAT_SECTION_COUNT

    dir_end = BDAT_HEADER_SIZE + BDAT_SECTION_COUNT * BDAT_DIR_ENTRY_SIZE
    cur_off = dir_end
    dir_bytes = bytearray()
    payload = bytearray()
    for sid, data, count in sections:
        dir_bytes.extend(struct.pack("<IIII", sid, cur_off, len(data), count))
        payload.extend(data)
        cur_off += len(data)

    total_len = cur_off
    tail_header = struct.pack("<II", ver_off, ver_len) + bytes(32)
    body = tail_header + bytes(dir_bytes) + bytes(payload)
    checksum = fnv1a_64(body)
    lead_header = struct.pack(
        "<4sHHIIQ",
        BDAT_MAGIC, BDAT_VERSION, flags, total_len, BDAT_SECTION_COUNT, checksum,
    )
    out = lead_header + body
    assert len(out) == total_len
    return out


def verify_bdat_bytes(data: bytes) -> dict[str, int | str]:
    """Validates a BDAT v1 pack's header, checksum, section bounds, and UTF-8 string pool."""
    dir_end = BDAT_HEADER_SIZE + BDAT_SECTION_COUNT * BDAT_DIR_ENTRY_SIZE
    if len(data) < dir_end:
        raise ValueError("BDAT truncated before section directory")
    magic, ver, flags, total_len, sec_count, checksum = struct.unpack_from("<4sHHIIQ", data, 0)
    if magic != BDAT_MAGIC or ver != BDAT_VERSION:
        raise ValueError(f"invalid BDAT magic/version: {magic!r} v{ver}")
    if total_len != len(data) or sec_count != BDAT_SECTION_COUNT:
        raise ValueError("BDAT length or section count mismatch")
    if fnv1a_64(data[24:]) != checksum:
        raise ValueError("BDAT FNV-1a checksum mismatch")
    ver_off, ver_len = struct.unpack_from("<II", data, 24)
    if data[32:64] != bytes(32):
        raise ValueError("BDAT reserved header bytes non-zero")

    rec_sizes = (1, 16, 32, 32, 8, 48, 24, 24, 32, 24, 24, 24, 24, 24, 24, 24)
    counts: dict[str, int | str] = {"total_bytes": total_len, "flags": flags}
    pool_bytes = b""
    for i in range(BDAT_SECTION_COUNT):
        sid, off, length, count = struct.unpack_from("<IIII", data, BDAT_HEADER_SIZE + i * 16)
        if sid != i or off > total_len or length > total_len - off:
            raise ValueError(f"BDAT section {i} out of bounds")
        if count * rec_sizes[i] != length:
            raise ValueError(f"BDAT section {i} length {length} != {count} * {rec_sizes[i]}")
        if i == 0:
            pool_bytes = data[off : off + length]
            pool_bytes.decode("utf-8")
        counts[f"sec_{i}"] = count
    if ver_off > len(pool_bytes) or ver_len > len(pool_bytes) - ver_off:
        raise ValueError("BDAT cldr_version ref out of bounds")
    counts["cldr_version"] = pool_bytes[ver_off : ver_off + ver_len].decode("utf-8")
    return counts
