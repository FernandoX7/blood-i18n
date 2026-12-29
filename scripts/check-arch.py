#!/usr/bin/env python3
"""Deterministic Blood 0.0.26 architecture, purity, lexicon, layering, benchmark, fuzz-tag, and examples sensor."""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from arch_localizer import check_pure_services  # noqa: E402
from blood_lexer import (  # noqa: E402
    extract_balanced_parens, iter_preceding_attrs, lex_char_literal, lex_raw_string,
    mask_blood_for_fuzz_scan, strip_blood_comments_and_strings, strip_blood_comments_only,
)

ROOT = SCRIPT_DIR.parent
SKIP_LIB_DIRS = {"tests", "examples", "tools", ".git", ".blood", "dist"}

CORE_MODULES = {
    "i18n.blood", "plural.blood", "plural_operands.blood", "units.blood", "measure.blood", "measure_types.blood", "display_names.blood", "list.blood",
    "data/cldr_plurals.blood", "data/cldr_locale.blood", "data/cldr_currencies.blood", "data/cldr_numbers.blood", "data/cldr_dates.blood",
    "data/cldr_display.blood", "data/cldr_units.blood", "data/cldr_ranges_skeletons.blood", "data/unicode_casing.blood", "data/unicode_break.blood",
    "data/cldr_collation.blood", "data/cldr_collation_han.blood", "data/blob.blood", "data/blob_ext.blood", "data/provider.blood",
    "locale/subtag.blood", "locale/extensions.blood", "locale/locale.blood", "locale/locale_tables.blood", "locale/locale_data.blood",
    "locale/negotiate.blood", "locale/bidi.blood", "number/number.blood", "number/number_parse.blood", "number/currency.blood",
    "number/number_range.blood", "number/number_parts.blood", "datetime/datetime.blood", "datetime/datetime_data.blood",
    "datetime/relative_time.blood", "datetime/duration.blood", "datetime/skeleton.blood", "datetime/date_range.blood", "datetime/date_parts.blood",
    "text/case_map.blood", "text/word_segmenter.blood", "text/sentence_segmenter.blood", "collation/tailoring.blood", "collation/uca_nfd.blood",
    "collation/uca_eval.blood", "collation/uca_keys.blood", "collation/collator_simd.blood", "collation/collator.blood",
}
MESSAGE_MODULES = {
    "message.blood", "message_parts.blood",
    "mf2/mf2.blood", "mf2/mf2_lex.blood", "mf2/mf2_functions.blood", "mf2/mf2_datetime_unit.blood",
    "mf2/mf2_builtins.blood", "mf2/mf2_select.blood", "mf2/mf2_eval.blood", "mf2/mf2_diag.blood", "mf2/mf2_pattern.blood",
    "mf2/compiled.blood", "mf2/compiled_mf2.blood", "mf2/compiled_icu.blood", "mf2/compiled_eval.blood",
    "mf2/compiled_format.blood", "mf2/compiled_select.blood",
    "catalog/catalog.blood", "catalog/catalog_meta.blood", "catalog/catalog_types.blood", "catalog/catalog_arb.blood",
    "catalog/catalog_xliff.blood", "catalog/catalog_xliff_xml.blood", "catalog/catalog_po.blood", "catalog/catalog_po_lex.blood",
    "catalog/catalog_audit.blood", "catalog/audit_report.blood", "catalog/compiled_catalog.blood",
    "catalog/translator.blood", "catalog/localizer.blood", "catalog/pseudo.blood",
}
GEN_MODULES = {
    "gen/model.blood", "gen/naming.blood", "gen/analyze.blood", "gen/lower.blood", "gen/lower_mf2.blood", "gen/emit.blood", "gen/api.blood",
}

FORBIDDEN_CORE_RE = re.compile(
    r"\b(?:MessagePart|MessageArg|ArgEntry|Catalog|CatalogAudit|AuditOptions|AuditReport|AuditIssue|Translator|"
    r"CompiledMessage|CompiledCatalog|Localizer|PseudoMode|pseudolocalize\w*|Mf2Functions|FunctionRegistry|"
    r"FormatResult|FormatError|FormatErrorKind|Mf2Options|Mf2FunctionContext|format_message\w*|format_mf2\w*|"
    r"validate_template|parse_mf2\w*|parts_to_html|PlaceholderType|PlaceholderSpec|KeyMetadata|PoOptions|UnitValue|"
    r"resolve_static_locale|infer_placeholder_types|template_has_markup)\b|"
    r"\bi18n\s*\.\s*gen\b|\bhtml\s*\.|\b(?:import|use)\s+html\b|\bstd\s*\.\s*json\s*\."
)
FORBIDDEN_LIB_PATTERNS = (
    (re.compile(r"\bstd\s*\.\s*Unsafe\b|\bunsafe\b"), "forbidden `std.Unsafe`/`unsafe` in pure-Blood library"),
    (re.compile(r"\bextern\s+service\b|\bffi\s*:|\bstd\s*\.\s*ffi\s*\.|\bstd\s*\.\s*os\s*\.|@\s*(?:export|c_fn|objc(?:_block|_class|_super)?)\b|\b__BLOOD_CSTR__\b"),
     "forbidden FFI (`extern service`, `std.ffi.*`, `std.os.*`, `@export`, `@c_fn`, `@objc*`, `c\"...\"`) in pure-Blood library"),
    (re.compile(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b"), "benchmarks allowed only in tests/bench_tests.blood"),
    (re.compile(r"\bstd\s*\.\s*sys\s*\.\s*(?!EnvMap\b)[A-Za-z_][A-Za-z0-9_]*"),
     "forbidden host service `std.sys.*` in `caps: []` library (only pure data `std.sys.EnvMap` is permitted)"),
)

REQUIRED_DOS_CONSTANTS = (
    "MAX_LOCALE_TAG_LEN", "MAX_ACCEPT_LANGUAGE_LEN", "MAX_ACCEPT_LANGUAGE_ITEMS",
    "MAX_TEMPLATE_LEN", "MAX_TEMPLATE_DEPTH", "MAX_TEMPLATE_BRANCHES",
    "MAX_MF2_DECLS", "MAX_MF2_SELECTORS", "MAX_VARIANT_COUNT", "MAX_NUMBER_PARSE_LEN",
    "MAX_JSON_CATALOG_LEN", "MAX_JSON_CATALOG_DEPTH", "MAX_JSON_CATALOG_KEYS",
    "MAX_CATALOG_MAP_BYTES", "MAX_DATA_BLOB_BYTES", "MAX_TMS_CATALOG_LEN",
    "MAX_XLIFF_DEPTH", "MAX_PO_LINE_CONTINUATIONS", "MAX_GEN_KEYS", "MAX_GEN_LOCALES",
)

TEST_DECL_RE = re.compile(
    r'(?<![A-Za-z0-9_.])(?P<kw>test)\s+(?:"[^"]*"|r(?P<hashes>#*)"[^"]*"(?P=hashes))\s*\('
)
BENCH_FN_RE = re.compile(
    r"(?<![A-Za-z0-9_.])(?:(priv|pub)\s+)?fn\s+([a-zA-Z0-9_]+)\s*(?:<[^>]*>\s*)?\("
)


def _iter_library_blood_files(root: pathlib.Path) -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for path in sorted(root.rglob("*.blood")):
        rel = path.relative_to(root)
        if rel.as_posix() == "package.blood" or any(part in SKIP_LIB_DIRS for part in rel.parts):
            continue
        files.append(path)
    return files


def _find_non_priv_bench(code: str) -> re.Match[str] | None:
    for m in re.finditer(r"\b(?:(priv|pub)\s+)?fn\s+bench_", code):
        if m.group(1) != "priv":
            return m
    return None


def extract_lint_dead(path: pathlib.Path) -> tuple[list[str], list[str]] | None:
    """Extracts `(--entry flags, positional targets)` from `blood lint --dead` in a shell script."""
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    idx = next((i for i, line in enumerate(lines) if line.lstrip().startswith("blood lint --dead")), -1)
    if idx == -1:
        return None
    parts: list[str] = []
    while idx < len(lines):
        raw = lines[idx].rstrip()
        cont = raw.endswith("\\")
        parts.append(raw[:-1] if cont else raw)
        if not cont:
            break
        idx += 1
    tokens = " ".join(parts).partition("blood lint --dead")[2].split()
    entries: list[str] = []
    targets: list[str] = []
    i = 0
    while i < len(tokens):
        if tokens[i] == "--entry" and i + 1 < len(tokens):
            entries.append(tokens[i + 1])
            i += 2
        elif tokens[i].startswith("--entry="):
            entries.append(tokens[i].split("=", 1)[1])
            i += 1
        elif tokens[i].startswith("-"):
            i += 1
        else:
            targets.append(tokens[i])
            i += 1
    return entries, targets


def check_manifest_contracts(errors: list[str], root: pathlib.Path = ROOT) -> None:
    """Verifies `caps: []` / zero-FFI manifest rules, `blood-lint.json` lexicon opt-in, and version/toolchain sync."""
    pkg = strip_blood_comments_only((root / "package.blood").read_text(encoding="utf-8"))
    ex_pkg = strip_blood_comments_only((root / "examples" / "package.blood").read_text(encoding="utf-8"))
    i18n_src = strip_blood_comments_only((root / "i18n.blood").read_text(encoding="utf-8"))
    verify_ex = (root / "scripts" / "verify-examples.sh").read_text(encoding="utf-8")
    verify_wasm = (root / "scripts" / "verify-wasm.sh").read_text(encoding="utf-8")

    pkg_caps = [m.group(1).strip() for m in re.finditer(r"\bcaps\s*:\s*\[([^\]]*)\]", pkg)]
    if not pkg_caps or any(c != "" for c in pkg_caps):
        errors.append("package.blood must declare only `caps: []` (zero root or dep capabilities)")
    if re.search(r"\btest_caps\s*:\s*\[\s*[^\s\]]", pkg):
        errors.append("package.blood must not grant non-empty `test_caps`")
    if re.search(r"\b(?:grants\s*:|ffi\s*:|allow_ffi\b|allow_callbacks\b)", pkg):
        errors.append("package.blood must not declare `grants`, `ffi`, `allow_ffi`, or `allow_callbacks`")

    ex_caps = [m.group(1).strip() for m in re.finditer(r"\bcaps\s*:\s*\[([^\]]*)\]", ex_pkg)]
    if ".Stdio" not in ex_caps or any(c not in ("", ".Stdio") for c in ex_caps):
        errors.append("examples/package.blood must declare only `caps: [.Stdio]`")
    if re.search(r"\b(?:grants\s*:|ffi\s*:|allow_ffi\b|allow_callbacks\b)", ex_pkg):
        errors.append("examples/package.blood must not declare `grants`, `ffi`, `allow_ffi`, or `allow_callbacks`")
    if not re.search(r'source\s*:\s*\.Path\s*\{\s*path\s*:\s*"\.\."\s*\}', ex_pkg):
        errors.append('examples/package.blood must depend on i18n via `source: .Path { path: ".." }`')

    lint_cfg = root / "blood-lint.json"
    if not lint_cfg.is_file():
        errors.append('blood-lint.json is missing (must enable `{"lexicon": true}`)')
    else:
        try:
            lint_data = json.loads(lint_cfg.read_text(encoding="utf-8"))
            if not isinstance(lint_data, dict) or lint_data.get("lexicon") is not True:
                errors.append('blood-lint.json must set `"lexicon": true`')
            elif lint_data.get("allow"):
                errors.append('blood-lint.json must not suppress lint rules via `"allow"`')
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"blood-lint.json is not valid JSON: {exc}")

    m_pkg_ver = re.search(r'version\s*:\s*"([^"]+)"', pkg)
    m_pkg_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', pkg)
    m_ex_ver = re.search(r'version\s*:\s*"([^"]+)"', ex_pkg)
    m_ex_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', ex_pkg)
    m_i18n_ver = re.search(r'pub\s+const\s+VERSION\s*:\s*str\s*=\s*"([^"]+)"', i18n_src)

    if not m_pkg_ver or not m_i18n_ver or m_pkg_ver.group(1) != m_i18n_ver.group(1):
        errors.append("version mismatch between package.blood and i18n.blood")
    if not m_pkg_ver or not m_ex_ver or m_pkg_ver.group(1) != m_ex_ver.group(1):
        errors.append("version mismatch between package.blood and examples/package.blood")
    if not m_pkg_tc or not m_ex_tc or m_pkg_tc.group(1) != m_ex_tc.group(1):
        errors.append("toolchain mismatch between package.blood and examples/package.blood")

    if m_pkg_tc:
        tc_pin = f'toolchain: "{m_pkg_tc.group(1)}"'
        if tc_pin not in verify_ex:
            errors.append(f"scripts/verify-examples.sh: missing synced `{tc_pin}`")
        if tc_pin not in verify_wasm:
            errors.append(f"scripts/verify-wasm.sh: missing synced `{tc_pin}`")
    if m_pkg_ver:
        ver_pin = f'version: "{m_pkg_ver.group(1)}"'
        if ver_pin not in verify_wasm:
            errors.append(f"scripts/verify-wasm.sh: missing synced `{ver_pin}`")
    wasm_code = "\n".join(ln for ln in verify_wasm.splitlines() if not ln.lstrip().startswith("#"))
    if not re.search(r'\bWASM_MAX_BYTES="\$\{WASM_MAX_BYTES:-[1-9]\d*\}"', wasm_code) or "len(data) > max_bytes" not in wasm_code:
        errors.append("scripts/verify-wasm.sh: missing mechanical `WASM_MAX_BYTES` size budget")


def check_library_purity_and_layering(errors: list[str], root: pathlib.Path = ROOT) -> None:
    """Enforces zero FFI/std.Unsafe, subfolder layout, downward core layering, DoS caps, and html.Url.parse."""
    for path in _iter_library_blood_files(root):
        rel = path.relative_to(root).as_posix()
        if path.name == "package.blood":
            errors.append(f"{rel}: internal library subfolders must not declare child package.blood manifests")
            continue
        if rel not in CORE_MODULES and rel not in MESSAGE_MODULES and rel not in GEN_MODULES:
            errors.append(f"{rel}: unclassified library module (add to CORE_MODULES, MESSAGE_MODULES, or GEN_MODULES)")
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
        ns_pat = r"(?m)^\s*namespace\s+i18n\.gen(?:\s*;|\s*$)" if rel in GEN_MODULES else r"(?m)^\s*namespace\s+i18n(?:\s*;|\s*$)"
        if not re.search(ns_pat, code):
            want_ns = "`namespace i18n.gen`" if rel in GEN_MODULES else "flat `namespace i18n`"
            errors.append(f"{rel}: library module must declare {want_ns}")
        for pat, msg in FORBIDDEN_LIB_PATTERNS:
            m = pat.search(code)
            if m:
                lineno = code.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{lineno}: {msg}")
        bm = _find_non_priv_bench(code)
        if bm:
            lineno = code.count("\n", 0, bm.start()) + 1
            errors.append(f"{rel}:{lineno}: benchmarks allowed only in tests/bench_tests.blood")
        if rel in CORE_MODULES:
            m = FORBIDDEN_CORE_RE.search(code)
            if m:
                lineno = code.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{lineno}: core-layer violation (`{m.group(0)}` belongs to message/catalog layer)")

    i18n_code = strip_blood_comments_and_strings((root / "i18n.blood").read_text(encoding="utf-8"))
    for const_name in REQUIRED_DOS_CONSTANTS:
        if not re.search(rf"\bpub\s+const\s+{const_name}\b", i18n_code):
            errors.append(f"i18n.blood: missing required DoS bound constant `{const_name}`")

    parts_code = strip_blood_comments_and_strings((root / "message_parts.blood").read_text(encoding="utf-8"))
    if not re.search(r"\bhtml\s*\.\s*Url\s*\.\s*parse\b", parts_code):
        errors.append("message_parts.blood: must validate anchor URLs via `html.Url.parse`")


def check_benchmarks_and_lint_sync(errors: list[str], root: pathlib.Path = ROOT) -> None:
    """Enforces benchmark isolation and `blood lint --dead --entry` lockstep across gate and hook."""
    bench_file = root / "tests" / "bench_tests.blood"
    if not bench_file.is_file():
        errors.append("tests/bench_tests.blood is missing")
        return

    for path in sorted((root / "tests").glob("*.blood")):
        if path.name == "bench_tests.blood":
            continue
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
        if re.search(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b", code) or _find_non_priv_bench(code):
            errors.append(f"tests/{path.name}: benchmarks must live only in tests/bench_tests.blood")

    bench_code = strip_blood_comments_and_strings(bench_file.read_text(encoding="utf-8"))
    bench_names: set[str] = set()
    for m in BENCH_FN_RE.finditer(bench_code):
        vis, name = m.group(1), m.group(2)
        params = extract_balanced_parens(bench_code, m.end() - 1)
        if vis != "priv" and (name.startswith("bench_") or re.search(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b", params)):
            bench_names.add(name)
    if not bench_names:
        errors.append("tests/bench_tests.blood: no benchmark functions found")
        return
    expected = {f"i18n.{name}" for name in bench_names}

    gate_lint = extract_lint_dead(root / "scripts" / "gate.sh")
    hook_lint = extract_lint_dead(root / ".githooks" / "pre-commit")
    if gate_lint is None or hook_lint is None:
        errors.append("missing `blood lint --dead` invocation in scripts/gate.sh or .githooks/pre-commit")
        return
    if gate_lint != hook_lint:
        errors.append("`scripts/gate.sh` and `.githooks/pre-commit` differ in `blood lint --dead` flags")
    for sp in (root / "scripts" / "gate.sh", root / ".githooks" / "pre-commit"):
        stext = "\n".join(ln for ln in sp.read_text(encoding="utf-8").splitlines() if not ln.lstrip().startswith("#"))
        if not re.search(r'"blood"\s*,\s*"lint"\s*,\s*"--json"|blood\s+lint\s+--json', stext):
            errors.append(f"{sp.relative_to(root).as_posix()}: missing `blood lint --json` lexicon zero-findings check")
        if sp.name == "gate.sh" and "tools/cldrgen/cldrgen.py --check" not in stext:
            errors.append("scripts/gate.sh: missing `tools/cldrgen/cldrgen.py --check` determinism gate")
        if sp.name == "gate.sh" and "verify-codegen.sh" not in stext:
            errors.append("scripts/gate.sh: missing `verify-codegen.sh` golden codegen gate")

    gate_entries = gate_lint[0]
    if len(gate_entries) != len(set(gate_entries)):
        errors.append("duplicate `--entry` flags in `blood lint --dead`")
    missing = sorted(expected - set(gate_entries))
    extra = sorted(set(gate_entries) - expected)
    if missing:
        errors.append(f"benchmarks missing from `blood lint --dead --entry`: {', '.join(missing)}")
    if extra:
        errors.append(f"stale `blood lint --dead --entry` flags not in tests/bench_tests.blood: {', '.join(extra)}")


def _args_contain_fuzz_literal(raw_args: str) -> bool:
    i, n = 0, len(raw_args)
    while i < n:
        ch = raw_args[i]
        if ch == "'":
            after = lex_char_literal(raw_args, i)
            i = after if after != -1 else i + 1
            continue
        if ch == "r" and i + 1 < n and raw_args[i + 1] in ("#", '"'):
            end = lex_raw_string(raw_args, i, None, "keep")
            if end != -1:
                q = raw_args.index('"', i)
                hashes = q - i - 1
                if raw_args[q + 1 : end - 1 - hashes] == "fuzz":
                    return True
                i = end
                continue
        if ch == '"':
            prefixed = i > 0 and (raw_args[i - 1].isalnum() or raw_args[i - 1] == "_")
            j = i + 1
            while j < n:
                if raw_args[j] == "\\" and j + 1 < n:
                    j += 2
                elif raw_args[j] == '"':
                    if not prefixed and raw_args[i + 1 : j] == "fuzz":
                        return True
                    j += 1
                    break
                else:
                    j += 1
            i = j
            continue
        i += 1
    return False


def _has_fuzz_tag(attrs: list[tuple[int, str, int, int]], no_comments: str) -> bool:
    for _, name, arg_start, arg_end in attrs:
        if name == "tag" and arg_start != -1 and _args_contain_fuzz_literal(no_comments[arg_start:arg_end]):
            return True
    return False


def check_fuzz_tags(errors: list[str], root: pathlib.Path = ROOT) -> None:
    """Requires every `(..., std.Tape)` VM fuzz test to carry `@tag("fuzz")`."""
    blood_files = _iter_library_blood_files(root) + sorted((root / "tests").glob("*.blood"))
    for path in blood_files:
        no_comments, masked = mask_blood_for_fuzz_scan(path.read_text(encoding="utf-8"))
        rel = path.relative_to(root).as_posix()
        for m in TEST_DECL_RE.finditer(masked):
            params = extract_balanced_parens(masked, m.end() - 1)
            if not re.search(r"\bstd\s*\.\s*Tape\b", params):
                continue
            kw_start = m.start("kw")
            attrs = iter_preceding_attrs(masked, kw_start)
            if not _has_fuzz_tag(attrs, no_comments):
                lineno = masked.count("\n", 0, kw_start) + 1
                errors.append(f'{rel}:{lineno}: VM tape fuzz test missing `@tag("fuzz")` attribute')


def check_examples_coverage(errors: list[str], root: pathlib.Path = ROOT) -> None:
    """Requires every numbered example in `examples/` to be asserted in `scripts/verify-examples.sh`."""
    verify_sh = (root / "scripts" / "verify-examples.sh").read_text(encoding="utf-8")
    ex_files = sorted((root / "examples").glob("[0-9][0-9]_*.blood"))
    if not ex_files:
        errors.append("examples/: no numbered example files found")
        return
    for path in ex_files:
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
        m = re.search(r"(?m)^\s*namespace\s+([a-zA-Z0-9_.]+)", code)
        if not m:
            errors.append(f"examples/{path.name}: missing `namespace` declaration")
            continue
        entry = f"{m.group(1)}.main"
        if f'run_and_assert "{entry}"' not in verify_sh:
            errors.append(f"examples/{path.name}: `{entry}` not asserted in scripts/verify-examples.sh")


def main(root: pathlib.Path = ROOT) -> int:
    errors: list[str] = []
    check_manifest_contracts(errors, root)
    check_library_purity_and_layering(errors, root)
    check_pure_services(errors, root)
    check_benchmarks_and_lint_sync(errors, root)
    check_fuzz_tags(errors, root)
    check_examples_coverage(errors, root)

    if errors:
        for e in errors:
            print(f"[check-arch] error: {e}", file=sys.stderr)
        return 1

    print(
        '[check-arch] ok (caps: [], 0 FFI/std.Unsafe, lexicon: true, pure services Localizer+DataProvider+Mf2Functions, '
        'subfolder core layering, WASM budget, bench --entry sync, @tag("fuzz"), examples isolation)'
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
