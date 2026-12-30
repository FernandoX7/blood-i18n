#!/usr/bin/env python3
"""Deterministic 100% `///` docstring gate across all workspace `pub` items, fields, variants, and service ops."""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {"tests", ".blood", "dist", ".git"}

PUB_DECL_RE = re.compile(r"^\s*pub\s+(struct|enum|service)\s+([A-Za-z_][A-Za-z0-9_]*)\b")
PUB_FIELD_RE = re.compile(r"^\s*pub\s+([A-Za-z_#][A-Za-z0-9_#]*)\s*:")
ENUM_VARIANT_RE = re.compile(r"^\s*([A-Z][A-Za-z0-9_]*)\b")
SERVICE_OP_RE = re.compile(r"^\s*fn\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?:<[^>]*>)?\s*\(")


def check_blood_map_docs(errors: list[str], root: pathlib.Path = ROOT) -> int:
    """Runs `blood map --docs 'i18n.*'` and verifies every `pub` declaration has a `///` docstring."""
    res = subprocess.run(
        ["blood", "map", "--docs", "i18n.*"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        detail = res.stderr.strip() or res.stdout.strip()
        errors.append(f"`blood map --docs 'i18n.*'` failed (exit {res.returncode}): {detail}")
        return 0
    current_file = "<unknown>"
    total_pub = 0
    for raw in res.stdout.splitlines():
        if not raw.startswith(" ") and raw.endswith(":"):
            current_file = raw[:-1].strip()
            continue
        stripped = raw.strip()
        if not stripped.startswith("pub "):
            continue
        total_pub += 1
        if "  // " not in raw:
            sig = stripped.split("(", 1)[0].split("{", 1)[0].strip()
            errors.append(f"{current_file}: missing `///` docstring on `{sig}`")
    if total_pub == 0:
        errors.append("`blood map --docs 'i18n.*'` returned 0 `pub` declarations")
    return total_pub


def _has_preceding_doc(lines: list[str], idx: int) -> bool:
    """Checks whether line `idx` is preceded by a `///` doc comment (skipping `@attr` lines)."""
    j = idx - 1
    while j >= 0:
        s = lines[j].strip()
        if not s:
            return False
        if s.startswith("///"):
            return True
        if s.startswith("@"):
            j -= 1
            continue
        return False
    return False


def check_member_docstrings(errors: list[str], root: pathlib.Path = ROOT) -> int:
    """Verifies every `pub` struct field, `pub enum` variant, and `pub service` op has a `///` doc comment."""
    pkg_root = root / "pkg"
    if not pkg_root.is_dir():
        return 0
    checked = 0
    for path in sorted(pkg_root.rglob("*.blood")):
        rel_parts = path.relative_to(pkg_root).parts
        if path.name == "package.blood" or any(p in SKIP_DIRS for p in rel_parts):
            continue
        rel = path.relative_to(root).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        i = 0
        n = len(lines)
        while i < n:
            m = PUB_DECL_RE.match(lines[i])
            if not m:
                i += 1
                continue
            kind, name = m.group(1), m.group(2)
            # Scan forward to opening `{` of declaration body.
            j = i
            while j < n and "{" not in lines[j]:
                j += 1
            if j >= n:
                i += 1
                continue
            depth = lines[j].count("{") - lines[j].count("}")
            k = j + 1
            while k < n and depth > 0:
                raw_line = lines[k]
                stripped = raw_line.strip()
                if depth == 1 and stripped and not stripped.startswith("//") and not stripped.startswith("@") and not stripped.startswith("}"):
                    if kind == "struct":
                        fm = PUB_FIELD_RE.match(raw_line)
                        if fm:
                            checked += 1
                            if not _has_preceding_doc(lines, k):
                                errors.append(f"{rel}:{k + 1}: missing `///` docstring on `pub` field `{name}.{fm.group(1)}`")
                    elif kind == "enum":
                        vm = ENUM_VARIANT_RE.match(raw_line)
                        if vm:
                            checked += 1
                            if not _has_preceding_doc(lines, k):
                                errors.append(f"{rel}:{k + 1}: missing `///` docstring on `pub` enum variant `{name}.{vm.group(1)}`")
                    elif kind == "service":
                        om = SERVICE_OP_RE.match(raw_line)
                        if om:
                            checked += 1
                            if not _has_preceding_doc(lines, k):
                                errors.append(f"{rel}:{k + 1}: missing `///` docstring on `pub` service op `{name}.{om.group(1)}`")
                depth += raw_line.count("{") - raw_line.count("}")
                k += 1
            i = k
    return checked


def main(root: pathlib.Path = ROOT) -> int:
    errors: list[str] = []
    pub_count = check_blood_map_docs(errors, root)
    member_count = check_member_docstrings(errors, root)
    if errors:
        for e in errors:
            print(f"[arch-docs] error: {e}", file=sys.stderr)
        return 1
    print(f"[arch-docs] ok ({pub_count}/{pub_count} pub items + {member_count}/{member_count} pub fields/variants/ops documented)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
