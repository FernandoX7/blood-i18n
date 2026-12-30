"""Offline Unicode 18.0.0 NFC extractor & ultra-compact Blood emitter (`data/unicode_nfc.blood`)."""

from __future__ import annotations

from pathlib import Path
import sys

sys.dont_write_bytecode = True

from cldr_common import format_blood_bytes_literal, pack_u16_le


def _pack_u24_le(v: int) -> bytes:
    return bytes([v & 0xFF, (v >> 8) & 0xFF, (v >> 16) & 0xFF])


def extract_nfc_from_ucd(ucd_dir: Path) -> dict:
    """Extracts exact Unicode 18.0.0 canonical decompositions, primary composites, and NFC_QC."""
    raw_decomp: dict[int, list[int]] = {}
    for ln in (ucd_dir / "UnicodeData.txt").read_text(encoding="utf-8").splitlines():
        f = ln.split(";")
        cp = int(f[0], 16)
        d = f[5].strip()
        if d and not d.startswith("<"):
            raw_decomp[cp] = [int(x, 16) for x in d.split()]

    excl: set[int] = set()
    qc_no: set[int] = set()
    qc_maybe: set[int] = set()
    for ln in (ucd_dir / "DerivedNormalizationProps.txt").read_text(encoding="utf-8").splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s:
            continue
        parts = [p.strip() for p in s.split(";")]
        rng = parts[0]
        if ".." in rng:
            a_s, b_s = rng.split("..")
            a, b = int(a_s, 16), int(b_s, 16)
        else:
            a = b = int(rng, 16)
        if parts[1] == "Full_Composition_Exclusion":
            for cp in range(a, b + 1):
                excl.add(cp)
        elif parts[1] == "NFC_QC":
            for cp in range(a, b + 1):
                if parts[2] == "N":
                    qc_no.add(cp)
                elif parts[2] == "M":
                    qc_maybe.add(cp)

    singletons = {cp: seq[0] for cp, seq in raw_decomp.items() if len(seq) == 1}
    pairs = {cp: (seq[0], seq[1]) for cp, seq in raw_decomp.items() if len(seq) == 2}
    assert len(singletons) + len(pairs) == len(raw_decomp)
    assert qc_no == excl == (set(singletons) | {cp for cp in pairs if cp in excl})

    prim_bmp: list[list[int]] = []
    prim_astral: list[list[int]] = []
    excl_pairs: list[list[int]] = []
    for cp in sorted(pairs):
        a, b = pairs[cp]
        if cp in excl:
            excl_pairs.append([cp, a, b])
        elif cp <= 0xFFFF and a <= 0xFFFF and b <= 0xFFFF:
            prim_bmp.append([cp, a, b])
        else:
            prim_astral.append([cp, a, b])

    prim_b = {b for _, _, b in prim_bmp} | {b for _, _, b in prim_astral}
    hangul_vt = set(range(0x1161, 0x1176)) | set(range(0x11A8, 0x11C3))
    qc_maybe_extra = sorted(qc_maybe - prim_b - hangul_vt)
    assert prim_b <= qc_maybe

    cjk_bmp = [0] * 512
    cjk_sup = [0] * 544
    other_singletons: list[list[int]] = []
    for cp, tgt in sorted(singletons.items()):
        if 0xF900 <= cp <= 0xFAFF:
            cjk_bmp[cp - 0xF900] = tgt
        elif 0x2F800 <= cp <= 0x2FA1F:
            cjk_sup[cp - 0x2F800] = tgt
        else:
            other_singletons.append([cp, tgt])

    return {
        "prim_bmp": prim_bmp,
        "prim_astral": prim_astral,
        "excl_pairs": excl_pairs,
        "cjk_bmp": cjk_bmp,
        "cjk_sup": cjk_sup,
        "other_singletons": other_singletons,
        "qc_maybe_extra": qc_maybe_extra,
    }


def _encode_prim_bmp_stream(
    prim_bmp: list[list[int]],
    a_to_idx: dict[int, int],
    b_to_idx: dict[int, int],
) -> tuple[bytes, int]:
    """Pair-folds (+1/+1 and +1/+0x20) and delta-encodes BMP primary composites."""
    by_cp = {cp: (a, b) for cp, a, b in prim_bmp}
    used: set[int] = set()
    recs: list[tuple[int, int, int, int]] = []  # (cp, mode, a_idx, b_idx)
    for cp, a, b in prim_bmp:
        if cp in used:
            continue
        mode = 0
        if (cp + 1) in by_cp:
            na, nb = by_cp[cp + 1]
            if nb == b and na == a + 1:
                mode = 1
                used.add(cp + 1)
            elif nb == b and na == a + 0x20:
                mode = 2
                used.add(cp + 1)
        used.add(cp)
        recs.append((cp, mode, a_to_idx[a], b_to_idx[b]))

    buf = bytearray()
    prev_cp = 0
    for cp, mode, ai, bi in recs:
        assert 0 <= ai < 512 and 0 <= bi < 128 and 0 <= mode <= 2
        delta = cp - prev_cp
        if 0 < delta < 63:
            buf.append((mode << 6) | delta)
        else:
            buf.append((mode << 6) | 63)
            buf.extend(pack_u16_le(cp))
        packed = ai | (bi << 9)
        buf.extend(pack_u16_le(packed))
        prev_cp = cp + (1 if mode != 0 else 0)
    return bytes(buf), len(recs)


def _decode_prim_bmp_verify(
    stream: bytes,
    prim_a: list[int],
    pair_b: list[int],
    expected: list[list[int]],
) -> None:
    got: list[list[int]] = []
    pos = 0
    cur_cp = 0
    n = len(stream)
    while pos < n:
        hdr = stream[pos]
        pos += 1
        mode = hdr >> 6
        d = hdr & 0x3F
        if d < 63:
            cur_cp += d
        else:
            cur_cp = int.from_bytes(stream[pos : pos + 2], "little")
            pos += 2
        packed = int.from_bytes(stream[pos : pos + 2], "little")
        pos += 2
        a = prim_a[packed & 0x1FF]
        b = pair_b[(packed >> 9) & 0x7F]
        got.append([cur_cp, a, b])
        if mode == 1:
            cur_cp += 1
            got.append([cur_cp, a + 1, b])
        elif mode == 2:
            cur_cp += 1
            got.append([cur_cp, a + 0x20, b])
    assert got == expected, f"prim_bmp stream roundtrip mismatch ({len(got)} vs {len(expected)})"


def render_unicode_nfc_blood(text_ir: dict) -> str:
    """Emits ultra-compact, tree-shakeable `data/unicode_nfc.blood` for Unicode 18.0.0 NFC."""
    nfc = text_ir["nfc"]
    prim_bmp: list[list[int]] = nfc["prim_bmp"]
    prim_astral: list[list[int]] = nfc["prim_astral"]
    excl_pairs: list[list[int]] = nfc["excl_pairs"]
    cjk_bmp: list[int] = nfc["cjk_bmp"]
    cjk_sup: list[int] = nfc["cjk_sup"]
    other_sing: list[list[int]] = nfc["other_singletons"]
    qc_maybe_extra: list[int] = nfc["qc_maybe_extra"]

    prim_b_sorted = sorted({b for _, _, b in prim_bmp} | {b for _, _, b in prim_astral})
    excl_only_b = sorted({b for _, _, b in excl_pairs} - set(prim_b_sorted))
    pair_b = prim_b_sorted + excl_only_b
    b_to_idx = {b: i for i, b in enumerate(pair_b)}
    n_prim_b = len(prim_b_sorted)
    assert len(pair_b) <= 128

    prim_a_bmp = sorted({a for _, a, _ in prim_bmp})
    assert len(prim_a_bmp) <= 512
    a_to_idx = {a: i for i, a in enumerate(prim_a_bmp)}

    prim_stream, prim_rec_cnt = _encode_prim_bmp_stream(prim_bmp, a_to_idx, b_to_idx)
    _decode_prim_bmp_verify(prim_stream, prim_a_bmp, pair_b, prim_bmp)

    pair_b_buf = b"".join(_pack_u24_le(b) for b in pair_b)
    prim_a_buf = b"".join(pack_u16_le(a) for a in prim_a_bmp)
    prim_ast_buf = b"".join(
        _pack_u24_le(cp) + _pack_u24_le(a) + bytes([b_to_idx[b]]) for cp, a, b in prim_astral
    )

    excl_buf = b"".join(
        _pack_u24_le(cp) + _pack_u24_le(a) + bytes([b_to_idx[b]]) for cp, a, b in excl_pairs
    )

    cjk_bmp_lo = bytearray()
    cjk_bmp_p2_idxs: list[int] = []
    for idx, tgt in enumerate(cjk_bmp):
        assert tgt == 0 or tgt <= 0xFFFF or (0x20000 <= tgt <= 0x2FFFF)
        cjk_bmp_lo.extend(pack_u16_le(tgt & 0xFFFF))
        if tgt >= 0x20000:
            cjk_bmp_p2_idxs.append(idx)

    cjk_sup_lo = bytearray()
    cjk_sup_p2 = bytearray(68)
    for idx, tgt in enumerate(cjk_sup):
        assert tgt == 0 or tgt <= 0xFFFF or (0x20000 <= tgt <= 0x2FFFF)
        cjk_sup_lo.extend(pack_u16_le(tgt & 0xFFFF))
        if tgt >= 0x20000:
            cjk_sup_p2[idx >> 3] |= 1 << (idx & 7)

    other_sing_buf = b"".join(_pack_u24_le(cp) + _pack_u24_le(tgt) for cp, tgt in other_sing)

    cjk_bmp_p2_cond = " || ".join(f"idx == {i}u64" for i in cjk_bmp_p2_idxs)
    maybe_extra_cond = " || ".join(f"cp == 0x{cp:05X}u32" for cp in qc_maybe_extra)

    lines = [
        f"/// @generated by tools/cldrgen from Unicode {text_ir['unicode_version']} UCD. DO NOT EDIT.",
        f"/// Tree-shakeable Unicode {text_ir['unicode_version']} NFC tables: {len(prim_bmp)} BMP ({prim_rec_cnt} folded recs) + {len(prim_astral)} astral",
        f"/// primary composites, {len(excl_pairs)} excluded pairs, {len(other_sing)} + 1,002 CJK singletons (algorithmic Hangul).",
        "namespace i18n",
        "",
        f"priv const NFC_PAIR_B: [u8; {len(pair_b_buf)}] = {format_blood_bytes_literal(pair_b_buf)}",
        f"priv const NFC_PRIM_A_BMP: [u8; {len(prim_a_buf)}] = {format_blood_bytes_literal(prim_a_buf)}",
        f"priv const NFC_PRIM_BMP_STREAM: [u8; {len(prim_stream)}] = {format_blood_bytes_literal(prim_stream)}",
        f"priv const NFC_PRIM_ASTRAL: [u8; {len(prim_ast_buf)}] = {format_blood_bytes_literal(prim_ast_buf)}",
        f"priv const NFC_EXCL_PAIRS: [u8; {len(excl_buf)}] = {format_blood_bytes_literal(excl_buf)}",
        f"priv const NFC_CJK_BMP_LO: [u8; {len(cjk_bmp_lo)}] = {format_blood_bytes_literal(bytes(cjk_bmp_lo))}",
        f"priv const NFC_CJK_SUP_LO: [u8; {len(cjk_sup_lo)}] = {format_blood_bytes_literal(bytes(cjk_sup_lo))}",
        f"priv const NFC_CJK_SUP_P2: [u8; {len(cjk_sup_p2)}] = {format_blood_bytes_literal(bytes(cjk_sup_p2))}",
        f"priv const NFC_OTHER_SING: [u8; {len(other_sing_buf)}] = {format_blood_bytes_literal(other_sing_buf)}",
        "",
        "priv fn nfc_bsearch_u24(tbl: [u8], stride: u64, count: u64, key: u32) -> i64 {",
        "    let lo = 0u64; let hi = count",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let cur = read_u24_le(tbl, mid * stride)",
        "        if cur == key { return mid.to_i64() }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    -1i64",
        "}",
        "",
        "priv fn nfc_read_pair7(tbl: [u8], idx: i64) -> (u32, u32) {",
        "    if idx < 0i64 { return (0u32, 0u32) }",
        "    let off = idx.to_u64() * 7u64",
        "    (read_u24_le(tbl, off + 3u64), read_u24_le(NFC_PAIR_B, tbl[off + 6u64].to_u64() * 3u64))",
        "}",
        "",
        "priv fn nfc_prim_b_index(b: u32) -> i64 {",
        "    if b < 0x0300u32 { return -1i64 }",
        f"    nfc_bsearch_u24(NFC_PAIR_B, 3u64, {n_prim_b}u64, b)",
        "}",
        "",
        "priv fn nfc_lookup_singleton(cp: u32) -> u32 {",
        "    if cp >= 0xF900u32 && cp <= 0xFAFFu32 {",
        "        let idx = (cp - 0xF900u32).to_u64()",
        "        let lo = read_u16_le(NFC_CJK_BMP_LO, idx * 2u64).to_u32()",
        "        if lo == 0u32 { return 0u32 }",
        f"        return if {cjk_bmp_p2_cond} {{ lo | 0x20000u32 }} else {{ lo }}",
        "    }",
        "    if cp >= 0x2F800u32 && cp <= 0x2FA1Fu32 {",
        "        let idx = (cp - 0x2F800u32).to_u64()",
        "        let lo = read_u16_le(NFC_CJK_SUP_LO, idx * 2u64).to_u32()",
        "        if lo == 0u32 { return 0u32 }",
        "        let p2 = (NFC_CJK_SUP_P2[idx >> 3u64] & (1u8 << (idx & 7u64).to_u8())) != 0u8",
        "        return if p2 { lo | 0x20000u32 } else { lo }",
        "    }",
        "    if cp < 0x0340u32 { return 0u32 }",
        f"    let idx = nfc_bsearch_u24(NFC_OTHER_SING, 6u64, {len(other_sing)}u64, cp)",
        "    if idx >= 0i64 { read_u24_le(NFC_OTHER_SING, idx.to_u64() * 6u64 + 3u64) } else { 0u32 }",
        "}",
        "",
        "/// Unified BMP primary composite stream scan: `want_cp != 0` decomposes `cp -> (a, b)`;",
        "/// `want_cp == 0` composes `(want_a, want_bi) -> (cp, 0)`.",
        "priv fn nfc_prim_bmp_scan(want_cp: u32, want_a: u32, want_bi: u16) -> (u32, u32) {",
        "    let pos = 0u64; let cur_cp = 0u32",
        f"    while pos < {len(prim_stream)}u64 {{",
        "        let hdr = NFC_PRIM_BMP_STREAM[pos]; pos = pos + 1u64",
        "        let mode = hdr >> 6u8; let d = hdr & 0x3Fu8",
        "        if d < 63u8 { cur_cp = cur_cp + d.to_u32() } else { cur_cp = read_u16_le(NFC_PRIM_BMP_STREAM, pos).to_u32(); pos = pos + 2u64 }",
        "        let packed = read_u16_le(NFC_PRIM_BMP_STREAM, pos); pos = pos + 2u64",
        "        let bi = (packed >> 9u16) & 0x7Fu16",
        "        let a0 = read_u16_le(NFC_PRIM_A_BMP, (packed & 0x1FFu16).to_u64() * 2u64).to_u32()",
        "        let step_a = if mode == 1u8 { 1u32 } else { 0x20u32 }",
        "        if want_cp != 0u32 {",
        "            if cur_cp == want_cp { return (a0, read_u24_le(NFC_PAIR_B, bi.to_u64() * 3u64)) }",
        "            if mode != 0u8 && cur_cp + 1u32 == want_cp { return (a0 + step_a, read_u24_le(NFC_PAIR_B, bi.to_u64() * 3u64)) }",
        "            if cur_cp > want_cp { return (0u32, 0u32) }",
        "        } else if bi == want_bi {",
        "            if a0 == want_a { return (cur_cp, 0u32) }",
        "            if mode != 0u8 && a0 + step_a == want_a { return (cur_cp + 1u32, 0u32) }",
        "        }",
        "        if mode != 0u8 { cur_cp = cur_cp + 1u32 }",
        "    }",
        "    (0u32, 0u32)",
        "}",
        "",
        "/// Returns Unicode 18.0.0 `NFC_QC` property: `0` = Yes, `1` = No, `2` = Maybe.",
        "priv fn unicode_nfc_qc(cp: u32) -> u8 {",
        "    if cp < 0x0300u32 { return 0u8 }",
        "    if (cp >= 0x1161u32 && cp <= 0x1175u32) || (cp >= 0x11A8u32 && cp <= 0x11C2u32) { return 2u8 }",
        f"    if {maybe_extra_cond} {{ return 2u8 }}",
        "    if nfc_prim_b_index(cp) >= 0i64 { return 2u8 }",
        f"    if nfc_lookup_singleton(cp) != 0u32 || (cp >= 0x0344u32 && nfc_bsearch_u24(NFC_EXCL_PAIRS, 7u64, {len(excl_pairs)}u64, cp) >= 0i64) {{ return 1u8 }}",
        "    0u8",
        "}",
        "",
        "/// Single-step non-Hangul canonical decomposition: `(0, 0)` none, `(a, 0)` singleton, `(a, b)` pair.",
        "priv fn unicode_canon_decomp_step(cp: u32) -> (u32, u32) {",
        "    if cp < 0x00C0u32 { return (0u32, 0u32) }",
        "    let sing = nfc_lookup_singleton(cp)",
        "    if sing != 0u32 { return (sing, 0u32) }",
        "    if cp >= 0x0344u32 {",
        f"        let ex = nfc_read_pair7(NFC_EXCL_PAIRS, nfc_bsearch_u24(NFC_EXCL_PAIRS, 7u64, {len(excl_pairs)}u64, cp))",
        "        if ex.0 != 0u32 { return ex }",
        "    }",
        "    if cp <= 0xFFFFu32 { return nfc_prim_bmp_scan(cp, 0u32, 0u16) }",
        f"    nfc_read_pair7(NFC_PRIM_ASTRAL, nfc_bsearch_u24(NFC_PRIM_ASTRAL, 7u64, {len(prim_astral)}u64, cp))",
        "}",
        "",
        "/// Primary canonical composition `(a, b) -> cp` (algorithmic Hangul + Unicode 18.0.0 primary composites).",
        "priv fn unicode_canon_compose(a: u32, b: u32) -> u32 {",
        "    if a >= 0x1100u32 && a <= 0x1112u32 && b >= 0x1161u32 && b <= 0x1175u32 {",
        "        return 0xAC00u32 + (a - 0x1100u32) * 588u32 + (b - 0x1161u32) * 28u32",
        "    }",
        "    if a >= 0xAC00u32 && a <= 0xD7A3u32 && ((a - 0xAC00u32) % 28u32) == 0u32 && b >= 0x11A8u32 && b <= 0x11C2u32 {",
        "        return a + (b - 0x11A7u32)",
        "    }",
        "    let bi = nfc_prim_b_index(b)",
        "    if bi < 0i64 { return 0u32 }",
        "    if a <= 0xFFFFu32 && b <= 0xFFFFu32 {",
        "        let hit = nfc_prim_bmp_scan(0u32, a, bi.to_u16()).0",
        "        if hit != 0u32 { return hit }",
        "    }",
        "    let bi_u8 = bi.to_u8()",
        f"    let i = 0u64; while i < {len(prim_astral)}u64 {{",
        "        let off = i * 7u64",
        "        if NFC_PRIM_ASTRAL[off + 6u64] == bi_u8 && read_u24_le(NFC_PRIM_ASTRAL, off + 3u64) == a {",
        "            return read_u24_le(NFC_PRIM_ASTRAL, off)",
        "        }",
        "        i = i + 1u64",
        "    }",
        "    0u32",
        "}",
        "",
    ]
    return "\n".join(lines)
