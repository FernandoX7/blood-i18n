"""Pure-Blood `Localizer`, `DataProvider`, and `Mf2Functions` service purity and layering validator."""

from __future__ import annotations

import pathlib
import re

from blood_lexer import extract_balanced_parens_span, strip_blood_comments_and_strings

SKIP_LIB_DIRS = {"tests", "examples", "tools", ".git", ".blood", "dist"}

REQUIRED_LOCALIZER_LAYERS = (
    "Localizer.Catalog",
    "Localizer.CatalogWithProviders",
    "Localizer.CatalogWithFunctions",
    "Localizer.Static",
    "Localizer.StaticWithData",
    "Localizer.Keys",
    "Localizer.Pseudo",
)
REQUIRED_DATA_PROVIDER_LAYERS = (
    "DataProvider.Baked",
    "DataProvider.Blob",
)
REQUIRED_MF2_FUNCTIONS_LAYERS = (
    "Mf2Functions.Empty",
    "Mf2Functions.Registry",
)

# Pure algebraic library services, their canonical files, built-in layers, and allowed `needs` targets.
PURE_SERVICE_SPECS: dict[str, dict[str, object]] = {
    "Localizer": {
        "file": "pkg/i18n/catalog/localizer.blood",
        "layer_files": ("pkg/i18n/catalog/localizer.blood", "pkg/i18n/catalog/localizer_layers.blood"),
        "required_layers": REQUIRED_LOCALIZER_LAYERS,
        "allowed_needs": frozenset({
            "Localizer", "i18n.Localizer",
            "DataProvider", "i18n.DataProvider",
            "Mf2Functions", "i18n.Mf2Functions",
        }),
    },
    "DataProvider": {
        "file": "pkg/i18n/data/provider.blood",
        "required_layers": REQUIRED_DATA_PROVIDER_LAYERS,
        "allowed_needs": frozenset({"DataProvider", "i18n.DataProvider"}),
    },
    "Mf2Functions": {
        "file": "pkg/i18n/mf2/mf2_functions.blood",
        "required_layers": REQUIRED_MF2_FUNCTIONS_LAYERS,
        "allowed_needs": frozenset({
            "Mf2Functions", "i18n.Mf2Functions",
            "DataProvider", "i18n.DataProvider",
        }),
    },
}

COMPANION_LAYER_SPECS: dict[tuple[str, str, str], frozenset[str]] = {
    ("pkg/i18n_time/mf2_zoned.blood", "ZonedFunctions", "i18n.Mf2Functions"): frozenset({
        "Mf2Functions", "i18n.Mf2Functions", "DataProvider", "i18n.DataProvider",
    }),
    ("pkg/i18n_http/middleware.blood", "LocalizedHeadersApp", "http.App"): frozenset({"http.App"}),
}

SERVICE_DECL_RE = re.compile(
    r"\b(?:(pub|priv)\s+)?service\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*\.\s*[A-Za-z_][A-Za-z0-9_]*)*)\b"
)
LAYER_DECL_RE = re.compile(
    r"\blayer\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*\.\s*[A-Za-z_][A-Za-z0-9_]*)*)"
)
TARGET_SVC_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_]*(?:\s*\.\s*[A-Za-z_][A-Za-z0-9_]*)*)\b")
NEEDS_CLAUSE_RE = re.compile(r"\bneeds\s*\{")


def _norm_svc(raw: str) -> str:
    compact = re.sub(r"\s+", "", raw)
    return compact[5:] if compact.startswith("i18n.") else compact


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
    allowed_needs: frozenset[str],
    errors: list[str],
) -> None:
    """Rejects any `needs { ... }` clause in `code[start:end]` naming a service outside `allowed_needs`."""
    allowed_display = ", ".join(sorted(s for s in allowed_needs if not s.startswith("i18n.")))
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
            if svc and svc not in allowed_needs:
                errors.append(
                    f"{rel}:{lineno}: {context_label} must remain pure `caps: []` "
                    f"(forbidden service `{svc}` in `needs {{ ... }}`; allowed: `{allowed_display}`)"
                )


def _skip_ws(text: str, idx: int) -> int:
    n = len(text)
    while idx < n and text[idx].isspace():
        idx += 1
    return idx


def _parse_service_layers(
    code: str,
    rel: str,
    target_services: set[str],
    check_unknown: bool,
    errors: list[str],
    companion_specs: dict[tuple[str, str, str], frozenset[str]] | None = None,
    seen_companion: set[tuple[str, str, str]] | None = None,
) -> dict[str, set[str]]:
    """Finds all `layer ... : <Service>` declarations in `code` and validates their `needs` clauses."""
    found: dict[str, set[str]] = {name: set() for name in target_services}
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
        tm = TARGET_SVC_RE.match(code, pos)
        if not tm:
            continue
        raw_target = re.sub(r"\s+", "", tm.group(1))
        norm_target = _norm_svc(raw_target)
        comp_key = (rel, layer_name, raw_target)
        allowed_needs: frozenset[str] | None = None
        if companion_specs is not None and comp_key in companion_specs:
            allowed_needs = companion_specs[comp_key]
            if seen_companion is not None:
                seen_companion.add(comp_key)
        elif norm_target not in PURE_SERVICE_SPECS:
            if check_unknown:
                lineno = code.count("\n", 0, lm.start()) + 1
                errors.append(
                    f"{rel}:{lineno}: layer `{layer_name}` targets forbidden non-library service `{raw_target}`"
                )
            continue
        elif norm_target not in target_services:
            continue
        else:
            found[norm_target].add(layer_name)
            allowed_needs = PURE_SERVICE_SPECS[norm_target]["allowed_needs"]  # type: ignore[assignment]

        header_pos = _skip_ws(code, tm.end())

        while header_pos < len(code):
            nm = NEEDS_CLAUSE_RE.match(code, header_pos)
            if nm:
                c_start, c_end = _extract_balanced_braces_span(code, nm.end() - 1)
                if c_start == -1:
                    lineno = code.count("\n", 0, nm.start()) + 1
                    errors.append(f"{rel}:{lineno}: unclosed `needs {{ ... }}` on `layer {layer_name}`")
                    break
                _validate_needs_clauses(
                    code, nm.start(), c_end + 1, rel, f"layer `{layer_name}`", allowed_needs, errors
                )
                header_pos = _skip_ws(code, c_end + 1)
                continue
            if code[header_pos] == "{":
                b_start, b_end = _extract_balanced_braces_span(code, header_pos)
                if b_start != -1:
                    _validate_needs_clauses(
                        code, b_start, b_end, rel, f"layer `{layer_name}`", allowed_needs, errors
                    )
                break
            header_pos += 1
    return found


def _check_services(
    errors: list[str],
    root: pathlib.Path,
    service_names: tuple[str, ...],
    check_unknown: bool,
) -> None:
    target_set = set(service_names)
    missing_files: set[str] = set()
    for name in service_names:
        canon_file = str(PURE_SERVICE_SPECS[name]["file"])
        if not (root / canon_file).is_file():
            errors.append(f"{canon_file} is missing")
            missing_files.add(name)

    saw_pub: dict[str, bool] = {name: False for name in service_names}
    found_builtin: dict[str, set[str]] = {name: set() for name in service_names}

    core_root = root / "pkg" / "i18n"
    scan_root = core_root if core_root.is_dir() else root
    for path in sorted(scan_root.rglob("*.blood")):
        rel_local = path.relative_to(scan_root)
        rel = path.relative_to(root).as_posix()
        if rel_local.as_posix() == "package.blood" or any(part in SKIP_LIB_DIRS for part in rel_local.parts):
            continue
        code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))

        for sm in SERVICE_DECL_RE.finditer(code):
            vis = sm.group(1)
            raw_name = re.sub(r"\s+", "", sm.group(2))
            norm_name = _norm_svc(raw_name)
            if norm_name not in PURE_SERVICE_SPECS:
                if check_unknown:
                    lineno = code.count("\n", 0, sm.start()) + 1
                    errors.append(f"{rel}:{lineno}: unexpected library service `{raw_name}`")
                continue
            if norm_name not in target_set:
                continue
            spec = PURE_SERVICE_SPECS[norm_name]
            if rel == spec["file"] and vis == "pub":
                saw_pub[norm_name] = True
            brace_idx = code.find("{", sm.end())
            if brace_idx != -1:
                b_start, b_end = _extract_balanced_braces_span(code, brace_idx)
                if b_start != -1:
                    allowed_needs: frozenset[str] = spec["allowed_needs"]  # type: ignore[assignment]
                    _validate_needs_clauses(
                        code, sm.end(), b_end, rel, f"service `{norm_name}`", allowed_needs, errors
                    )

        layers_here = _parse_service_layers(code, rel, target_set, check_unknown, errors)
        for name in service_names:
            spec = PURE_SERVICE_SPECS[name]
            layer_files = spec.get("layer_files", (spec["file"],))
            if rel in layer_files:  # type: ignore[operator]
                found_builtin[name].update(layers_here[name])

    for name in service_names:
        if name in missing_files:
            continue
        canon_file = str(PURE_SERVICE_SPECS[name]["file"])
        if not saw_pub[name]:
            errors.append(f"{canon_file}: missing `pub service {name}` declaration")
        for req_layer in PURE_SERVICE_SPECS[name]["required_layers"]:  # type: ignore[attr-defined]
            if req_layer not in found_builtin[name]:
                errors.append(f"{canon_file}: missing required built-in layer `{req_layer}: {name}`")


def check_localizer_purity(errors: list[str], root: pathlib.Path) -> None:
    """Enforces `service Localizer` declarations, built-in layers, and pure `needs` clauses."""
    _check_services(errors, root, ("Localizer",), check_unknown=False)


def check_data_provider_purity(errors: list[str], root: pathlib.Path) -> None:
    """Enforces `service DataProvider` declarations, built-in layers, and core-pure `needs` clauses."""
    _check_services(errors, root, ("DataProvider",), check_unknown=False)


def check_mf2_functions_purity(errors: list[str], root: pathlib.Path) -> None:
    """Enforces `service Mf2Functions` declarations, built-in layers, and pure `needs` clauses."""
    _check_services(errors, root, ("Mf2Functions",), check_unknown=False)


def check_companion_layers(errors: list[str], root: pathlib.Path) -> None:
    """Validates allowlisted companion layers (`ZonedFunctions`, `LocalizedHeadersApp`) and rejects others."""
    seen_companion: set[tuple[str, str, str]] = set()
    for comp_name in ("i18n_time", "i18n_http", "i18n_ui", "i18n_tui"):
        comp_root = root / "pkg" / comp_name
        if not comp_root.is_dir():
            continue
        for path in sorted(comp_root.rglob("*.blood")):
            rel_local = path.relative_to(comp_root)
            if rel_local.as_posix() == "package.blood" or any(part in SKIP_LIB_DIRS for part in rel_local.parts):
                continue
            rel = path.relative_to(root).as_posix()
            code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
            for sm in SERVICE_DECL_RE.finditer(code):
                lineno = code.count("\n", 0, sm.start()) + 1
                errors.append(f"{rel}:{lineno}: unexpected companion service `{re.sub(r'\\s+', '', sm.group(2))}`")
            _parse_service_layers(
                code, rel, set(), check_unknown=True, errors=errors,
                companion_specs=COMPANION_LAYER_SPECS, seen_companion=seen_companion,
            )
    for (req_file, req_layer, req_svc) in COMPANION_LAYER_SPECS:
        pkg_dir = req_file.split("/", 2)[1]
        if (root / "pkg" / pkg_dir).is_dir() and (req_file, req_layer, req_svc) not in seen_companion:
            errors.append(f"{req_file}: missing required `pub layer {req_layer}(...): {req_svc}`")


def check_pure_services(errors: list[str], root: pathlib.Path) -> None:
    """Enforces purity, canonical locations, and required layers for all library algebraic services."""
    _check_services(errors, root, ("Localizer", "DataProvider", "Mf2Functions"), check_unknown=True)
    check_companion_layers(errors, root)
