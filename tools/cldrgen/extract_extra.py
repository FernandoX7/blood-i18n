"""Extracts CLDR v48 units, binary prefixes, ranges, time separators, skeletons, and intervals."""

from __future__ import annotations

import json
import re
import sys
import zipfile

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_BASE_UNIT_KEYS,
    DATE_INTERVAL_GROUPS,
    DATE_SKELETON_KEYS,
    SUPPORTED_NUMBERING_SYSTEMS,
    UNIT_WIDTHS,
)

BIDI_STRIP_RE = re.compile(r"[\u200e\u200f\u061c]")
BINARY_PREFIXES = (
    ("digital-kibibyte", "1024p1", "Ki"),
    ("digital-mebibyte", "1024p2", "Mi"),
    ("digital-gibibyte", "1024p3", "Gi"),
    ("digital-tebibyte", "1024p4", "Ti"),
)


def _strip_bidi(s: str) -> str:
    return BIDI_STRIP_RE.sub("", s)


def _collapse_plurals(pats: dict[str, str]) -> dict[str, str]:
    if not pats:
        return {}
    vals = set(pats.values())
    if len(vals) == 1:
        return {"*": next(iter(vals))}
    return dict(sorted(pats.items()))


def _extract_unit_patterns(obj: dict[str, str]) -> dict[str, str]:
    pats: dict[str, str] = {}
    for k, v in obj.items():
        if k.startswith("unitPattern-count-"):
            cat = k[len("unitPattern-count-") :]
            pats[cat] = _strip_bidi(v)
    return _collapse_plurals(pats)


def _apply_prefix_to_pattern(prefix_pat: str, unit_pat: str, lower_base: bool) -> str:
    """Applies a CLDR unitPrefixPattern (e.g. 'Ki{0}' / 'kibi{0}') onto a '{0} unit' pattern."""
    if "{0}" not in unit_pat or "{0}" not in prefix_pat:
        return unit_pat
    idx = unit_pat.index("{0}")
    head = unit_pat[: idx + 3]
    tail = unit_pat[idx + 3 :]
    ws_end = 0
    while ws_end < len(tail) and tail[ws_end] in (" ", "\u00a0", "\u202f"):
        ws_end += 1
    sep = tail[:ws_end]
    noun = tail[ws_end:]
    if not noun:
        return unit_pat
    if lower_base and noun[0].isupper() and noun[0].isascii():
        noun = noun[0].lower() + noun[1:]
    return head + sep + prefix_pat.replace("{0}", noun, 1)


def _extract_short_byte_stem(w_obj: dict[str, dict]) -> tuple[str, str]:
    """Derives (sep, byte_symbol) from CLDR digital-megabyte/byte (e.g. (' ', 'B'), ('\\u202f', 'o'), (' ', 'Б'))."""
    mb_obj = w_obj.get("digital-megabyte", {})
    mb_pat = _strip_bidi(mb_obj.get("unitPattern-count-other", ""))
    b_obj = w_obj.get("digital-byte", {})
    b_pat = _strip_bidi(b_obj.get("unitPattern-count-other", ""))
    for cand in (mb_pat, b_pat):
        if "{0}" in cand:
            tail = cand[cand.index("{0}") + 3 :]
            ws = 0
            while ws < len(tail) and tail[ws] in (" ", "\u00a0", "\u202f"):
                ws += 1
            sep = tail[:ws]
            sym = tail[ws:]
            if cand == mb_pat and len(sym) == 2 and sym[0] in ("M", "М"):
                return sep, sym[1]
            if cand == b_pat and len(sym) == 1:
                return sep, sym
    return " ", "B"


def _compose_binary_digital(w_obj: dict[str, dict], width: str, loc: str) -> dict[str, dict[str, str]]:
    """Composes Kibibyte..Tebibyte patterns from CLDR 1024p1..4 + digital-byte."""
    out: dict[str, dict[str, str]] = {}
    byte_pats = _extract_unit_patterns(w_obj.get("digital-byte", {}))
    sep, byte_sym = _extract_short_byte_stem(w_obj)
    is_de = loc == "de" or loc.startswith("de-")
    for ukey, pfx_key, fallback_pfx in BINARY_PREFIXES:
        pfx_pat = _strip_bidi(w_obj.get(pfx_key, {}).get("unitPrefixPattern", f"{fallback_pfx}{{0}}"))
        if width in ("short", "narrow"):
            eff_sep = "" if width == "narrow" and sep == " " else sep
            if "{0}" in pfx_pat and not pfx_pat.startswith("{0}"):
                # Only use localized prefix for single-char Latin/Cyrillic byte stems (e.g. KiB, Kio, КиБ, КіБ).
                if len(byte_sym) == 1 and len(pfx_pat) <= 6:
                    sym = pfx_pat.replace("{0}", byte_sym, 1)
                else:
                    sym = f"{fallback_pfx}B"
            else:
                sym = f"{fallback_pfx}B"
            out[ukey] = {"*": f"{{0}}{eff_sep}{sym}"}
        else:
            if not byte_pats or pfx_pat.startswith("{0}"):
                out[ukey] = {"*": f"{{0}} {fallback_pfx}B"}
            else:
                composed = {
                    cat: _apply_prefix_to_pattern(pfx_pat, pat, lower_base=is_de)
                    for cat, pat in byte_pats.items()
                }
                out[ukey] = _collapse_plurals(composed)
    return out


def extract_units_from_zip(zf: zipfile.ZipFile, names: set[str], dedup_fn) -> dict[str, dict]:
    """Extracts CLDR v48 units (48 base units x 3 widths + per + hms) across all 766 locales."""
    raw_units: dict[str, dict] = {}
    direct_keys = [k for k in CLDR_BASE_UNIT_KEYS if not k.endswith(("kibibyte", "mebibyte", "gibibyte", "tebibyte"))]
    for member in sorted(names):
        if not (member.startswith("cldr-units-full/main/") and member.endswith("/units.json")):
            continue
        loc = member.split("/")[2]
        u = json.loads(zf.read(member))["main"][loc]["units"]
        entry: dict[str, object] = {}
        hms = u.get("durationUnit-type-hms", {}).get("durationUnitPattern", "")
        if hms:
            entry["hms"] = _strip_bidi(hms)
        per_map: dict[str, str] = {}
        for width in UNIT_WIDTHS:
            w_obj = u.get(width, {})
            per_pat = _strip_bidi(w_obj.get("per", {}).get("compoundUnitPattern", ""))
            if per_pat:
                per_map[width] = per_pat
            w_out: dict[str, dict[str, str]] = {}
            for uk in direct_keys:
                pats = _extract_unit_patterns(w_obj.get(uk, {}))
                if pats:
                    w_out[uk] = pats
            w_out.update(_compose_binary_digital(w_obj, width, loc))
            entry[width] = w_out
        if per_map:
            entry["per"] = per_map
        raw_units[loc] = entry
    return dedup_fn(raw_units)


def extract_number_range_fields(nums: dict, def_ns: str) -> tuple[str, str]:
    """Extracts (range_pattern, time_separator) from a CLDR numbers.json payload."""
    mp = nums.get(
        f"miscPatterns-numberSystem-{def_ns}",
        nums.get("miscPatterns-numberSystem-latn", {}),
    )
    rng = _strip_bidi(mp.get("range", "{0}\u2013{1}")) or "{0}\u2013{1}"
    sym = nums.get(
        f"symbols-numberSystem-{def_ns}",
        nums.get("symbols-numberSystem-latn", {}),
    )
    tsep = _strip_bidi(sym.get("timeSeparator", ":")) or ":"
    return rng, tsep


def extract_date_skeletons_and_intervals(greg: dict) -> tuple[dict[str, str], dict[str, object]]:
    """Extracts CLDR v48 availableFormats skeletons and intervalFormats from ca-gregorian.json."""
    dtf = greg.get("dateTimeFormats", {})
    af = dtf.get("availableFormats", {})
    sk: dict[str, str] = {}
    for sk_key in DATE_SKELETON_KEYS:
        if sk_key == "dt_med":
            v = dtf.get("medium", "{1}, {0}")
        else:
            v = af.get(sk_key, "")
        if v:
            sk[sk_key] = _strip_bidi(v)

    raw_iv = dtf.get("intervalFormats", {})
    iv: dict[str, object] = {}
    fb = _strip_bidi(raw_iv.get("intervalFormatFallback", "{0} \u2013 {1}"))
    if fb:
        iv["fb"] = fb
    for _, grp_name, diff_keys in DATE_INTERVAL_GROUPS:
        g_obj = raw_iv.get(grp_name, {})
        if not isinstance(g_obj, dict):
            continue
        g_out: dict[str, str] = {}
        for dk in diff_keys:
            val = g_obj.get(dk)
            if val is None and dk == "a" and "B" in g_obj:
                val = g_obj["B"]
            if val:
                g_out[dk] = _strip_bidi(val)
        if g_out:
            iv[grp_name] = g_out
    return sk, iv
