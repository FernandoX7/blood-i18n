"""Extracts a deterministic canonical CLDR v48 IR snapshot from verified CLDR JSON archives."""

from __future__ import annotations

import gzip
import json
from pathlib import Path
import re
import sys
import zipfile

sys.dont_write_bytecode = True

from cldr_common import (
    CLDR_ARCHIVE_SHA256,
    CLDR_VERSION,
    CURRENCY_SYMBOL_OVERRIDES,
    EXTRA_ISO_4217,
    FULL_DISPLAY_LOCALES,
    ISO_4217_MINOR_OVERRIDES,
    SHORT_TERRITORY_CODES,
    SUPPORTED_NUMBERING_SYSTEMS,
    sha256_file,
)
from extract_extra import (
    extract_date_skeletons_and_intervals,
    extract_number_range_fields,
    extract_units_from_zip,
)
from plurals_compile import verify_rules_against_cldr_samples

BIDI_STRIP_RE = re.compile(r"[\u200e\u200f\u061c]")
WEEKDAY_KEYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
COMPACT_EXP_MAP = {
    "1000": 3, "10000": 4, "100000": 5, "1000000": 6,
    "10000000": 7, "100000000": 8, "1000000000": 9,
    "10000000000": 10, "100000000000": 11, "1000000000000": 12,
}


def _strip_bidi(s: str) -> str:
    return BIDI_STRIP_RE.sub("", s)


def _extract_percent_layout(pattern: str) -> tuple[int, str]:
    """Parses CLDR percentFormat pattern into (placement: 0=Suffix, 1=SuffixSpaced, 2=Prefix, sep)."""
    pos_pat = pattern.split(";", 1)[0]
    pct_idx = pos_pat.find("%")
    zero_idx = pos_pat.find("0")
    if pct_idx == -1 or zero_idx == -1:
        return 0, ""
    if pct_idx < zero_idx:
        return 2, ""
    # Check character immediately before '%'
    if pct_idx > 0 and pos_pat[pct_idx - 1] in ("\u00a0", "\u202f", " "):
        return 1, "\u00a0"
    return 0, ""


def _extract_grouping(decimal_pat: str, min_digits_str: str) -> list[int]:
    """Extracts [primary, secondary, min_digits] from CLDR standard decimalFormat pattern."""
    pos_pat = decimal_pat.split(";", 1)[0].split(".", 1)[0]
    parts = pos_pat.split(",")
    min_d = int(min_digits_str) if min_digits_str.isdigit() else 1
    if len(parts) <= 1:
        return [3, 3, min_d]
    primary = len(parts[-1])
    secondary = len(parts[-2]) if len(parts) >= 3 else primary
    return [primary, secondary, min_d]


def _extract_compact_short(short_map: dict[str, str]) -> dict[str, dict[str, str]]:
    """Extracts pluralized short compact tiers (magnitude_exp -> {cat: suffix}).

    Only keeps tier steps where the pattern uses a single '0' placeholder (new tier boundary,
    e.g. '0K' for 1000, '0\xa0लाख' for 100000, '0万' for 10000) so tier promotion matches CLDR.
    """
    by_mag: dict[str, dict[str, str]] = {}
    for k, pat in sorted(short_map.items()):
        if "-count-" not in k or pat == "0":
            continue
        mag_s, cat = k.split("-count-", 1)
        if mag_s not in COMPACT_EXP_MAP:
            continue
        # Count leading unquoted '0' placeholders; only 1-'0' entries open a new scale tier.
        zeros = 0
        for ch in pat:
            if ch == "0":
                zeros += 1
            else:
                break
        if zeros != 1:
            continue
        raw_suffix = _strip_bidi(pat[1:].replace("'", ""))
        if not raw_suffix:
            continue
        by_mag.setdefault(str(COMPACT_EXP_MAP[mag_s]), {})[cat] = raw_suffix
    # Collapse identical plural maps to {"*": suffix} for compactness.
    compact: dict[str, dict[str, str]] = {}
    for exp_s, cats in sorted(by_mag.items(), key=lambda kv: int(kv[0])):
        vals = set(cats.values())
        if len(vals) == 1:
            compact[exp_s] = {"*": next(iter(vals))}
        else:
            compact[exp_s] = dict(sorted(cats.items()))
    return compact


def _read_json_from_zip(zf: zipfile.ZipFile, member: str) -> dict:
    return json.loads(zf.read(member))


def extract_ir_from_zip(archive_path: Path, verify_sha256: bool = True) -> dict:
    """Extracts the complete canonical CLDR v48 IR from a verified cldr-48.2.3-json-full.zip."""
    if verify_sha256:
        actual = sha256_file(archive_path)
        if actual != CLDR_ARCHIVE_SHA256:
            raise ValueError(
                f"SHA-256 mismatch for {archive_path.name}: expected {CLDR_ARCHIVE_SHA256}, got {actual}"
            )

    with zipfile.ZipFile(archive_path, "r") as zf:
        names = set(zf.namelist())
        rj = lambda p: _read_json_from_zip(zf, p)

        plurals = rj("cldr-core/supplemental/plurals.json")["supplemental"]["plurals-type-cardinal"]
        ordinals = rj("cldr-core/supplemental/ordinals.json")["supplemental"]["plurals-type-ordinal"]
        plural_ranges = rj("cldr-core/supplemental/pluralRanges.json")["supplemental"]["plurals"]

        # Self-verify LDML rule parser against every CLDR sample vector.
        c_checked = verify_rules_against_cldr_samples(plurals, "cardinal")
        o_checked = verify_rules_against_cldr_samples(ordinals, "ordinal")

        # Script metadata -> RTL scripts.
        script_meta = rj("cldr-core/scriptMetadata.json")["scriptMetadata"]
        rtl_scripts = sorted(k for k, v in script_meta.items() if v.get("rtl") == "YES")
        rtl_script_set = set(rtl_scripts)

        # Likely subtags & derived RTL default languages.
        likely_subtags = dict(
            sorted(rj("cldr-core/supplemental/likelySubtags.json")["supplemental"]["likelySubtags"].items())
        )
        rtl_languages = sorted(
            k
            for k, v in likely_subtags.items()
            if "-" not in k and k != "und" and len(v.split("-")) >= 2 and v.split("-")[1] in rtl_script_set
        )

        # Aliases (language, territory, script).
        raw_aliases = rj("cldr-core/supplemental/aliases.json")["supplemental"]["metadata"]["alias"]
        aliases = {
            "language": {
                k: {"r": v["_replacement"], "w": v.get("_reason", "")}
                for k, v in sorted(raw_aliases["languageAlias"].items())
            },
            "territory": {
                k: {"r": v["_replacement"], "w": v.get("_reason", "")}
                for k, v in sorted(raw_aliases["territoryAlias"].items())
                if (len(k) == 2 and k.isalpha()) or (len(k) == 3 and k.isdigit())
            },
            "script": {
                k: v["_replacement"]
                for k, v in sorted(raw_aliases["scriptAlias"].items())
            },
        }

        # Numbering systems (5 supported numeric systems).
        raw_ns = rj("cldr-core/supplemental/numberingSystems.json")["supplemental"]["numberingSystems"]
        numbering_systems = {
            ns: raw_ns[ns]["_digits"]
            for ns in SUPPORTED_NUMBERING_SYSTEMS
        }

        # Active ISO 4217 currencies & region-to-currency mappings.
        cur_data = rj("cldr-core/supplemental/currencyData.json")["supplemental"]["currencyData"]
        fracs = cur_data["fractions"]
        en_curs = rj("cldr-numbers-full/main/en/currencies.json")["main"]["en"]["numbers"]["currencies"]
        en_gb_curs = rj("cldr-numbers-full/main/en-GB/currencies.json")["main"]["en-GB"]["numbers"]["currencies"]

        tender_curs: set[str] = set()
        region_currencies: dict[str, str] = {}
        for reg, entries in sorted(cur_data["region"].items()):
            active_for_reg: list[str] = []
            for entry in entries:
                for code, info in entry.items():
                    if "_to" not in info and info.get("_tender", "true") != "false":
                        tender_curs.add(code)
                        active_for_reg.append(code)
            if active_for_reg:
                region_currencies[reg] = active_for_reg[0]

        active_codes = sorted(tender_curs | EXTRA_ISO_4217)
        currencies: dict[str, dict[str, object]] = {}
        for code in active_codes:
            d_raw = int(fracs.get(code, fracs["DEFAULT"]).get("_digits", 2))
            minor = ISO_4217_MINOR_OVERRIDES.get(code, d_raw)
            gb_info = en_gb_curs.get(code, {})
            en_info = en_curs.get(code, {})
            sym = gb_info.get("symbol") or en_info.get("symbol") or code
            narrow = gb_info.get("symbol-alt-narrow") or en_info.get("symbol-alt-narrow") or sym
            if code in CURRENCY_SYMBOL_OVERRIDES:
                ov_sym, ov_narrow = CURRENCY_SYMBOL_OVERRIDES[code]
                if ov_sym is not None:
                    sym = ov_sym
                if ov_narrow is not None:
                    narrow = ov_narrow
            en_name = en_info.get("displayName") or code
            currencies[code] = {
                "d": minor,
                "s": sym,
                "n": narrow,
                "name": en_name,
            }

        # Numbers & compact patterns across ALL 766 locales (deduplicated against parent).
        raw_numbers: dict[str, dict] = {}
        raw_ranges: dict[str, dict] = {}
        for member in sorted(names):
            if not (member.startswith("cldr-numbers-full/main/") and member.endswith("/numbers.json")):
                continue
            loc = member.split("/")[2]
            nums = rj(member)["main"][loc]["numbers"]
            def_ns = nums.get("defaultNumberingSystem", "latn")
            if def_ns not in SUPPORTED_NUMBERING_SYSTEMS:
                def_ns = "latn"
            min_g = str(nums.get("minimumGroupingDigits", "1"))
            dec_pat = nums.get(
                f"decimalFormats-numberSystem-{def_ns}",
                nums.get("decimalFormats-numberSystem-latn", {}),
            ).get("standard", "#,##0.###")
            pct_pat = nums.get(
                f"percentFormats-numberSystem-{def_ns}",
                nums.get("percentFormats-numberSystem-latn", {}),
            ).get("standard", "#,##0%")
            pct_place, pct_sep = _extract_percent_layout(pct_pat)
            grp_spec = _extract_grouping(dec_pat, min_g)

            sym_by_ns: dict[str, dict[str, str]] = {}
            for ns_key in sorted({"latn", def_ns}):
                s_obj = nums.get(f"symbols-numberSystem-{ns_key}")
                if not s_obj:
                    continue
                dec_s = _strip_bidi(s_obj.get("decimal", "."))
                grp_s = _strip_bidi(s_obj.get("group", ","))
                min_s = _strip_bidi(s_obj.get("minusSign", "-")) or "-"
                pct_s = _strip_bidi(s_obj.get("percentSign", "%")) or "%"
                sym_by_ns[ns_key] = {"dec": dec_s, "grp": grp_s, "min": min_s, "pct": pct_s}

            short_raw = nums.get(
                f"decimalFormats-numberSystem-{def_ns}",
                nums.get("decimalFormats-numberSystem-latn", {}),
            ).get("short", {}).get("decimalFormat", {})
            compact = _extract_compact_short(short_raw)
            rng_pat, time_sep = extract_number_range_fields(nums, def_ns)
            raw_ranges[loc] = {"rng": rng_pat, "tsep": time_sep}
            raw_numbers[loc] = {
                "ns": def_ns,
                "grp": grp_spec,
                "pp": pct_place,
                "ps": pct_sep,
                "sym": sym_by_ns,
                "cmp": compact,
            }

        numbers = _dedup_by_parent(raw_numbers)
        ranges = _dedup_by_parent(raw_ranges)

        # Dates across ALL 766 locales (deduplicated against parent).
        raw_dates: dict[str, dict] = {}
        raw_skeletons: dict[str, dict] = {}
        raw_intervals: dict[str, dict] = {}
        for member in sorted(names):
            if not (member.startswith("cldr-dates-full/main/") and member.endswith("/ca-gregorian.json")):
                continue
            loc = member.split("/")[2]
            g = rj(member)["main"][loc]["dates"]["calendars"]["gregorian"]
            mf_w = [g["months"]["format"]["wide"][str(i)] for i in range(1, 13)]
            mf_a = [g["months"]["format"]["abbreviated"][str(i)] for i in range(1, 13)]
            ms_w = [g["months"]["stand-alone"]["wide"][str(i)] for i in range(1, 13)]
            ms_a = [g["months"]["stand-alone"]["abbreviated"][str(i)] for i in range(1, 13)]
            df_w = [g["days"]["format"]["wide"][k] for k in WEEKDAY_KEYS]
            df_a = [g["days"]["format"]["abbreviated"][k] for k in WEEKDAY_KEYS]
            ds_w = [g["days"]["stand-alone"]["wide"][k] for k in WEEKDAY_KEYS]
            ds_a = [g["days"]["stand-alone"]["abbreviated"][k] for k in WEEKDAY_KEYS]
            qf_w = [g["quarters"]["format"]["wide"][str(i)] for i in range(1, 5)]
            qf_a = [g["quarters"]["format"]["abbreviated"][str(i)] for i in range(1, 5)]
            qs_w = [g["quarters"]["stand-alone"]["wide"][str(i)] for i in range(1, 5)]
            qs_a = [g["quarters"]["stand-alone"]["abbreviated"][str(i)] for i in range(1, 5)]
            e_w = [g["eras"]["eraNames"]["0"], g["eras"]["eraNames"]["1"]]
            e_a = [g["eras"]["eraAbbr"]["0"], g["eras"]["eraAbbr"]["1"]]
            dp = [
                g["dayPeriods"]["format"]["abbreviated"].get("am", "AM"),
                g["dayPeriods"]["format"]["abbreviated"].get("pm", "PM"),
            ]
            entry: dict[str, list[str]] = {
                "mf_w": mf_w, "mf_a": mf_a,
                "df_w": df_w, "df_a": df_a,
                "qf_w": qf_w, "qf_a": qf_a,
                "e_w": e_w, "e_a": e_a,
                "dp": dp,
            }
            if ms_w != mf_w:
                entry["ms_w"] = ms_w
            if ms_a != mf_a:
                entry["ms_a"] = ms_a
            if ds_w != df_w:
                entry["ds_w"] = ds_w
            if ds_a != df_a:
                entry["ds_a"] = ds_a
            if qs_w != qf_w:
                entry["qs_w"] = qs_w
            if qs_a != qf_a:
                entry["qs_a"] = qs_a
            sk_map, iv_map = extract_date_skeletons_and_intervals(g)
            if sk_map:
                raw_skeletons[loc] = sk_map
            if iv_map:
                raw_intervals[loc] = iv_map
            raw_dates[loc] = entry

        dates = _dedup_by_parent(raw_dates)
        skeletons = _dedup_by_parent(raw_skeletons)
        intervals = _dedup_by_parent(raw_intervals)
        units = extract_units_from_zip(zf, names, _dedup_by_parent)

        # DisplayNames: complete en + 52 major display locales + endonyms for all CLDR languages.
        active_cur_set = set(active_codes)
        display_names: dict[str, dict[str, dict[str, str]]] = {}
        for loc in sorted(FULL_DISPLAY_LOCALES):
            lp = f"cldr-localenames-full/main/{loc}/languages.json"
            sp = f"cldr-localenames-full/main/{loc}/scripts.json"
            tp = f"cldr-localenames-full/main/{loc}/territories.json"
            cp = f"cldr-numbers-full/main/{loc}/currencies.json"
            if lp not in names:
                continue
            raw_l = rj(lp)["main"][loc]["localeDisplayNames"]["languages"]
            raw_s = rj(sp)["main"][loc]["localeDisplayNames"]["scripts"]
            raw_t = rj(tp)["main"][loc]["localeDisplayNames"]["territories"]
            raw_c = rj(cp)["main"][loc]["numbers"]["currencies"]

            langs_out = {
                k: v for k, v in sorted(raw_l.items())
                if "-alt-" not in k and (len(k) <= 8 or k in ("zh-Hans", "zh-Hant"))
            }
            scripts_out = {
                k: v for k, v in sorted(raw_s.items())
                if "-alt-" not in k and len(k) == 4 and k.isalpha()
            }
            terrs_out: dict[str, str] = {}
            for k, v in sorted(raw_t.items()):
                if "-alt-" in k:
                    continue
                if not ((len(k) == 2 and k.isalpha()) or (len(k) == 3 and k.isdigit())):
                    continue
                if k in SHORT_TERRITORY_CODES and f"{k}-alt-short" in raw_t:
                    terrs_out[k] = raw_t[f"{k}-alt-short"]
                else:
                    terrs_out[k] = v
            curs_out = {
                k: v["displayName"]
                for k, v in sorted(raw_c.items())
                if k in active_cur_set and v.get("displayName")
            }
            display_names[loc] = {
                "l": langs_out, "s": scripts_out, "t": terrs_out, "c": curs_out,
            }

        # Collect native endonyms for all available CLDR languages.
        endonyms: dict[str, str] = {}
        for member in sorted(names):
            if not (member.startswith("cldr-localenames-full/main/") and member.endswith("/languages.json")):
                continue
            loc = member.split("/")[2]
            if loc.count("-") > 1:
                continue
            langs = rj(member)["main"][loc]["localeDisplayNames"]["languages"]
            if loc in langs and langs[loc]:
                endonyms[loc] = langs[loc]
            elif "-" not in loc:
                continue
            elif loc in ("zh-Hans", "zh-Hant", "sr-Latn"):
                base = loc.split("-")[0]
                if loc in langs:
                    endonyms[loc] = langs[loc]
                elif base in langs:
                    endonyms[loc] = langs[base]

        return {
            "cldr_version": CLDR_VERSION,
            "verified_samples": {"cardinal": c_checked, "ordinal": o_checked},
            "plurals_cardinal": dict(sorted(plurals.items())),
            "plurals_ordinal": dict(sorted(ordinals.items())),
            "plural_ranges": dict(sorted(plural_ranges.items())),
            "rtl_scripts": rtl_scripts,
            "rtl_languages": rtl_languages,
            "likely_subtags": likely_subtags,
            "aliases": aliases,
            "numbering_systems": numbering_systems,
            "currencies": currencies,
            "region_currencies": dict(sorted(region_currencies.items())),
            "numbers": numbers,
            "ranges": ranges,
            "dates": dates,
            "skeletons": skeletons,
            "intervals": intervals,
            "units": units,
            "display_names": display_names,
            "endonyms": dict(sorted(endonyms.items())),
        }


def _dedup_by_parent(mapping: dict[str, dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for k, v in sorted(mapping.items()):
        parent = k.rsplit("-", 1)[0] if "-" in k else None
        if parent and parent in mapping and mapping[parent] == v:
            continue
        out[k] = v
    return out


def write_ir_gz(ir: dict, out_path: Path) -> bytes:
    raw = json.dumps(ir, separators=(",", ":"), sort_keys=True, ensure_ascii=False).encode("utf-8")
    gz = gzip.compress(raw, compresslevel=9, mtime=0)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(gz)
    return gz


def load_ir_gz(path: Path) -> dict:
    return json.loads(gzip.decompress(path.read_bytes()).decode("utf-8"))
