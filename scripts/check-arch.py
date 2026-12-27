#!/usr/bin/env python3
"""Deterministic Blood 0.0.25 package architecture, purity, layering, benchmark, fuzz-tag, and examples sensor."""

from __future__ import annotations

import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

CORE_MODULES = {
    "i18n.blood", "locale.blood", "locale_tables.blood", "locale_data.blood", "negotiate.blood",
    "plural.blood", "plural_operands.blood", "number.blood", "number_parse.blood", "currency.blood",
    "units.blood", "datetime.blood", "datetime_data.blood", "relative_time.blood",
    "display_names.blood", "display_names_data.blood", "list.blood",
}
MESSAGE_MODULES = {
    "message.blood", "message_parts.blood", "mf2.blood", "mf2_builtins.blood",
    "mf2_eval.blood", "catalog.blood", "catalog_audit.blood", "translator.blood",
}

FORBIDDEN_CORE_RE = re.compile(
    r"\b(?:MessagePart|MessageArg|Catalog|CatalogAudit|Translator|"
    r"format_message|format_mf2|parts_to_html)\b|"
    r"\bhtml\s*\.|\b(?:import|use)\s+html\b|\bstd\s*\.\s*json\s*\."
)
FORBIDDEN_LIB_PATTERNS = (
    (re.compile(r"\bstd\s*\.\s*Unsafe\b|\bunsafe\b"), "forbidden `std.Unsafe`/`unsafe` in pure-Blood library"),
    (
        re.compile(
            r"\bextern\s+service\b|\bffi\s*:|\bstd\s*\.\s*ffi\s*\.|\bstd\s*\.\s*os\s*\.|"
            r"@\s*(?:export|c_fn)\b|\b__BLOOD_CSTR__\b"
        ),
        "forbidden FFI (`extern service`, `std.ffi.*`, `std.os.*`, `@export`, `@c_fn`, `c\"...\"`) in pure-Blood library",
    ),
    (re.compile(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b"), "benchmarks allowed only in tests/bench_tests.blood"),
    (
        re.compile(r"\bstd\s*\.\s*sys\s*\.\s*(?!EnvMap\b)[A-Za-z_][A-Za-z0-9_]*"),
        "forbidden host service `std.sys.*` in `caps: []` library (only pure data `std.sys.EnvMap` is permitted)",
    ),
)

REQUIRED_DOS_CONSTANTS = (
    "MAX_LOCALE_TAG_LEN", "MAX_ACCEPT_LANGUAGE_LEN", "MAX_ACCEPT_LANGUAGE_ITEMS",
    "MAX_TEMPLATE_LEN", "MAX_TEMPLATE_DEPTH", "MAX_TEMPLATE_BRANCHES",
    "MAX_MF2_DECLS", "MAX_MF2_SELECTORS", "MAX_VARIANT_COUNT", "MAX_NUMBER_PARSE_LEN",
    "MAX_JSON_CATALOG_LEN", "MAX_JSON_CATALOG_DEPTH", "MAX_JSON_CATALOG_KEYS",
)


def _find_non_priv_bench(code: str) -> re.Match[str] | None:
    for m in re.finditer(r"\b(?:(priv|pub)\s+)?fn\s+bench_", code):
        if m.group(1) != "priv":
            return m
    return None


def _lex_raw_string(src: str, i: int, out: list[str], str_mode: str) -> int:
    """Consumes `r\"...\"` or `r#\"...\"#` if present at `i`, returning new index or -1."""
    n = len(src)
    prev = src[i - 1] if i > 0 else " "
    if prev.isalnum() or prev == "_":
        return -1
    j = i + 1
    hashes = 0
    while j < n and src[j] == "#":
        hashes += 1
        j += 1
    if j >= n or src[j] != '"':
        return -1
    closing = '"' + ("#" * hashes)
    end = src.find(closing, j + 1)
    stop = n if end == -1 else end + len(closing)
    if str_mode == "keep":
        out.append(src[i:stop])
    elif str_mode == "single":
        nl = src[i:stop].count("\n")
        out.append(src[i:stop] if nl == 0 else '""' + ("\n" * nl) + '""')
    else:
        out.extend("\n" for c in src[i:stop] if c == "\n")
        out.append(" ")
    return stop


def _lex_blood_segment(src: str, start: int, stop_on_rbrace: bool, str_mode: str, out: list[str]) -> int:
    """Lexes Blood source, stripping comments (and strings per `str_mode`: strip, keep, or single-line)."""
    n = len(src)
    i = start
    brace_depth = 0
    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""
        if stop_on_rbrace:
            if ch == "{":
                brace_depth += 1
            elif ch == "}":
                if brace_depth == 0:
                    return i + 1
                brace_depth -= 1
        if ch == "/" and nxt == "/":
            i += 2
            while i < n and src[i] != "\n":
                i += 1
            continue
        if ch == "/" and nxt == "*":
            depth = 1
            i += 2
            while i < n and depth > 0:
                if src[i] == "/" and i + 1 < n and src[i + 1] == "*":
                    depth += 1
                    i += 2
                elif src[i] == "*" and i + 1 < n and src[i + 1] == "/":
                    depth -= 1
                    i += 2
                else:
                    if src[i] == "\n":
                        out.append("\n")
                    i += 1
            out.append(" ")
            continue
        if ch == "'":
            j = i + 1
            if j < n and src[j] == "\\" and j + 1 < n:
                j += 2
                if src[j - 1] == "u" and j < n and src[j] == "{":
                    while j < n and src[j] not in ("}", "\n"):
                        j += 1
                    if j < n and src[j] == "}":
                        j += 1
                elif src[j - 1] == "x":
                    while j < n and src[j] in "0123456789abcdefABCDEF":
                        j += 1
            elif j < n and src[j] not in ("'", "\n"):
                j += 1
            if j < n and src[j] == "'":
                j += 1
                out.append(" " if str_mode == "strip" else src[i:j])
                i = j
                continue
        if ch == "r" and nxt in ("#", '"'):
            after = _lex_raw_string(src, i, out, str_mode)
            if after != -1:
                i = after
                continue
        if ch in ("b", "c") and nxt == '"':
            prev = src[i - 1] if i > 0 else " "
            if not (prev.isalnum() or prev == "_"):
                s_start = i
                i += 2
                while i < n:
                    if src[i] == "\\" and i + 1 < n:
                        if str_mode == "strip" and src[i + 1] == "\n":
                            out.append("\n")
                        i += 2
                    elif src[i] == '"':
                        i += 1
                        break
                    else:
                        if str_mode == "strip" and src[i] == "\n":
                            out.append("\n")
                        i += 1
                if str_mode == "keep":
                    out.append(src[s_start:i])
                elif str_mode == "single":
                    nl = src[s_start:i].count("\n")
                    out.append(src[s_start:i] if nl == 0 else '""' + ("\n" * nl) + '""')
                else:
                    out.append(" __BLOOD_CSTR__ " if ch == "c" else " ")
                continue
        if ch == '"':
            keep = str_mode != "strip"
            target = [] if str_mode == "single" else out
            target.append('"' if keep else " ")
            i += 1
            while i < n:
                c = src[i]
                c_nxt = src[i + 1] if i + 1 < n else ""
                if c == "\\" and i + 1 < n:
                    if keep:
                        target.append(src[i : i + 2])
                    elif c_nxt == "\n":
                        target.append("\n")
                    i += 2
                elif c == '"':
                    target.append('"' if keep else " ")
                    i += 1
                    break
                elif c == "$" and c_nxt == "$":
                    if keep:
                        target.append("$$")
                    i += 2
                elif c == "$" and c_nxt == "{":
                    target.append("${" if keep else " ")
                    i = _lex_blood_segment(src, i + 2, True, "keep" if keep else "strip", target)
                    target.append("}" if keep else " ")
                elif c == "$" and (c_nxt.isalpha() or c_nxt == "_"):
                    j = i + 1
                    while j < n and (src[j].isalnum() or src[j] == "_"):
                        j += 1
                    target.append(src[i:j] if keep else " " + src[i + 1 : j] + " ")
                    i = j
                else:
                    if keep:
                        target.append(c)
                    elif c == "\n":
                        target.append("\n")
                    i += 1
            if str_mode == "single":
                chunk = "".join(target)
                nl = chunk.count("\n")
                out.append(chunk if nl == 0 else '""' + ("\n" * nl) + '""')
            continue
        out.append(ch)
        i += 1
    return i


def strip_blood_comments_and_strings(src: str) -> str:
    """Strips comments and string literal bodies while preserving `${...}`/`$ident` code and newlines."""
    out: list[str] = []
    _lex_blood_segment(src, 0, False, "strip", out)
    return "".join(out)

def strip_blood_comments_only(src: str) -> str:
    out: list[str] = []
    _lex_blood_segment(src, 0, False, "keep", out)
    return "".join(out)

def strip_blood_comments_and_multiline_strings(src: str) -> str:
    out: list[str] = []
    _lex_blood_segment(src, 0, False, "single", out)
    return "".join(out)

def extract_lint_dead(path: pathlib.Path) -> tuple[list[str], list[str]] | None:
    if not path.is_file(): return None
    lines = path.read_text(encoding="utf-8").splitlines()
    idx = next((i for i, l in enumerate(lines) if l.lstrip().startswith("blood lint --dead")), -1)
    if idx == -1: return None
    parts: list[str] = []
    while idx < len(lines):
        raw = lines[idx].rstrip()
        cont = raw.endswith("\\")
        parts.append(raw[:-1] if cont else raw)
        if not cont: break
        idx += 1
    tokens, entries, targets, i = " ".join(parts).partition("blood lint --dead")[2].split(), [], [], 0
    while i < len(tokens):
        if tokens[i] == "--entry" and i + 1 < len(tokens): entries.append(tokens[i + 1]); i += 2
        elif tokens[i].startswith("--entry="): entries.append(tokens[i].split("=", 1)[1]); i += 1
        elif tokens[i].startswith("-"): i += 1
        else: targets.append(tokens[i]); i += 1
    return entries, targets

def check_manifest_contracts(errors: list[str]) -> None:
    pkg = strip_blood_comments_only((ROOT / "package.blood").read_text(encoding="utf-8"))
    ex_pkg = strip_blood_comments_only((ROOT / "examples" / "package.blood").read_text(encoding="utf-8"))
    i18n_src = strip_blood_comments_only((ROOT / "i18n.blood").read_text(encoding="utf-8"))
    verify_ex = (ROOT / "scripts" / "verify-examples.sh").read_text(encoding="utf-8")
    verify_wasm = (ROOT / "scripts" / "verify-wasm.sh").read_text(encoding="utf-8")
    pkg_caps = [m.group(1).strip() for m in re.finditer(r"\bcaps\s*:\s*\[([^\]]*)\]", pkg)]
    if not pkg_caps or any(c != "" for c in pkg_caps): errors.append("package.blood must declare only `caps: []` (zero root or dep capabilities)")
    if re.search(r"\btest_caps\s*:\s*\[\s*[^\]]+", pkg): errors.append("package.blood must not grant non-empty `test_caps`")
    if re.search(r"\b(?:grants\s*:|ffi\s*:|allow_ffi\b|allow_callbacks\b)", pkg): errors.append("package.blood must not declare `grants`, `ffi`, `allow_ffi`, or `allow_callbacks`")
    ex_caps = [m.group(1).strip() for m in re.finditer(r"\bcaps\s*:\s*\[([^\]]*)\]", ex_pkg)]
    if ".Stdio" not in ex_caps or any(c not in ("", ".Stdio") for c in ex_caps): errors.append("examples/package.blood must declare only `caps: [.Stdio]`")
    if re.search(r"\b(?:grants\s*:|ffi\s*:|allow_ffi\b|allow_callbacks\b)", ex_pkg): errors.append("examples/package.blood must not declare `grants`, `ffi`, `allow_ffi`, or `allow_callbacks`")
    if not re.search(r'source\s*:\s*\.Path\s*\{\s*path\s*:\s*"\.\."\s*\}', ex_pkg): errors.append('examples/package.blood must depend on i18n via `source: .Path { path: ".." }`')
    m_pkg_ver, m_pkg_tc = re.search(r'version\s*:\s*"([^"]+)"', pkg), re.search(r'toolchain\s*:\s*"([^"]+)"', pkg)
    m_ex_ver, m_ex_tc = re.search(r'version\s*:\s*"([^"]+)"', ex_pkg), re.search(r'toolchain\s*:\s*"([^"]+)"', ex_pkg)
    m_i18n_ver = re.search(r'pub\s+const\s+VERSION\s*:\s*str\s*=\s*"([^"]+)"', i18n_src)
    if not m_pkg_ver or not m_i18n_ver or m_pkg_ver.group(1) != m_i18n_ver.group(1): errors.append("version mismatch between package.blood and i18n.blood")
    if not m_pkg_ver or not m_ex_ver or m_pkg_ver.group(1) != m_ex_ver.group(1): errors.append("version mismatch between package.blood and examples/package.blood")
    if not m_pkg_tc or not m_ex_tc or m_pkg_tc.group(1) != m_ex_tc.group(1): errors.append("toolchain mismatch between package.blood and examples/package.blood")
    if m_pkg_tc:
        tc_pin = f'toolchain: "{m_pkg_tc.group(1)}"'
        if tc_pin not in verify_ex: errors.append(f"scripts/verify-examples.sh: missing synced `{tc_pin}`")
        if tc_pin not in verify_wasm: errors.append(f"scripts/verify-wasm.sh: missing synced `{tc_pin}`")
    if m_pkg_ver and (ver_pin := f'version: "{m_pkg_ver.group(1)}"') not in verify_wasm:
        errors.append(f"scripts/verify-wasm.sh: missing synced `{ver_pin}`")


def check_library_purity_and_layering(errors: list[str]) -> None:
    lib_files = [p for p in sorted(ROOT.glob("*.blood")) if p.name != "package.blood"]
    for path in lib_files:
        if path.name not in CORE_MODULES and path.name not in MESSAGE_MODULES:
            errors.append(f"{path.name}: unclassified root module (add to CORE_MODULES or MESSAGE_MODULES)")
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
        if not re.search(r"(?m)^\s*namespace\s+i18n\b", code):
            errors.append(f"{path.name}: root library module must declare `namespace i18n`")
        for pat, msg in FORBIDDEN_LIB_PATTERNS:
            m = pat.search(code)
            if m:
                lineno = code.count("\n", 0, m.start()) + 1
                errors.append(f"{path.name}:{lineno}: {msg}")
        if bm := _find_non_priv_bench(code):
            lineno = code.count("\n", 0, bm.start()) + 1
            errors.append(f"{path.name}:{lineno}: benchmarks allowed only in tests/bench_tests.blood")
        if path.name in CORE_MODULES:
            m = FORBIDDEN_CORE_RE.search(code)
            if m:
                lineno = code.count("\n", 0, m.start()) + 1
                errors.append(
                    f"{path.name}:{lineno}: core-layer violation (`{m.group(0)}` belongs to message/catalog layer)"
                )

    i18n_code = strip_blood_comments_and_strings((ROOT / "i18n.blood").read_text(encoding="utf-8"))
    for const_name in REQUIRED_DOS_CONSTANTS:
        if not re.search(rf"\bpub\s+const\s+{const_name}\b", i18n_code):
            errors.append(f"i18n.blood: missing required DoS bound constant `{const_name}`")

    parts_code = strip_blood_comments_and_strings((ROOT / "message_parts.blood").read_text(encoding="utf-8"))
    if not re.search(r"\bhtml\s*\.\s*Url\s*\.\s*parse\b", parts_code):
        errors.append("message_parts.blood: must validate anchor URLs via `html.Url.parse`")


def check_benchmarks_and_lint_sync(errors: list[str]) -> None:
    bench_file = ROOT / "tests" / "bench_tests.blood"
    if not bench_file.is_file():
        errors.append("tests/bench_tests.blood is missing")
        return

    for path in sorted((ROOT / "tests").glob("*.blood")):
        if path.name == "bench_tests.blood":
            continue
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
        if re.search(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b", code) or _find_non_priv_bench(code):
            errors.append(f"tests/{path.name}: benchmarks must live only in tests/bench_tests.blood")

    bench_code = strip_blood_comments_and_strings(bench_file.read_text(encoding="utf-8"))
    bench_names: set[str] = set()
    for m in re.finditer(r"(?m)^\s*(?:(priv|pub)\s+)?fn\s+([a-zA-Z0-9_]+)\s*\(([^)]*)\)", bench_code):
        vis, name, params = m.group(1), m.group(2), m.group(3)
        if vis != "priv" and (name.startswith("bench_") or re.search(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b", params)):
            bench_names.add(name)
    if not bench_names:
        errors.append("tests/bench_tests.blood: no benchmark functions found")
        return
    expected = {f"i18n.{name}" for name in bench_names}

    gate_lint = extract_lint_dead(ROOT / "scripts" / "gate.sh")
    hook_lint = extract_lint_dead(ROOT / ".githooks" / "pre-commit")
    if gate_lint is None or hook_lint is None:
        errors.append("missing `blood lint --dead` invocation in scripts/gate.sh or .githooks/pre-commit")
        return
    if gate_lint != hook_lint:
        errors.append("`scripts/gate.sh` and `.githooks/pre-commit` differ in `blood lint --dead` flags")

    gate_entries = gate_lint[0]
    if len(gate_entries) != len(set(gate_entries)):
        errors.append("duplicate `--entry` flags in `blood lint --dead`")
    missing = sorted(expected - set(gate_entries))
    extra = sorted(set(gate_entries) - expected)
    if missing:
        errors.append(f"benchmarks missing from `blood lint --dead --entry`: {', '.join(missing)}")
    if extra:
        errors.append(f"stale `blood lint --dead --entry` flags not in tests/bench_tests.blood: {', '.join(extra)}")


def _extract_balanced_parens(text: str, open_idx: int) -> str:
    depth, j, n = 0, open_idx, len(text)
    while j < n:
        ch = text[j]
        if ch == "r" and j + 1 < n and text[j + 1] in ("#", '"') and (after := _lex_raw_string(text, j, [], "keep")) != -1:
            j = after; continue
        if ch == '"':
            j += 1
            while j < n:
                if text[j] == "\\" and j + 1 < n: j += 2
                elif text[j] == '"': j += 1; break
                else: j += 1
            continue
        if ch == "'" and j + 2 < n and text[j + 1] != "'" and text[j + 2] == "'":
            j += 3; continue
        if ch == "(": depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0: return text[open_idx + 1 : j]
        j += 1
    return ""


def _preceding_attrs(text: str, pos: int) -> str:
    i = pos
    while i > 0:
        j = i
        while j > 0 and text[j - 1].isspace(): j -= 1
        if j == 0: break
        if text[j - 1] == ")":
            depth, k = 1, j - 2
            while k >= 0 and depth > 0:
                c = text[k]
                if c == ")": depth += 1
                elif c == "(": depth -= 1
                elif c == '"':
                    k -= 1
                    while k >= 0:
                        if text[k] == '"':
                            bs = 0
                            while k - 1 - bs >= 0 and text[k - 1 - bs] == "\\": bs += 1
                            if bs % 2 == 0: break
                        k -= 1
                elif c == "'" and k >= 3 and text[k - 3] == "'" and text[k - 2] == "\\":
                    k -= 3
                elif c == "'" and k >= 2 and text[k - 2] == "'":
                    k -= 2
                k -= 1
            if depth != 0: break
            j = k + 1
            while j > 0 and text[j - 1].isspace(): j -= 1
        k = j
        while k > 0 and (text[k - 1].isalnum() or text[k - 1] == "_"): k -= 1
        if k > 0 and k < j and text[k - 1] == "@":
            i = k - 1; continue
        break
    return text[i:pos]


def _has_fuzz_tag(attrs: str) -> bool:
    for tm in re.finditer(r"@tag\s*\(", attrs):
        args = _extract_balanced_parens(attrs, tm.end() - 1)
        if re.search(r'(?<!\\)"fuzz"|r(#*)"fuzz"\1', args):
            return True
    return False


def check_fuzz_tags(errors: list[str]) -> None:
    test_decl_re = re.compile(
        r'(?m)^[ \t]*(?:(?:@[a-zA-Z_][a-zA-Z0-9_]*(?:\((?:[^()"\n]|"(?:\\.|[^"\\])*")*\))?|\))[ \t]*)*'
        r'(?P<kw>test)\s+(?:"(?:\\.|[^"\\])*"|r(#*)"[^"\n]*"\2)\s*\('
    )
    blood_files = [p for p in sorted(ROOT.glob("*.blood")) if p.name != "package.blood"] + sorted(
        (ROOT / "tests").glob("*.blood")
    )
    for path in blood_files:
        clean = strip_blood_comments_and_multiline_strings(path.read_text(encoding="utf-8"))
        rel = path.relative_to(ROOT).as_posix()
        for m in test_decl_re.finditer(clean):
            params = _extract_balanced_parens(clean, m.end() - 1)
            if not re.search(r"\bstd\s*\.\s*Tape\b", params):
                continue
            kw_start = m.start("kw")
            if not _has_fuzz_tag(_preceding_attrs(clean, kw_start)):
                lineno = clean.count("\n", 0, kw_start) + 1
                errors.append(f"{rel}:{lineno}: VM tape fuzz test missing `@tag(\"fuzz\")` attribute")


def check_examples_coverage(errors: list[str]) -> None:
    verify_sh = (ROOT / "scripts" / "verify-examples.sh").read_text(encoding="utf-8")
    ex_files = sorted((ROOT / "examples").glob("[0-9][0-9]_*.blood"))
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


def main() -> int:
    errors: list[str] = []
    check_manifest_contracts(errors)
    check_library_purity_and_layering(errors)
    check_benchmarks_and_lint_sync(errors)
    check_fuzz_tags(errors)
    check_examples_coverage(errors)

    if errors:
        for e in errors:
            print(f"[check-arch] error: {e}", file=sys.stderr)
        return 1

    print("[check-arch] ok (caps: [], 0 FFI/std.Unsafe, core layering, bench --entry sync, @tag(\"fuzz\"), examples isolation)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
