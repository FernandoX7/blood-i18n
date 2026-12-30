"""CLDR v48 LDML Part 3 plural rule parser, self-verifier, and Blood table compiler."""

from __future__ import annotations

from decimal import Decimal
import re
import sys

sys.dont_write_bytecode = True

from cldr_common import PLURAL_CAT_TO_ID, PLURAL_CATS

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
