"""Workspace, companion capability isolation, and version/toolchain sync checks."""

from __future__ import annotations

import pathlib
import re

from blood_lexer import strip_blood_comments_and_strings, strip_blood_comments_only

CORE_PKG_REL = "pkg/i18n"
WORKSPACE_MEMBERS = ("pkg/i18n", "pkg/i18n_time", "pkg/i18n_http", "pkg/i18n_ui", "pkg/i18n_tui")
COMPANION_SPECS: dict[str, dict[str, object]] = {
    "pkg/i18n_time": {
        "name": "i18n.time", "ns": "i18n.time", "caps": frozenset({".Fs"}),
        "deps": frozenset({"i18n", "time"}), "allow_ffi_deps": frozenset(),
        "allow_cb_deps": {}, "allowed_sys": frozenset({"Fs", "IoError"}), "fs_file": "time.blood", "ver_file": "time.blood",
    },
    "pkg/i18n_http": {
        "name": "i18n.http", "ns": "i18n.http",
        "caps": frozenset({".Clock", ".Fs", ".Net", ".Process", ".Random", ".Scheduler"}),
        "deps": frozenset({"i18n", "http", "html"}), "allow_ffi_deps": frozenset(),
        "allow_cb_deps": {}, "allowed_sys": frozenset(), "fs_file": "", "ver_file": "lib.blood",
    },
    "pkg/i18n_ui": {
        "name": "i18n.ui", "ns": "i18n.ui", "caps": frozenset(),
        "deps": frozenset({"i18n", "ui", "ui.tokens", "html"}), "allow_ffi_deps": frozenset({"ui"}),
        "allow_cb_deps": {"ui": frozenset({"blood_ui_live_relayout_cb"})},
        "allowed_sys": frozenset(), "fs_file": "", "ver_file": "lib.blood",
    },
    "pkg/i18n_tui": {
        "name": "i18n.tui", "ns": "i18n.tui", "caps": frozenset({".Env"}),
        "deps": frozenset({"i18n", "tui", "ui.tokens", "html"}), "allow_ffi_deps": frozenset({"tui"}),
        "allow_cb_deps": {}, "allowed_sys": frozenset(), "fs_file": "", "ver_file": "lib.blood",
    },
}
ALLOWED_WORKSPACE_GRANTS: dict[tuple[str, ...], tuple[frozenset[str], bool]] = {
    ("http", "schedule"): (frozenset({".Clock"}), False),
    ("http", "tls"): (frozenset({".Fs"}), False),
    ("http", "tls.io"): (frozenset({".Fs", ".Net"}), False),
    ("tui", "terminal"): (frozenset({".Env"}), True),
}
ALLOWED_EXAMPLE_CAPS = frozenset({".Stdio", ".Fs", ".Clock", ".Net", ".Process", ".Random", ".Scheduler", ".Env"})
COMPANION_FORBIDDEN_PATTERNS = (
    (re.compile(r"\bstd\s*\.\s*Unsafe\b|\bunsafe\b"), "forbidden `std.Unsafe`/`unsafe` in companion library"),
    (re.compile(r"\bextern\s+service\b|\bffi\s*:|\bstd\s*\.\s*ffi\s*\.|\bstd\s*\.\s*os\s*\.|@\s*(?:export|c_fn|objc(?:_block|_class|_super)?)\b|\b__BLOOD_CSTR__\b"),
     "forbidden FFI (`extern service`, `std.ffi.*`, `std.os.*`, `@export`, `@c_fn`, `@objc*`, `c\"...\"`) in companion library"),
    (re.compile(r"\bstd\s*\.\s*perf\s*\.\s*Bencher\b"), "benchmarks allowed only in pkg/i18n/tests/bench_tests.blood"),
)
SYS_ACCESS_RE = re.compile(r"\bstd\s*\.\s*sys\s*\.\s*([A-Za-z_][A-Za-z0-9_]*)")
SKIP_COMPANION_DIRS = {"tests", ".git", ".blood", "dist"}


def _extract_named_blocks(text: str, keyword: str) -> list[str]:
    blocks: list[str] = []
    for m in re.finditer(rf"\b{re.escape(keyword)}\s*\{{", text):
        depth, i, start, n = 0, m.end() - 1, m.end(), len(text)
        while i < n:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    blocks.append(text[start:i])
                    break
            i += 1
    return blocks


def _extract_section(text: str, key: str) -> str:
    m = re.search(rf"\b{re.escape(key)}\s*:\s*\[", text)
    if not m:
        return ""
    depth, i, start, n = 0, m.end() - 1, m.end(), len(text)
    while i < n:
        if text[i] == "[":
            depth += 1
        elif text[i] == "]":
            depth -= 1
            if depth == 0:
                return text[start:i]
        i += 1
    return ""


def _parse_str_list(raw: str) -> list[str]:
    return re.findall(r'"([^"]+)"', raw)


def _parse_cap_set(raw: str) -> set[str]:
    return {item.strip() for item in raw.split(",") if item.strip()}


def _strip_dep_sections(manifest: str) -> str:
    out = manifest
    for key in ("deps", "test_deps", "grants"):
        sec = _extract_section(out, key)
        if sec:
            out = out.replace(sec, "")
    return out


def _check_dep_block(
    rel: str, blk: str, allowed_deps: frozenset[str], allowed_caps: frozenset[str],
    allow_ffi_deps: frozenset[str], allow_cb_deps: dict[str, frozenset[str]], errors: list[str],
) -> None:
    m_name = re.search(r'name\s*:\s*"([^"]+)"', blk)
    if not m_name:
        errors.append(f"{rel}: Dep block missing `name`")
        return
    dname = m_name.group(1)
    if dname not in allowed_deps:
        errors.append(f"{rel}: forbidden dependency `{dname}` (allowed: {sorted(allowed_deps)})")
    m_caps = re.search(r"\bcaps\s*:\s*\[([^\]]*)\]", blk)
    if m_caps:
        dcaps = _parse_cap_set(m_caps.group(1))
        if not dcaps.issubset(allowed_caps):
            errors.append(f"{rel}: Dep `{dname}` caps {sorted(dcaps)} exceed allowed {sorted(allowed_caps)}")
    if re.search(r"\ballow_ffi\s*:\s*true\b", blk) and dname not in allow_ffi_deps:
        errors.append(f"{rel}: Dep `{dname}` must not enable `allow_ffi`")
    m_cb = re.search(r"\ballow_callbacks\s*:\s*\[([^\]]*)\]", blk)
    if m_cb:
        cbs = set(_parse_str_list(m_cb.group(1)))
        allowed_cbs = allow_cb_deps.get(dname, frozenset())
        if not cbs.issubset(allowed_cbs):
            errors.append(f"{rel}: Dep `{dname}` callbacks {sorted(cbs)} exceed allowed {sorted(allowed_cbs)}")


def _check_grants_section(rel: str, manifest: str, errors: list[str]) -> None:
    blocks = _extract_named_blocks(_extract_section(manifest, "grants"), "Grant")
    if not blocks:
        errors.append(f"{rel}: missing required `grants:` declarations")
        return
    for blk in blocks:
        blk_code = strip_blood_comments_and_strings(blk)
        m_via = re.search(r"\bvia\s*:\s*\[([^\]]*)\]", blk)
        via = tuple(_parse_str_list(m_via.group(1))) if m_via else ()
        if not via or "i18n" in via or via not in ALLOWED_WORKSPACE_GRANTS:
            errors.append(f"{rel}: forbidden or unapproved Grant `via: {list(via)!r}`")
            continue
        src_keys = re.findall(r"\bsource\s*:", blk_code)
        sources = re.findall(r"\bsource\s*:\s*(\.[A-Za-z_][A-Za-z0-9_]*)", blk_code)
        if len(src_keys) != 1 or sources != [".Blood"] or re.search(r"\bsource\s*:\s*\.Blood\s*[\{\.\(]", blk_code):
            errors.append(f"{rel}: Grant `via: {list(via)!r}` must declare `source: .Blood`")
        allow_caps, allow_ffi_ok = ALLOWED_WORKSPACE_GRANTS[via]
        m_caps = re.search(r"\bcaps\s*:\s*\[([^\]]*)\]", blk_code)
        gcaps = _parse_cap_set(m_caps.group(1)) if m_caps else set()
        if not gcaps.issubset(allow_caps):
            errors.append(f"{rel}: Grant `via: {list(via)!r}` caps {sorted(gcaps)} exceed {sorted(allow_caps)}")
        if re.search(r"\ballow_ffi\s*:\s*true\b", blk_code) and not allow_ffi_ok:
            errors.append(f"{rel}: Grant `via: {list(via)!r}` must not enable `allow_ffi`")
        if re.search(r"\ballow_callbacks\s*:", blk_code):
            errors.append(f"{rel}: Grant `via: {list(via)!r}` must not declare `allow_callbacks`")


def _check_workspace_manifest(errors: list[str], root: pathlib.Path) -> str | None:
    ws_path = root / "workspace.blood"
    if not ws_path.is_file():
        errors.append("workspace.blood is missing")
        return None
    ws = strip_blood_comments_only(ws_path.read_text(encoding="utf-8"))
    m_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', ws)
    if not m_tc:
        errors.append('workspace.blood must declare `toolchain: "..."`')
    members = _parse_str_list(_extract_section(ws, "members"))
    if members != ["pkg/*"]:
        errors.append(f'workspace.blood must declare `members: ["pkg/*"]`, found {members!r}')
    top_ws = _strip_dep_sections(ws)
    if re.search(r"\b(?:caps|deps|test_deps|ffi)\s*:", top_ws):
        errors.append("workspace.blood must not declare top-level `caps`, `deps`, `test_deps`, or `ffi`")
    _check_grants_section("workspace.blood", ws, errors)
    return m_tc.group(1) if m_tc else None


def check_workspace_and_manifests(errors: list[str], root: pathlib.Path) -> None:
    """Validates `workspace.blood`, per-member `pkg/*/package.blood` isolation, `examples/package.blood`, and version sync."""
    ws_tc = _check_workspace_manifest(errors, root)
    pkg_dir = root / "pkg"
    if pkg_dir.is_dir():
        found_members = sorted(f"pkg/{p.name}" for p in pkg_dir.iterdir() if p.is_dir() and (p / "package.blood").is_file())
        extra_members = set(found_members) - set(WORKSPACE_MEMBERS)
        if extra_members:
            errors.append(f"unexpected workspace member manifests under pkg/: {sorted(extra_members)}")

    core_pkg_path = root / CORE_PKG_REL / "package.blood"
    if not core_pkg_path.is_file():
        errors.append(f"{CORE_PKG_REL}/package.blood is missing")
        return
    core_pkg = strip_blood_comments_only(core_pkg_path.read_text(encoding="utf-8"))
    core_caps = [m.group(1).strip() for m in re.finditer(r"\bcaps\s*:\s*\[([^\]]*)\]", core_pkg)]
    if not core_caps or any(c != "" for c in core_caps):
        errors.append(f"{CORE_PKG_REL}/package.blood must declare only `caps: []` (zero root or dep capabilities)")
    if re.search(r"\btest_caps\s*:\s*\[\s*[^\s\]]", core_pkg):
        errors.append(f"{CORE_PKG_REL}/package.blood must not grant non-empty `test_caps`")
    if re.search(r"\b(?:toolchain\s*:|grants\s*:|ffi\s*:|allow_ffi\b|allow_callbacks\b)", core_pkg):
        errors.append(f"{CORE_PKG_REL}/package.blood must not declare `toolchain`, `grants`, `ffi`, `allow_ffi`, or `allow_callbacks`")
    for blk in _extract_named_blocks(_extract_section(core_pkg, "deps"), "Dep"):
        _check_dep_block(f"{CORE_PKG_REL}/package.blood", blk, frozenset({"decimal", "html"}), frozenset(), frozenset(), {}, errors)
        if not re.search(r"source\s*:\s*\.Blood\b", blk):
            errors.append(f"{CORE_PKG_REL}/package.blood: core deps must use `source: .Blood`")
    for blk in _extract_named_blocks(_extract_section(core_pkg, "test_deps"), "Dep"):
        _check_dep_block(f"{CORE_PKG_REL}/package.blood", blk, frozenset({"verify"}), frozenset(), frozenset(), {}, errors)

    m_core_ver = re.search(r'version\s*:\s*"([^"]+)"', core_pkg)
    core_ver = m_core_ver.group(1) if m_core_ver else None
    for rel_dir, spec in COMPANION_SPECS.items():
        mp = root / rel_dir / "package.blood"
        rel_m = f"{rel_dir}/package.blood"
        if not mp.is_file():
            errors.append(f"{rel_m} is missing")
            continue
        mtxt = strip_blood_comments_only(mp.read_text(encoding="utf-8"))
        m_name = re.search(r'name\s*:\s*"([^"]+)"', mtxt)
        if not m_name or m_name.group(1) != spec["name"]:
            errors.append(f"{rel_m}: expected `name: \"{spec['name']}\"`")
        if re.search(r"\b(?:toolchain\s*:|grants\s*:|ffi\s*:)", mtxt) or re.search(r"\btest_caps\s*:\s*\[\s*[^\s\]]", mtxt):
            errors.append(f"{rel_m}: must not declare `toolchain`, `grants`, `ffi`, or non-empty `test_caps`")
        top_m = _strip_dep_sections(mtxt)
        if re.search(r"\b(?:allow_ffi|allow_callbacks)\b", top_m):
            errors.append(f"{rel_m}: `allow_ffi`/`allow_callbacks` belong only on specific Dep entries, not package root")
        m_caps = re.search(r"\bcaps\s*:\s*\[([^\]]*)\]", top_m)
        pkg_caps = _parse_cap_set(m_caps.group(1)) if m_caps else set()
        want_caps: frozenset[str] = spec["caps"]  # type: ignore[assignment]
        if pkg_caps != want_caps:
            errors.append(f"{rel_m}: expected `caps: {sorted(want_caps)}`, found {sorted(pkg_caps)}")
        for blk in _extract_named_blocks(_extract_section(mtxt, "deps"), "Dep"):
            _check_dep_block(
                rel_m, blk, spec["deps"], want_caps,  # type: ignore[arg-type]
                spec["allow_ffi_deps"], spec["allow_cb_deps"], errors,  # type: ignore[arg-type]
            )
        for blk in _extract_named_blocks(_extract_section(mtxt, "test_deps"), "Dep"):
            _check_dep_block(rel_m, blk, frozenset({"verify"}), frozenset(), frozenset(), {}, errors)
        m_ver = re.search(r'version\s*:\s*"([^"]+)"', mtxt)
        if not m_ver or m_ver.group(1) != core_ver:
            errors.append(f"{rel_m}: version mismatch vs {CORE_PKG_REL}/package.blood")

    ex_pkg = strip_blood_comments_only((root / "examples" / "package.blood").read_text(encoding="utf-8"))
    top_ex = _strip_dep_sections(ex_pkg)
    m_ex_caps = re.search(r"\bcaps\s*:\s*\[([^\]]*)\]", top_ex)
    ex_caps = _parse_cap_set(m_ex_caps.group(1)) if m_ex_caps else set()
    if ".Stdio" not in ex_caps or not ex_caps.issubset(ALLOWED_EXAMPLE_CAPS):
        errors.append(f"examples/package.blood: caps {sorted(ex_caps)} must include .Stdio and stay within {sorted(ALLOWED_EXAMPLE_CAPS)}")
    for member in WORKSPACE_MEMBERS:
        pat = rf'source\s*:\s*\.Path\s*\{{\s*path\s*:\s*"\.\./{re.escape(member)}"\s*\}}'
        if not re.search(pat, ex_pkg):
            errors.append(f'examples/package.blood must depend on `../{member}` via `.Path`')
    _check_grants_section("examples/package.blood", ex_pkg, errors)

    check_version_and_toolchain_sync(errors, root, core_ver, ws_tc, ex_pkg)


def check_version_and_toolchain_sync(
    errors: list[str], root: pathlib.Path, core_ver: str | None, ws_tc: str | None, ex_pkg: str
) -> None:
    """Verifies synchronized version and toolchain pins across workspace, packages, examples, scripts, and CI."""
    i18n_src = strip_blood_comments_only((root / CORE_PKG_REL / "i18n.blood").read_text(encoding="utf-8"))
    m_i18n_ver = re.search(r'pub\s+const\s+VERSION\s*:\s*str\s*=\s*"([^"]+)"', i18n_src)
    if not core_ver or not m_i18n_ver or core_ver != m_i18n_ver.group(1):
        errors.append(f"version mismatch between {CORE_PKG_REL}/package.blood and {CORE_PKG_REL}/i18n.blood")
    for rel_dir, spec in COMPANION_SPECS.items():
        vf = root / rel_dir / str(spec["ver_file"])
        if vf.is_file():
            vsrc = strip_blood_comments_only(vf.read_text(encoding="utf-8"))
            mv = re.search(r'pub\s+const\s+VERSION\s*:\s*str\s*=\s*"([^"]+)"', vsrc)
            if not mv or mv.group(1) != core_ver:
                errors.append(f"{rel_dir}/{spec['ver_file']}: `VERSION` mismatch vs {CORE_PKG_REL}/package.blood")

    m_ex_ver = re.search(r'version\s*:\s*"([^"]+)"', ex_pkg)
    m_ex_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', ex_pkg)
    if not core_ver or not m_ex_ver or core_ver != m_ex_ver.group(1):
        errors.append(f"version mismatch between {CORE_PKG_REL}/package.blood and examples/package.blood")
    if not ws_tc or not m_ex_tc or ws_tc != m_ex_tc.group(1):
        errors.append("toolchain mismatch between workspace.blood and examples/package.blood")

    verify_ex = (root / "scripts" / "verify-examples.sh").read_text(encoding="utf-8")
    verify_wasm = (root / "scripts" / "verify-wasm.sh").read_text(encoding="utf-8")
    verify_cg = (root / "scripts" / "verify-codegen.sh").read_text(encoding="utf-8")
    ex_ws_blocks = _extract_named_blocks(verify_ex, "Workspace")
    if len(ex_ws_blocks) != 1:
        errors.append("scripts/verify-examples.sh: expected single inline `Workspace { ... }` manifest")
    else:
        _check_grants_section("scripts/verify-examples.sh", strip_blood_comments_only(ex_ws_blocks[0]), errors)
    if ws_tc:
        tc_pin = f'toolchain: "{ws_tc}"'
        for name, txt in (("verify-examples.sh", verify_ex), ("verify-wasm.sh", verify_wasm), ("verify-codegen.sh", verify_cg)):
            if tc_pin not in txt:
                errors.append(f"scripts/{name}: missing synced `{tc_pin}`")
    if core_ver:
        ver_pin = f'version: "{core_ver}"'
        for name, txt in (("verify-wasm.sh", verify_wasm), ("verify-codegen.sh", verify_cg)):
            if ver_pin not in txt:
                errors.append(f"scripts/{name}: missing synced `{ver_pin}`")
    wasm_code = "\n".join(ln for ln in verify_wasm.splitlines() if not ln.lstrip().startswith("#"))
    if not re.search(r'\bWASM_MAX_BYTES="\$\{WASM_MAX_BYTES:-[1-9]\d*\}"', wasm_code) or "len(data) > max_bytes" not in wasm_code:
        errors.append("scripts/verify-wasm.sh: missing mechanical `WASM_MAX_BYTES` size budget")


def check_companion_purity(errors: list[str], root: pathlib.Path) -> None:
    """Enforces zero Unsafe/FFI/Bencher, namespace lockstep, and `std.sys.Fs` confinement in companions."""
    for rel_dir, spec in COMPANION_SPECS.items():
        pkg_root = root / rel_dir
        if not pkg_root.is_dir():
            continue
        ns_pat = rf"(?m)^\s*namespace\s+{re.escape(str(spec['ns']))}(?:\s*;|\s*$)"
        allowed_sys: frozenset[str] = spec["allowed_sys"]  # type: ignore[assignment]
        fs_file = str(spec["fs_file"])
        for path in sorted(pkg_root.rglob("*.blood")):
            rel = path.relative_to(pkg_root).as_posix()
            if rel == "package.blood" or any(part in SKIP_COMPANION_DIRS for part in path.relative_to(pkg_root).parts):
                continue
            full_rel = path.relative_to(root).as_posix()
            if path.name == "package.blood":
                errors.append(f"{full_rel}: companion subfolders must not declare child package.blood manifests")
                continue
            code = strip_blood_comments_and_strings(path.read_text(encoding="utf-8"))
            if not re.search(ns_pat, code):
                errors.append(f"{full_rel}: companion module must declare `namespace {spec['ns']}`")
            for pat, msg in COMPANION_FORBIDDEN_PATTERNS:
                if (m := pat.search(code)):
                    lineno = code.count("\n", 0, m.start()) + 1
                    errors.append(f"{full_rel}:{lineno}: {msg}")
            for bm in re.finditer(r"\b(?:(priv|pub)\s+)?fn\s+bench_", code):
                if bm.group(1) != "priv":
                    lineno = code.count("\n", 0, bm.start()) + 1
                    errors.append(f"{full_rel}:{lineno}: benchmarks allowed only in pkg/i18n/tests/bench_tests.blood")
            for sm in SYS_ACCESS_RE.finditer(code):
                sym = sm.group(1)
                lineno = code.count("\n", 0, sm.start()) + 1
                if sym not in allowed_sys or (sym == "Fs" and fs_file and rel != fs_file):
                    errors.append(f"{full_rel}:{lineno}: forbidden `std.sys.{sym}` in companion library `{spec['name']}`")
