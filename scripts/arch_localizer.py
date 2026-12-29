"""Pure-Blood `service i18n.Localizer` purity and layering validator."""

from __future__ import annotations

import pathlib
import re

from blood_lexer import extract_balanced_parens_span, strip_blood_comments_and_strings

SKIP_LIB_DIRS = {"tests", "examples", ".git", ".blood", "dist"}

REQUIRED_LOCALIZER_LAYERS = (
    "Localizer.Catalog",
    "Localizer.Static",
    "Localizer.Keys",
    "Localizer.Pseudo",
)

SERVICE_LOCALIZER_RE = re.compile(r"\b(?:(pub|priv)\s+)?service\s+(?:i18n\s*\.\s*)?Localizer\b")
LAYER_DECL_RE = re.compile(
    r"\blayer\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*\.\s*[A-Za-z_][A-Za-z0-9_]*)*)"
)
LOCALIZER_TARGET_RE = re.compile(r"(?:i18n\s*\.\s*)?Localizer\b")
NEEDS_CLAUSE_RE = re.compile(r"\bneeds\s*\{")


def _extract_balanced_braces_span(text: str, open_idx: int) -> tuple[int, int]:
    """Returns `(inner_start, inner_end)` inside balanced `{...}` at `open_idx`, or `(-1, -1)`."""
    if open_idx < 0 or open_idx >= len(text) or text[open_idx] != "{":
        return -1, -1
    depth = 0
    i = open_idx
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return open_idx + 1, i
        i += 1
    return -1, -1


def _validate_needs_clauses(
    code: str,
    start: int,
    end: int,
    rel: str,
    context_label: str,
    errors: list[str],
) -> None:
    """Rejects any `needs { ... }` clause in `code[start:end]` naming a service other than `Localizer`."""
    for nm in NEEDS_CLAUSE_RE.finditer(code, start, end):
        open_brace = nm.end() - 1
        c_start, c_end = _extract_balanced_braces_span(code, open_brace)
        lineno = code.count("\n", 0, nm.start()) + 1
        if c_start == -1:
            errors.append(f"{rel}:{lineno}: unclosed `needs {{ ... }}` clause in {context_label}")
            continue
        raw_clause = code[c_start:c_end]
        for raw_item in raw_clause.split(","):
            svc = re.sub(r"\s+", "", raw_item)
            if svc and svc not in ("Localizer", "i18n.Localizer"):
                errors.append(
                    f"{rel}:{lineno}: {context_label} must remain pure `caps: []` "
                    f"(forbidden service `{svc}` in `needs {{ ... }}`; only `Localizer` is allowed)"
                )


def _skip_ws(text: str, idx: int) -> int:
    n = len(text)
    while idx < n and text[idx].isspace():
        idx += 1
    return idx


def _parse_localizer_layers(code: str, rel: str, errors: list[str]) -> set[str]:
    """Finds all `layer ... : Localizer` declarations in `code` and checks their `needs` clauses."""
    found_layers: set[str] = set()
    for lm in LAYER_DECL_RE.finditer(code):
        layer_name = re.sub(r"\s+", "", lm.group(1))
        pos = _skip_ws(code, lm.end())
        if pos < len(code) and code[pos] == "(":
            _, p_end = extract_balanced_parens_span(code, pos)
            if p_end == -1:
                continue
            pos = _skip_ws(code, p_end + 1)
        if pos >= len(code) or code[pos] != ":":
            continue
        pos = _skip_ws(code, pos + 1)
        tm = LOCALIZER_TARGET_RE.match(code, pos)
        if not tm:
            continue
        found_layers.add(layer_name)
        header_pos = _skip_ws(code, tm.end())

        # Check optional `needs { ... }` in layer header before the layer body `{ ... }`.
        while header_pos < len(code):
            nm = NEEDS_CLAUSE_RE.match(code, header_pos)
            if nm:
                c_start, c_end = _extract_balanced_braces_span(code, nm.end() - 1)
                if c_start == -1:
                    lineno = code.count("\n", 0, nm.start()) + 1
                    errors.append(f"{rel}:{lineno}: unclosed `needs {{ ... }}` on `layer {layer_name}`")
                    header_pos = len(code)
                    break
                _validate_needs_clauses(
                    code, nm.start(), c_end + 1, rel, f"layer `{layer_name}`", errors
                )
                header_pos = _skip_ws(code, c_end + 1)
                continue
            if code[header_pos] == "{":
                b_start, b_end = _extract_balanced_braces_span(code, header_pos)
                if b_start != -1:
                    _validate_needs_clauses(
                        code, b_start, b_end, rel, f"layer `{layer_name}`", errors
                    )
                break
            header_pos += 1
    return found_layers


def check_localizer_purity(errors: list[str], root: pathlib.Path) -> None:
    """Enforces `service Localizer` declarations, built-in layers, and pure `needs` clauses."""
    localizer_path = root / "catalog" / "localizer.blood"
    if not localizer_path.is_file():
        errors.append("catalog/localizer.blood is missing")
        return

    saw_pub_service = False
    found_builtin_layers: set[str] = set()

    for path in sorted(root.rglob("*.blood")):
        rel_path = path.relative_to(root)
        rel = rel_path.as_posix()
        if rel == "package.blood" or any(part in SKIP_LIB_DIRS for part in rel_path.parts):
            continue
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))

        for sm in SERVICE_LOCALIZER_RE.finditer(code):
            if rel == "catalog/localizer.blood" and sm.group(1) == "pub":
                saw_pub_service = True
            brace_idx = code.find("{", sm.end())
            if brace_idx != -1:
                b_start, b_end = _extract_balanced_braces_span(code, brace_idx)
                if b_start != -1:
                    _validate_needs_clauses(
                        code, sm.end(), b_end, rel, "service `Localizer`", errors
                    )

        layers_here = _parse_localizer_layers(code, rel, errors)
        if rel == "catalog/localizer.blood":
            found_builtin_layers.update(layers_here)

    if not saw_pub_service:
        errors.append("catalog/localizer.blood: missing `pub service Localizer` declaration")
    for req_layer in REQUIRED_LOCALIZER_LAYERS:
        if req_layer not in found_builtin_layers:
            errors.append(
                f"catalog/localizer.blood: missing required built-in layer `{req_layer}: Localizer`"
            )
