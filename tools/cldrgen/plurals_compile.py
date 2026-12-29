"""CLDR v48 LDML Part 3 plural rule parser, self-verifier, and Blood table compiler."""

from __future__ import annotations

from decimal import Decimal
import re
import sys

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_VERSION,
    PLURAL_CAT_TO_ID,
    PLURAL_CATS,
    format_blood_bytes_literal,
    pack_lang_u64,
    pack_qual_u32,
)

# Canonical evaluation order (zero -> one -> two -> few -> many -> other).
EVAL_CATS = ("zero", "one", "two", "few", "many")

_REL_RE = re.compile(
    r"^\s*([nivwftce])\s*(?:%\s*(\d+)\s*)?(=|!=)\s*([0-9.,]+)\s*$"
)


def strip_samples(rule_str: str) -> str:
    return rule_str.split("@", 1)[0].strip()


def parse_condition(expr: str) -> list[list[tuple[str, int | None, bool, list[tuple[int, int]]]]]:
    """Parses LDML plural condition into DNF: list of OR-clauses, each a list of AND-relations."""
    expr = expr.strip()
    if not expr:
        return []
    dnf: list[list[tuple[str, int | None, bool, list[tuple[int, int]]]]] = []
    for or_part in expr.split(" or "):
        conj: list[tuple[str, int | None, bool, list[tuple[int, int]]]] = []
        for and_part in or_part.split(" and "):
            m = _REL_RE.match(and_part)
            if not m:
                raise ValueError(f"unsupported LDML plural relation: {and_part!r}")
            var, mod_s, op_s, ranges_s = m.groups()
            mod_v = int(mod_s) if mod_s is not None else None
            negated = op_s == "!="
            ranges: list[tuple[int, int]] = []
            for item in ranges_s.split(","):
                if ".." in item:
                    lo_s, hi_s = item.split("..", 1)
                    ranges.append((int(lo_s), int(hi_s)))
                else:
                    v = int(item)
                    ranges.append((v, v))
            conj.append((var, mod_v, negated, ranges))
        dnf.append(conj)
    return dnf


def _parse_sample_operands(sample: str) -> tuple[Decimal, int, int, int, int, int, int]:
    """Computes exact LDML Part 3 (n, i, v, w, f, t, c) from a CLDR sample token like '1.2c6'."""
    s = sample.strip()
    c = 0
    if "c" in s:
        s, exp_s = s.split("c", 1)
        c = int(exp_s)
    elif "e" in s:
        s, exp_s = s.split("e", 1)
        c = int(exp_s)
    if "." in s:
        int_s, frac_s = s.split(".", 1)
    else:
        int_s, frac_s = s, ""
    if c > 0:
        shift = min(c, len(frac_s))
        int_s = int_s + frac_s[:shift] + ("0" * (c - shift))
        frac_s = frac_s[shift:]
    i_val = int(int_s) if int_s else 0
    v_val = len(frac_s)
    f_val = int(frac_s) if frac_s else 0
    t_str = frac_s.rstrip("0")
    w_val = len(t_str)
    t_val = int(t_str) if t_str else 0
    n_val = Decimal(f"{int_s}.{frac_s}") if frac_s else Decimal(i_val)
    return n_val, i_val, v_val, w_val, f_val, t_val, c


def eval_dnf_py(
    dnf: list[list[tuple[str, int | None, bool, list[tuple[int, int]]]]],
    operands: tuple[Decimal, int, int, int, int, int, int],
) -> bool:
    n_val, i_val, v_val, w_val, f_val, t_val, c_val = operands
    var_map: dict[str, Decimal | int] = {
        "n": n_val, "i": i_val, "v": v_val, "w": w_val,
        "f": f_val, "t": t_val, "c": c_val, "e": c_val,
    }
    for conj in dnf:
        all_ok = True
        for var, mod_v, negated, ranges in conj:
            val = var_map[var]
            if isinstance(val, Decimal):
                is_int = val == int(val)
                if not is_int:
                    matched = False
                else:
                    iv = int(val)
                    if mod_v is not None:
                        iv = iv % mod_v
                    matched = any(lo <= iv <= hi for lo, hi in ranges)
            else:
                iv = val % mod_v if mod_v is not None else val
                matched = any(lo <= iv <= hi for lo, hi in ranges)
            if negated:
                matched = not matched
            if not matched:
                all_ok = False
                break
        if all_ok:
            return True
    return False


def extract_sample_tokens(rule_str: str) -> list[str]:
    """Extracts concrete sample numeric tokens from CLDR @integer / @decimal annotations."""
    if "@" not in rule_str:
        return []
    tokens: list[str] = []
    tail = rule_str.split("@", 1)[1]
    for section in re.split(r"@(?:integer|decimal)\s+", "@" + tail):
        for raw in section.split(","):
            tok = raw.strip().lstrip("@integer").lstrip("@decimal").strip()
            if not tok or tok in ("…", "..."):
                continue
            if "~" in tok:
                lo_s, hi_s = tok.split("~", 1)
                tokens.append(lo_s.strip())
                tokens.append(hi_s.strip())
            else:
                tokens.append(tok)
    out: list[str] = []
    for t in tokens:
        t = t.replace("…", "").strip()
        if re.fullmatch(r"\d+(?:\.\d+)?(?:[ce]\d+)?", t):
            out.append(t)
    return out


def verify_rules_against_cldr_samples(
    rules_by_locale: dict[str, dict[str, str]], kind: str
) -> int:
    """Self-checks our LDML parser & evaluator against every CLDR @integer/@decimal sample."""
    checked = 0
    for loc, rules in sorted(rules_by_locale.items()):
        parsed = {
            cat: parse_condition(strip_samples(rules[f"pluralRule-count-{cat}"]))
            for cat in EVAL_CATS
            if f"pluralRule-count-{cat}" in rules
        }
        for full_key, rule_str in sorted(rules.items()):
            expected_cat = full_key.replace("pluralRule-count-", "")
            for tok in extract_sample_tokens(rule_str):
                ops = _parse_sample_operands(tok)
                got = "other"
                for cat in EVAL_CATS:
                    if cat in parsed and eval_dnf_py(parsed[cat], ops):
                        got = cat
                        break
                if got != expected_cat:
                    raise ValueError(
                        f"CLDR {kind} self-check failed for {loc} sample {tok!r}: "
                        f"expected {expected_cat}, got {got}"
                    )
                checked += 1
    return checked


def compile_plural_tables(
    cardinals: dict[str, dict[str, str]],
    ordinals: dict[str, dict[str, str]],
    plural_ranges: dict[str, dict[str, str]],
) -> dict[str, object]:
    """Deduplicates all 224 cardinal, 108 ordinal, and 91 plural range rule sets."""
    def dedup_rules(src: dict[str, dict[str, str]]) -> tuple[list[tuple[tuple[str, str], ...]], dict[str, int]]:
        sig_to_locs: dict[tuple[tuple[str, str], ...], list[str]] = {}
        for loc, rules in sorted(src.items()):
            sig = tuple(
                (cat, strip_samples(rules[f"pluralRule-count-{cat}"]))
                for cat in EVAL_CATS
                if f"pluralRule-count-{cat}" in rules
            )
            sig_to_locs.setdefault(sig, []).append(loc)
        ordered = sorted(sig_to_locs.items(), key=lambda kv: (-len(kv[1]), kv[1][0]))
        sigs = [sig for sig, _ in ordered]
        loc_map: dict[str, int] = {}
        for idx, (_, locs) in enumerate(ordered):
            for loc in locs:
                loc_map[loc] = idx
        return sigs, loc_map

    card_sigs, card_map = dedup_rules(cardinals)
    ord_sigs, ord_map = dedup_rules(ordinals)

    # Deduplicate plural range tables (6x6 -> 36 entries, default = end category).
    range_sig_to_locs: dict[tuple[int, ...], list[str]] = {}
    for loc, rmap in sorted(plural_ranges.items()):
        cells: list[int] = []
        for s_idx, s_name in enumerate(PLURAL_CATS):
            for e_idx, e_name in enumerate(PLURAL_CATS):
                key = f"pluralRange-start-{s_name}-end-{e_name}"
                res_name = rmap.get(key, e_name)
                cells.append(PLURAL_CAT_TO_ID[res_name])
        sig = tuple(cells)
        range_sig_to_locs.setdefault(sig, []).append(loc)
    ordered_ranges = sorted(range_sig_to_locs.items(), key=lambda kv: (-len(kv[1]), kv[1][0]))
    range_tables = [sig for sig, _ in ordered_ranges]
    range_map: dict[str, int] = {}
    for idx, (_, locs) in enumerate(ordered_ranges):
        for loc in locs:
            range_map[loc] = idx

    return {
        "card_sigs": card_sigs,
        "card_map": card_map,
        "ord_sigs": ord_sigs,
        "ord_map": ord_map,
        "range_tables": range_tables,
        "range_map": range_map,
    }


def _emit_range_check(var_expr: str, ranges: list[tuple[int, int]], suffix: str) -> str:
    parts: list[str] = []
    for lo, hi in ranges:
        if lo == hi:
            parts.append(f"{var_expr} == {lo}{suffix}")
        else:
            parts.append(f"({var_expr} >= {lo}{suffix} && {var_expr} <= {hi}{suffix})")
    return "(" + " || ".join(parts) + ")" if len(parts) > 1 else parts[0]


def _emit_rel_blood(var: str, mod_v: int | None, negated: bool, ranges: list[tuple[int, int]]) -> str:
    if var in ("c", "e"):
        if mod_v is not None:
            lhs = f"(op.c % {mod_v}u32)"
        else:
            lhs = "op.c"
        cond = _emit_range_check(lhs, ranges, "u32")
        return f"!({cond})" if negated else cond
    if var in ("v", "w"):
        lhs = f"(op.{var} % {mod_v}u32)" if mod_v is not None else f"op.{var}"
        cond = _emit_range_check(lhs, ranges, "u32")
        return f"!({cond})" if negated else cond
    if var == "i":
        if mod_v is not None:
            lhs = f"(op.i_mod_1m % {mod_v}u64)" if 1_000_000 % mod_v == 0 else f"(op.i % {mod_v}u64)"
            cond = _emit_range_check(lhs, ranges, "u64")
            return f"!({cond})" if negated else cond
        cond = _emit_range_check("op.i", ranges, "u64")
        if negated:
            return f"(op.i_big || !({cond}))"
        return f"(!op.i_big && {cond})"
    if var == "n":
        if mod_v is not None:
            lhs = f"(op.i_mod_1m % {mod_v}u64)" if 1_000_000 % mod_v == 0 else f"(op.i % {mod_v}u64)"
            cond = _emit_range_check(lhs, ranges, "u64")
            if negated:
                return f"(op.f_nonzero || !({cond}))"
            return f"(!op.f_nonzero && {cond})"
        cond = _emit_range_check("op.i", ranges, "u64")
        if negated:
            return f"(op.f_nonzero || op.i_big || !({cond}))"
        return f"(!op.f_nonzero && !op.i_big && {cond})"
    if var in ("f", "t"):
        if mod_v is not None and 100 % mod_v == 0:
            lhs = f"(op.{var}_mod_100.to_u64() % {mod_v}u64)"
            cond = _emit_range_check(lhs, ranges, "u64")
            return f"!({cond})" if negated else cond
        if ranges == [(0, 0)]:
            base = "!op.f_nonzero"
            return "op.f_nonzero" if negated else base
        lhs = f"op.{var}" if mod_v is None else f"(op.{var} % {mod_v}u64)"
        cond = _emit_range_check(lhs, ranges, "u64")
        return f"!({cond})" if negated else cond
    raise ValueError(f"unsupported var: {var}")


def _emit_dnf_blood(expr: str) -> str:
    dnf = parse_condition(expr)
    or_parts: list[str] = []
    for conj in dnf:
        and_parts = [_emit_rel_blood(v, m, neg, r) for v, m, neg, r in conj]
        joined = " && ".join(and_parts)
        or_parts.append(f"({joined})" if len(and_parts) > 1 else joined)
    return " || ".join(or_parts)


def _cat_mask(sig: tuple[tuple[str, str], ...]) -> int:
    mask = 1 << 5  # Other is always present
    for cat, _ in sig:
        mask |= 1 << PLURAL_CAT_TO_ID[cat]
    return mask


def _cat_variant(cat: str) -> str:
    return "." + cat.capitalize()


def render_cldr_plurals_blood(compiled: dict[str, object]) -> str:
    """Emits deduplicated, zero-alloc `data/cldr_plurals.blood` covering all CLDR v48 plurals."""
    card_sigs: list[tuple[tuple[str, str], ...]] = compiled["card_sigs"]  # type: ignore[assignment]
    card_map: dict[str, int] = compiled["card_map"]  # type: ignore[assignment]
    ord_sigs: list[tuple[tuple[str, str], ...]] = compiled["ord_sigs"]  # type: ignore[assignment]
    ord_map: dict[str, int] = compiled["ord_map"]  # type: ignore[assignment]
    range_tables: list[tuple[int, ...]] = compiled["range_tables"]  # type: ignore[assignment]
    range_map: dict[str, int] = compiled["range_map"]  # type: ignore[assignment]

    # Pack all base (non-hyphenated) locales sorted by 3-byte ASCII key:
    # 6 bytes/record: [b0, b1, b2, card_id, ord_id, range_id]
    base_keys = sorted(
        k for k in (set(card_map) | set(ord_map) | set(range_map)) if "-" not in k
    )
    loc_buf = bytearray()
    for k in base_keys:
        raw = k.encode("ascii")
        assert 2 <= len(raw) <= 3, f"unexpected plural base key {k!r}"
        b0, b1, b2 = raw[0], raw[1], (raw[2] if len(raw) == 3 else 0)
        loc_buf.extend([
            b0, b1, b2,
            card_map.get(k, 0xFF),
            ord_map.get(k, 0x00),
            range_map.get(k, 0xFF),
        ])

    # Nibble-pack 19 range tables (36 cells -> 18 bytes each).
    range_buf = bytearray()
    for cells in range_tables:
        for i in range(0, 36, 2):
            range_buf.append((cells[i] & 0x0F) | ((cells[i + 1] & 0x0F) << 4))

    card_masks = bytes(_cat_mask(sig) for sig in card_sigs)
    ord_masks = bytes(_cat_mask(sig) for sig in ord_sigs)

    pt_pt_card = card_map["pt-PT"]
    kok_latn_card = card_map["kok-Latn"]
    kok_latn_ord = ord_map["kok-Latn"]
    default_card = card_map["en"]

    fast_plural_langs = (
        "en", "es", "fr", "de", "ja", "zh", "ko", "pt", "it", "nl",
        "pl", "ru", "uk", "cs", "sk", "sl", "lt", "lv", "ar", "he",
        "fa", "ur", "hi", "bn", "tr", "id", "vi", "th", "sv", "da",
        "nb", "fi", "el", "ro", "hu", "hr", "sr", "bg",
    )
    grouped_fast: dict[tuple[int, int, int], list[int]] = {}
    for fl in fast_plural_langs:
        if fl in base_keys:
            b = fl.encode("ascii")
            k24 = (b[0] << 16) | (b[1] << 8) | (b[2] if len(b) == 3 else 0)
            triple = (card_map.get(fl, 0xFF), ord_map.get(fl, 0), range_map.get(fl, 0xFF))
            grouped_fast.setdefault(triple, []).append(k24)
    fast_arms: list[str] = [
        " | ".join(f"0x{k:06X}u32" for k in sorted(keys)) + f" => return ({t[0]}u8, {t[1]}u8, {t[2]}u8)"
        for t, keys in sorted(grouped_fast.items(), key=lambda kv: min(kv[1]))
    ]

    lines: list[str] = [
        f"/// @generated by tools/cldrgen from Unicode CLDR {CLDR_VERSION} (--profile core). DO NOT EDIT.",
        f"/// Deduplicated CLDR v48 cardinal ({len(card_map)} locales -> {len(card_sigs)} rules),",
        f"/// ordinal ({len(ord_map)} locales -> {len(ord_sigs)} rules), and plural range",
        f"/// ({len(range_map)} locales -> {len(range_tables)} tables) evaluators (zero heap allocs).",
        "namespace i18n",
        "",
        f"priv const CLDR_PLURAL_LOCALE_COUNT: u64 = {len(base_keys)}u64",
        f"priv const CLDR_PLURAL_LOCALES: [u8; {len(loc_buf)}] = {format_blood_bytes_literal(bytes(loc_buf))}",
        f"priv const CLDR_PLURAL_RANGES: [u8; {len(range_buf)}] = {format_blood_bytes_literal(bytes(range_buf))}",
        f"priv const CLDR_CARDINAL_MASKS: [u8; {len(card_masks)}] = {format_blood_bytes_literal(card_masks)}",
        f"priv const CLDR_ORDINAL_MASKS: [u8; {len(ord_masks)}] = {format_blood_bytes_literal(ord_masks)}",
        "",
        "priv fn cldr_plural_lookup(lang: Language) -> (u8, u8, u8) {",
        "    let key: u32 = ((lang.raw >> 40u64) & 0xFFFFFFu64).to_u32()",
        "    if (lang.raw & 0xFFFFFFFFFFu64) != 0u64 { return (0xFFu8, 0u8, 0xFFu8) }",
        "    match key {",
        *[
            "        " + ", ".join(fast_arms[i : i + 2])
            for i in range(0, len(fast_arms), 2)
        ],
        "        _ => ()",
        "    }",
        "    let lo = 0u64",
        "    let hi = CLDR_PLURAL_LOCALE_COUNT",
        "    while lo < hi {",
        "        let mid = lo + (hi - lo) / 2u64",
        "        let off = mid * 6u64",
        "        let cur: u32 = (CLDR_PLURAL_LOCALES[off].to_u32() << 16u32)",
        "            | (CLDR_PLURAL_LOCALES[off + 1u64].to_u32() << 8u32)",
        "            | CLDR_PLURAL_LOCALES[off + 2u64].to_u32()",
        "        if cur == key {",
        "            return (CLDR_PLURAL_LOCALES[off + 3u64], CLDR_PLURAL_LOCALES[off + 4u64], CLDR_PLURAL_LOCALES[off + 5u64])",
        "        }",
        "        if cur < key { lo = mid + 1u64 } else { hi = mid }",
        "    }",
        "    (0xFFu8, 0u8, 0xFFu8)",
        "}",
        "",
        "priv fn cldr_cardinal_rule_id(locale: Locale) -> u8 {",
        f"    if locale.language == LANG_PT && locale.r#region == .Some(REG_PT) {{ return {pt_pt_card}u8 }}",
        f"    if locale.language.raw == 0x{pack_lang_u64('kok'):016X}u64 && locale.script == .Some(SCR_LATN) {{ return {kok_latn_card}u8 }}",
        "    let id = cldr_plural_lookup(locale.language).0",
        f"    if id == 0xFFu8 {{ {default_card}u8 }} else {{ id }}",
        "}",
        "",
        "priv fn cldr_ordinal_rule_id(locale: Locale) -> u8 {",
        f"    if locale.language.raw == 0x{pack_lang_u64('kok'):016X}u64 && locale.script == .Some(SCR_LATN) {{ return {kok_latn_ord}u8 }}",
        "    cldr_plural_lookup(locale.language).1",
        "}",
        "",
        "priv fn cldr_plural_range_id(locale: Locale) -> u8 {",
        "    cldr_plural_lookup(locale.language).2",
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
        "priv fn cldr_eval_cardinal_rule(rule_id: u8, op: PluralOperands) -> PluralCategory {",
        "    match rule_id {",
    ]

    for idx, sig in enumerate(card_sigs):
        if not sig:
            lines.append(f"        {idx}u8 => .Other")
            continue
        arms = [f"if {_emit_dnf_blood(expr)} {{ {_cat_variant(cat)} }}" for cat, expr in sig]
        body = " else ".join(arms) + " else { .Other }"
        lines.append(f"        {idx}u8 => {{ {body} }}")

    lines.extend([
        "        _ => if !op.i_big && op.i == 1u64 && op.v == 0u32 { .One } else { .Other }",
        "    }",
        "}",
        "",
        "priv fn cldr_eval_ordinal_rule(rule_id: u8, op: PluralOperands) -> PluralCategory {",
        "    match rule_id {",
    ])

    for idx, sig in enumerate(ord_sigs):
        if not sig:
            lines.append(f"        {idx}u8 => .Other")
            continue
        arms = [f"if {_emit_dnf_blood(expr)} {{ {_cat_variant(cat)} }}" for cat, expr in sig]
        body = " else ".join(arms) + " else { .Other }"
        lines.append(f"        {idx}u8 => {{ {body} }}")

    lines.extend([
        "        _ => .Other",
        "    }",
        "}",
        "",
    ])
    return "\n".join(lines)
