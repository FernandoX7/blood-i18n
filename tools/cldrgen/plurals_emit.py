"""Bytecode VM compiler and Blood emitter for CLDR v48 cardinal, ordinal, and plural-range rules."""

from __future__ import annotations

from decimal import Decimal
import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    PLURAL_CAT_TO_ID,
    PLURAL_CATS,
    format_blood_bytes_literal,
    pack_lang3_u32,
    pack_lang_u64,
)
from plurals_compile import _parse_sample_operands, eval_dnf_py, parse_condition

_VAR_TO_ID = {"i": 0, "n": 1, "v": 2, "f": 3, "t": 4, "c": 5, "e": 5}
_MOD_TO_ID = {None: 0, 10: 1, 100: 2, 1000: 3, 100000: 4, 1000000: 5}
_ID_TO_MOD = (0, 10, 100, 1000, 100000, 1000000)

_FAST_PLURAL_LANGS = (
    "ar", "de", "en", "es", "fa", "fr", "he", "hi", "it",
    "ja", "ko", "lt", "nl", "pl", "pt", "ru", "sl", "sv", "tr", "uk", "zh",
)
_FAST_CARD_LANGS = (
    "tr", "ja", "en", "hi", "ar", "ru", "es", "fr", "lt", "pl", "sl",
)
_FAST_ORD_LANGS = ("de", "en")


def _cat_variant(cat: str) -> str:
    return "." + cat.capitalize()


def _emit_range_expr(val_expr: str, ranges: list[tuple[int, int]], suffix: str) -> str:
    parts: list[str] = []
    for lo, hi in ranges:
        if lo == hi:
            parts.append(f"{val_expr} == {lo}{suffix}")
        else:
            parts.append(f"({val_expr} >= {lo}{suffix} && {val_expr} <= {hi}{suffix})")
    return parts[0] if len(parts) == 1 else "(" + " || ".join(parts) + ")"


def _emit_rel_blood(var: str, mod_v: int | None, negated: bool, ranges: list[tuple[int, int]], use_mod_vars: bool = False) -> str:
    if var in ("f", "t") and mod_v is None and ranges == [(0, 0)]:
        return "op.f_nonzero" if negated else "!op.f_nonzero"
    if var == "i":
        if mod_v is None:
            pos = f"(!op.i_big && {_emit_range_expr('op.i', ranges, 'u64')})"
        else:
            ve = "m10" if (use_mod_vars and mod_v == 10) else ("m100" if (use_mod_vars and mod_v == 100) else f"(op.i_mod_1m % {mod_v}u64)")
            pos = _emit_range_expr(ve, ranges, "u64")
    elif var == "n":
        if mod_v is None:
            pos = f"(!op.f_nonzero && !op.i_big && {_emit_range_expr('op.i', ranges, 'u64')})"
        else:
            ve = "m10" if (use_mod_vars and mod_v == 10) else ("m100" if (use_mod_vars and mod_v == 100) else f"(op.i_mod_1m % {mod_v}u64)")
            pos = f"(!op.f_nonzero && {_emit_range_expr(ve, ranges, 'u64')})"
    elif var == "v":
        ve = "op.v" if mod_v is None else f"(op.v % {mod_v}u32)"
        pos = _emit_range_expr(ve, ranges, "u32")
    elif var in ("c", "e"):
        ve = "op.c" if mod_v is None else f"(op.c % {mod_v}u32)"
        pos = _emit_range_expr(ve, ranges, "u32")
    elif var == "f":
        if mod_v is None:
            ve = "op.f"
        elif mod_v <= 100:
            ve = f"(op.f_mod_100.to_u64() % {mod_v}u64)"
        else:
            ve = f"(op.f % {mod_v}u64)"
        pos = _emit_range_expr(ve, ranges, "u64")
    else:
        if mod_v is None:
            ve = "op.t"
        elif mod_v <= 100:
            ve = f"(op.t_mod_100.to_u64() % {mod_v}u64)"
        else:
            ve = f"(op.t % {mod_v}u64)"
        pos = _emit_range_expr(ve, ranges, "u64")
    return f"!({pos})" if negated else pos


_ROMANCE_MANY_EXPR = "e = 0 and i != 0 and i % 1000000 = 0 and v = 0 or e != 0..5"


def _emit_dnf_blood(expr: str, use_mod_vars: bool = False) -> str:
    if expr == _ROMANCE_MANY_EXPR:
        return "cldr_is_romance_many(op)"
    dnf = parse_condition(expr)
    or_parts: list[str] = []
    for conj in dnf:
        and_parts = [_emit_rel_blood(v, m, neg, r, use_mod_vars=use_mod_vars) for v, m, neg, r in conj]
        or_parts.append(and_parts[0] if len(and_parts) == 1 else "(" + " && ".join(and_parts) + ")")
    return or_parts[0] if len(or_parts) == 1 else " || ".join(or_parts)


def _emit_fast_rule_arm(idx: int, sig: tuple[tuple[str, str], ...], extra_ids: list[int] | None = None) -> str:
    pat = " | ".join(f"{r}u8" for r in ([idx] + (extra_ids or [])))
    if not sig:
        return f"        {pat} => .Other"
    use_m10 = any("% 10 " in e or "% 10=" in e for _, e in sig)
    use_m100 = any("% 100 " in e or "% 100=" in e for _, e in sig)
    use_mod = use_m10 or use_m100
    pre = ""
    if use_m100 and use_m10:
        pre = "let m100 = op.i_mod_1m % 100u64; let m10 = m100 % 10u64; "
    elif use_m100:
        pre = "let m100 = op.i_mod_1m % 100u64; "
    elif use_m10:
        pre = "let m10 = op.i_mod_1m % 10u64; "
    arms = [f"if {_emit_dnf_blood(expr, use_mod_vars=use_mod)} {{ {_cat_variant(cat)} }}" for cat, expr in sig]
    return f"        {pat} => {{ {pre}{' else '.join(arms)} else {{ .Other }} }}"


def _pack_lang15(code: str) -> int:
    raw = code.encode("ascii")
    assert 2 <= len(raw) <= 3
    c0 = raw[0] - 96
    c1 = raw[1] - 96
    c2 = (raw[2] - 96) if len(raw) == 3 else 0
    assert 1 <= c0 <= 26 and 1 <= c1 <= 26 and 0 <= c2 <= 26
    return (c0 << 10) | (c1 << 5) | c2


def _write_varint(buf: bytearray, val: int) -> None:
    if val < 254:
        buf.append(val)
    elif val <= 0xFFFF:
        buf.append(254)
        buf.extend(val.to_bytes(2, "little"))
    else:
        buf.append(255)
        buf.extend(val.to_bytes(4, "little"))


def _compile_rule_bytecode(sig: tuple[tuple[str, str], ...]) -> bytes:
    buf = bytearray()
    for cat, expr in sig:
        dnf = parse_condition(expr)
        buf.append(PLURAL_CAT_TO_ID[cat])
        assert len(dnf) <= 255
        buf.append(len(dnf))
        for conj in dnf:
            assert len(conj) <= 255
            buf.append(len(conj))
            for var, mod_v, negated, ranges in conj:
                if var in ("f", "t") and mod_v is None and ranges == [(0, 0)]:
                    hdr = 6 | (0x40 if negated else 0)
                    buf.append(hdr)
                    buf.append(0)
                    continue
                vid = _VAR_TO_ID[var]
                mid = _MOD_TO_ID[mod_v]
                is_single = len(ranges) == 1 and ranges[0][0] == ranges[0][1]
                hdr = vid | (mid << 3) | (0x40 if negated else 0) | (0 if is_single else 0x80)
                buf.append(hdr)
                if is_single:
                    _write_varint(buf, ranges[0][0])
                else:
                    assert len(ranges) <= 255
                    buf.append(len(ranges))
                    for lo, hi in ranges:
                        _write_varint(buf, lo)
                        _write_varint(buf, hi)
    buf.append(0xFF)
    return bytes(buf)


def _eval_vm_py(code: bytes, pc: int, ops: tuple[Decimal, int, int, int, int, int, int]) -> str:
    _, i_val, v_val, _, f_val, t_val, c_val = ops
    f_nonzero = f_val != 0
    i_mod_1m = i_val % 1_000_000
    f_mod_100 = f_val % 100
    t_mod_100 = t_val % 100

    def read_vi(p: int) -> tuple[int, int]:
        b = code[p]
        if b < 254:
            return b, p + 1
        if b == 254:
            return int.from_bytes(code[p + 1 : p + 3], "little"), p + 3
        return int.from_bytes(code[p + 1 : p + 5], "little"), p + 5

    while code[pc] != 0xFF:
        cat_id = code[pc]
        n_or = code[pc + 1]
        pc += 2
        clause_ok = False
        for _ in range(n_or):
            n_and = code[pc]
            pc += 1
            conj_ok = True
            for _ in range(n_and):
                hdr = code[pc]
                pc += 1
                vid = hdr & 7
                mid = (hdr >> 3) & 7
                neg = (hdr & 0x40) != 0
                is_list = (hdr & 0x80) != 0
                mod = _ID_TO_MOD[mid]
                ok_type = True
                if vid == 0:
                    val = i_val if mod == 0 else (i_mod_1m % mod)
                elif vid == 1:
                    ok_type = not f_nonzero
                    val = i_val if mod == 0 else (i_mod_1m % mod)
                elif vid == 2:
                    val = v_val if mod == 0 else (v_val % mod)
                elif vid == 3:
                    val = f_val if mod == 0 else ((f_mod_100 % mod) if mod <= 100 else (f_val % mod))
                elif vid == 4:
                    val = t_val if mod == 0 else ((t_mod_100 % mod) if mod <= 100 else (t_val % mod))
                elif vid == 5:
                    val = c_val if mod == 0 else (c_val % mod)
                else:
                    val = 1 if f_nonzero else 0
                if not is_list:
                    target, pc = read_vi(pc)
                    matched = ok_type and val == target
                else:
                    cnt = code[pc]
                    pc += 1
                    matched = False
                    for _ in range(cnt):
                        lo, pc = read_vi(pc)
                        hi, pc = read_vi(pc)
                        if ok_type and lo <= val <= hi:
                            matched = True
                if neg:
                    matched = not matched
                if not matched:
                    conj_ok = False
            if conj_ok:
                clause_ok = True
        if clause_ok:
            return PLURAL_CATS[cat_id]
    return "other"


def _cat_mask(sig: tuple[tuple[str, str], ...]) -> int:
    mask = 1 << 5  # Other is always present
    for cat, _ in sig:
        mask |= 1 << PLURAL_CAT_TO_ID[cat]
    return mask


def render_cldr_plurals_blood(compiled: dict[str, object]) -> str:
    """Emits deduplicated, zero-alloc bytecode VM `data/cldr_plurals.blood` for all CLDR v48 plurals."""
    card_sigs: list[tuple[tuple[str, str], ...]] = compiled["card_sigs"]  # type: ignore[assignment]
    card_map: dict[str, int] = compiled["card_map"]  # type: ignore[assignment]
    ord_sigs: list[tuple[tuple[str, str], ...]] = compiled["ord_sigs"]  # type: ignore[assignment]
    ord_map: dict[str, int] = compiled["ord_map"]  # type: ignore[assignment]
    range_tables: list[tuple[int, ...]] = compiled["range_tables"]  # type: ignore[assignment]
    range_map: dict[str, int] = compiled["range_map"]  # type: ignore[assignment]

    assert len(card_sigs) < 63 and len(ord_sigs) < 32 and len(range_tables) < 15

    base_keys = sorted(
        k for k in (set(card_map) | set(ord_map) | set(range_map)) if "-" not in k
    )
    loc_buf = bytearray()
    for k in base_keys:
        k15 = _pack_lang15(k)
        cid = card_map.get(k, 63)
        oid = ord_map.get(k, 0)
        rid = range_map.get(k, 15)
        word = k15 | (cid << 15) | (oid << 21) | (rid << 26)
        loc_buf.extend(word.to_bytes(4, "little"))

    range_buf = bytearray()
    for cells in range_tables:
        for i in range(0, 36, 2):
            range_buf.append((cells[i] & 0x0F) | ((cells[i + 1] & 0x0F) << 4))

    card_masks = bytes(_cat_mask(sig) for sig in card_sigs)
    ord_masks = bytes(_cat_mask(sig) for sig in ord_sigs)

    vm_code = bytearray()
    vm_offs = bytearray()
    all_sigs = list(card_sigs) + list(ord_sigs)
    rule_offsets: list[int] = []
    for sig in all_sigs:
        off = len(vm_code)
        rule_offsets.append(off)
        vm_offs.extend(off.to_bytes(2, "little"))
        vm_code.extend(_compile_rule_bytecode(sig))

    probe_samples = (
        "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15",
        "19", "20", "21", "22", "23", "24", "25", "40", "71", "72", "80", "91", "92", "99",
        "100", "101", "102", "103", "111", "200", "300", "800", "850", "1000", "10000",
        "100000", "1000000", "0.0", "0.1", "0.5", "1.0", "1.1", "1.5", "2.0", "2.5", "1.2c6", "1c6",
    )
    vm_bytes = bytes(vm_code)
    for ridx, sig in enumerate(all_sigs):
        parsed = [(cat, parse_condition(expr)) for cat, expr in sig]
        for tok in probe_samples:
            ops = _parse_sample_operands(tok)
            want = "other"
            for cat, dnf in parsed:
                if eval_dnf_py(dnf, ops):
                    want = cat
                    break
            got = _eval_vm_py(vm_bytes, rule_offsets[ridx], ops)
            assert got == want, f"plural VM mismatch rule {ridx} sample {tok!r}: {got} != {want}"

    pt_pt_card = card_map["pt-PT"]
    kok_latn_card = card_map["kok-Latn"]
    kok_latn_ord = ord_map["kok-Latn"]
    default_card = card_map["en"]
    card_cnt = len(card_sigs)

    fast_lang_arms = [
        f"0x{pack_lang3_u32(k):06X}u32 => return ({card_map.get(k, 63)}u8, {ord_map.get(k, 0)}u8, {range_map.get(k, 15)}u8)"
        for k in _FAST_PLURAL_LANGS
    ]
    fast_card_ids = sorted({card_map[k] for k in _FAST_CARD_LANGS})
    fast_ord_ids = sorted({ord_map.get(k, 0) for k in _FAST_ORD_LANGS})

    lines: list[str] = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Hybrid O(1) hot-path + bytecode VM CLDR v48 cardinal ({len(card_map)} locales -> {card_cnt} rules),",
        f"/// ordinal ({len(ord_map)} locales -> {len(ord_sigs)} rules), and plural range",
        f"/// ({len(range_map)} locales -> {len(range_tables)} tables) evaluators (zero heap allocs).",
        "namespace i18n",
        "",
        f"priv const CLDR_PLURAL_LOCALE_COUNT: u64 = {len(base_keys)}u64",
        f"priv const CLDR_PLURAL_LOCALES: [u8; {len(loc_buf)}] = {format_blood_bytes_literal(bytes(loc_buf))}",
        f"priv const CLDR_PLURAL_RANGES: [u8; {len(range_buf)}] = {format_blood_bytes_literal(bytes(range_buf))}",
        f"priv const CLDR_CARDINAL_MASKS: [u8; {len(card_masks)}] = {format_blood_bytes_literal(card_masks)}",
        f"priv const CLDR_ORDINAL_MASKS: [u8; {len(ord_masks)}] = {format_blood_bytes_literal(ord_masks)}",
        f"priv const CLDR_PLURAL_RULE_OFFS: [u8; {len(vm_offs)}] = {format_blood_bytes_literal(bytes(vm_offs))}",
        f"priv const CLDR_PLURAL_RULES: [u8; {len(vm_bytes)}] = {format_blood_bytes_literal(vm_bytes)}",
        "",
        "priv fn cldr_plural_lookup(lang: Language) -> (u8, u8, u8) {",
        "    let .Some(k24) = lang_to_key24(lang) else { return (63u8, 0u8, 15u8) }",
        "    match k24 {",
        *["        " + ", ".join(fast_lang_arms[i : i + 2]) for i in range(0, len(fast_lang_arms), 2)],
        "        _ => ()",
        "    }",
        "    let .Some(key15) = lang_to_key15(lang) else { return (63u8, 0u8, 15u8) }",
        "    let target = key15.to_u32()",
        "    let lo = 0u64",
        "    let hi = CLDR_PLURAL_LOCALE_COUNT",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let w = read_u32_le(CLDR_PLURAL_LOCALES, mid * 4u64)",
        "        let cur = w & 0x7FFFu32",
        "        if cur == target {",
        "            return (((w >> 15u32) & 0x3Fu32).to_u8(), ((w >> 21u32) & 0x1Fu32).to_u8(), ((w >> 26u32) & 0x0Fu32).to_u8())",
        "        }",
        "        if cur < target { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (63u8, 0u8, 15u8)",
        "}",
        "",
        "priv fn cldr_cardinal_rule_id(locale: Locale) -> u8 {",
        f"    if locale.language == LANG_PT && locale.r#region == .Some(REG_PT) {{ return {pt_pt_card}u8 }}",
        f"    if locale.language.raw == 0x{pack_lang_u64('kok'):016X}u64 && locale.script == .Some(SCR_LATN) {{ return {kok_latn_card}u8 }}",
        "    let id = cldr_plural_lookup(locale.language).0",
        f"    if id == 63u8 {{ {default_card}u8 }} else {{ id }}",
        "}",
        "",
        "priv fn cldr_ordinal_rule_id(locale: Locale) -> u8 {",
        f"    if locale.language.raw == 0x{pack_lang_u64('kok'):016X}u64 && locale.script == .Some(SCR_LATN) {{ return {kok_latn_ord}u8 }}",
        "    cldr_plural_lookup(locale.language).1",
        "}",
        "",
        "priv fn cldr_plural_range_id(locale: Locale) -> u8 {",
        "    let id = cldr_plural_lookup(locale.language).2",
        "    if id == 15u8 { 0xFFu8 } else { id }",
        "}",
        "",
        "priv fn cldr_eval_plural_range_by_id(range_id: u8, start: PluralCategory, end: PluralCategory) -> PluralCategory {",
        f"    if range_id.to_u64() >= {len(range_tables)}u64 {{ return end }}",
        "    let s = plural_category_index(start)",
        "    let e = plural_category_index(end)",
        "    let cell = s * 6u64 + e",
        "    let byte_val = CLDR_PLURAL_RANGES[range_id.to_u64() * 18u64 + (cell / 2u64)]",
        "    let nib = if (cell & 1u64) == 0u64 { byte_val & 0x0Fu8 } else { (byte_val >> 4u8) & 0x0Fu8 }",
        "    plural_category_from_u8(nib)",
        "}",
        "",
        "priv fn plural_category_index(c: PluralCategory) -> u64 {",
        "    match c { .Zero => 0u64, .One => 1u64, .Two => 2u64, .Few => 3u64, .Many => 4u64, .Other => 5u64 }",
        "}",
        "",
        "priv fn plural_category_from_u8(v: u8) -> PluralCategory {",
        "    match v { 0u8 => .Zero, 1u8 => .One, 2u8 => .Two, 3u8 => .Few, 4u8 => .Many, _ => .Other }",
        "}",
        "",
        "priv fn cldr_required_mask(locale: Locale, ordinal: bool) -> u8 {",
        "    if ordinal {",
        "        let id = cldr_ordinal_rule_id(locale).to_u64()",
        f"        if id < {len(ord_masks)}u64 {{ CLDR_ORDINAL_MASKS[id] }} else {{ 32u8 }}",
        "    } else {",
        "        let id = cldr_cardinal_rule_id(locale).to_u64()",
        f"        if id < {len(card_masks)}u64 {{ CLDR_CARDINAL_MASKS[id] }} else {{ 34u8 }}",
        "    }",
        "}",
        "",
        "priv fn cldr_plural_read_vi(mut pc: u64) -> u64 {",
        "    let b = CLDR_PLURAL_RULES[pc]",
        "    if b < 254u8 { pc = pc + 1u64; return b.to_u64() }",
        "    if b == 254u8 { let v = read_u16_le(CLDR_PLURAL_RULES, pc + 1u64).to_u64(); pc = pc + 3u64; return v }",
        "    let v = read_u32_le(CLDR_PLURAL_RULES, pc + 1u64).to_u64()",
        "    pc = pc + 5u64",
        "    v",
        "}",
        "",
        "priv fn cldr_plural_eval_vm(rule_idx: u64, op: PluralOperands) -> PluralCategory {",
        "    let pc = read_u16_le(CLDR_PLURAL_RULE_OFFS, rule_idx * 2u64).to_u64()",
        "    while CLDR_PLURAL_RULES[pc] != 0xFFu8 {",
        "        let cat = CLDR_PLURAL_RULES[pc]",
        "        let n_or = CLDR_PLURAL_RULES[pc + 1u64].to_u64(); pc = pc + 2u64",
        "        let clause_ok = false; let oi = 0u64",
        "        while oi < n_or {",
        "            let n_and = CLDR_PLURAL_RULES[pc].to_u64(); pc = pc + 1u64",
        "            let conj_ok = true; let ai = 0u64",
        "            while ai < n_and {",
        "                let hdr = CLDR_PLURAL_RULES[pc]; pc = pc + 1u64",
        "                let vid = hdr & 7u8; let mid = (hdr >> 3u8) & 7u8",
        "                let neg = (hdr & 0x40u8) != 0u8; let is_list = (hdr & 0x80u8) != 0u8",
        "                let mod_v: u64 = match mid { 1u8 => 10u64, 2u8 => 100u64, 3u8 => 1000u64, 4u8 => 100000u64, 5u8 => 1000000u64, _ => 0u64 }",
        "                let ok_type = true",
        "                let val: u64 = match vid {",
        "                    0u8 => if mod_v == 0u64 { ok_type = !op.i_big; op.i } else { op.i_mod_1m % mod_v }",
        "                    1u8 => if mod_v == 0u64 { ok_type = !op.f_nonzero && !op.i_big; op.i } else { ok_type = !op.f_nonzero; op.i_mod_1m % mod_v }",
        "                    2u8 => if mod_v == 0u64 { op.v.to_u64() } else { op.v.to_u64() % mod_v }",
        "                    3u8 => if mod_v == 0u64 { op.f } else if mod_v <= 100u64 { op.f_mod_100.to_u64() % mod_v } else { op.f % mod_v }",
        "                    4u8 => if mod_v == 0u64 { op.t } else if mod_v <= 100u64 { op.t_mod_100.to_u64() % mod_v } else { op.t % mod_v }",
        "                    5u8 => if mod_v == 0u64 { op.c.to_u64() } else { op.c.to_u64() % mod_v }",
        "                    _ => if op.f_nonzero { 1u64 } else { 0u64 }",
        "                }",
        "                let matched = false",
        "                if !is_list {",
        "                    let target = cldr_plural_read_vi(mut pc)",
        "                    matched = ok_type && val == target",
        "                } else {",
        "                    let cnt = CLDR_PLURAL_RULES[pc].to_u64()",
        "                    pc = pc + 1u64",
        "                    let ri = 0u64",
        "                    while ri < cnt {",
        "                        let lo = cldr_plural_read_vi(mut pc)",
        "                        let hi = cldr_plural_read_vi(mut pc)",
        "                        if ok_type && val >= lo && val <= hi { matched = true }",
        "                        ri = ri + 1u64",
        "                    }",
        "                }",
        "                if neg { matched = !matched }",
        "                if !matched { conj_ok = false }",
        "                ai = ai + 1u64",
        "            }",
        "            if conj_ok { clause_ok = true }",
        "            oi = oi + 1u64",
        "        }",
        "        if clause_ok { return plural_category_from_u8(cat) }",
        "    }",
        "    .Other",
        "}",
        "",
        "priv fn cldr_is_romance_many(op: PluralOperands) -> bool {",
        "    (op.c == 0u32 && (op.i_big || op.i != 0u64) && (op.i_mod_1m % 1000000u64) == 0u64 && op.v == 0u32) || op.c > 5u32",
        "}",
        "",
        "priv fn cldr_eval_cardinal_rule(rule_id: u8, op: PluralOperands) -> PluralCategory {",
        "    match rule_id {",
        *[
            _emit_fast_rule_arm(rid, card_sigs[rid], [card_map["pt"]] if rid == card_map["fr"] else None)
            for rid in fast_card_ids
        ],
        "        _ => {",
        f"            if rule_id.to_u64() >= {card_cnt}u64 {{ return if !op.i_big && op.i == 1u64 && op.v == 0u32 {{ .One }} else {{ .Other }} }}",
        "            cldr_plural_eval_vm(rule_id.to_u64(), op)",
        "        }",
        "    }",
        "}",
        "",
        "priv fn cldr_eval_ordinal_rule(rule_id: u8, op: PluralOperands) -> PluralCategory {",
        "    match rule_id {",
        *[_emit_fast_rule_arm(rid, ord_sigs[rid]) for rid in fast_ord_ids],
        "        _ => {",
        f"            if rule_id.to_u64() >= {len(ord_sigs)}u64 {{ return .Other }}",
        f"            cldr_plural_eval_vm({card_cnt}u64 + rule_id.to_u64(), op)",
        "        }",
        "    }",
        "}",
        "",
    ]
    return "\n".join(lines)
