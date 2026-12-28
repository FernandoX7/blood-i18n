"""CI workflow supply-chain, permission, timeout, and YAML audit (AST + pure-Python fallback)."""

from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess

from yaml_frontmatter import strip_yaml_comment_line
from yaml_subset import parse_yaml_workflow_fallback

ACTION_SHA_RE = re.compile(r"@[0-9a-f]{40}$")


def _has_write_value(val: object) -> bool:
    if isinstance(val, str):
        return val.strip().lower() in ("write", "write-all")
    return isinstance(val, dict) and any(_has_write_value(v) for v in val.values())


def audit_workflow_ast(rel: str, doc: object, errors: list[str]) -> None:
    """Audits a parsed workflow document for permissions, timeouts, SHA pins, and checkout hygiene."""
    if not isinstance(doc, dict):
        return

    def add(msg: str) -> None:
        if msg not in errors:
            errors.append(msg)

    jobs = doc.get("jobs")
    top_perms = doc.get("permissions")
    if _has_write_value(top_perms) or (
        isinstance(jobs, dict)
        and any(isinstance(j, dict) and _has_write_value(j.get("permissions")) for j in jobs.values())
    ):
        add(f"{rel}: workflow must not grant write permissions")

    if rel == ".github/workflows/ci.yml" and not (
        isinstance(top_perms, dict) and top_perms.get("contents") == "read"
    ):
        add(".github/workflows/ci.yml: must restrict `permissions` to `contents: read`")

    if not isinstance(jobs, dict):
        return
    for jname, jbody in jobs.items():
        if not isinstance(jbody, dict):
            continue
        tm = jbody.get("timeout-minutes")
        if isinstance(tm, bool) or not isinstance(tm, int) or tm <= 0:
            add(f"{rel}: job `{jname}` must set explicit `timeout-minutes`")
        juses = jbody.get("uses")
        if isinstance(juses, str) and not juses.startswith("./") and not ACTION_SHA_RE.search(juses):
            add(f"{rel}: action `{juses}` must be pinned to a 40-char commit SHA")
        for st in (jbody.get("steps") if isinstance(jbody.get("steps"), list) else []):
            if not isinstance(st, dict) or not isinstance(ref := st.get("uses"), str):
                continue
            if not ref.startswith("./") and not ACTION_SHA_RE.search(ref):
                add(f"{rel}: action `{ref}` must be pinned to a 40-char commit SHA")
            if ref.startswith("actions/checkout@"):
                w = st.get("with")
                if not (isinstance(w, dict) and w.get("persist-credentials") is False):
                    add(f"{rel}: `actions/checkout` must set `persist-credentials: false`")


def check_ci_and_sync(errors: list[str], root: Path) -> None:
    """Checks `ci.yml` toolchain/checksum/gate sync and audits all workflows via pure-Python parser."""
    pkg_text = (root / "package.blood").read_text(encoding="utf-8")
    ci_raw = (root / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    ci_clean = "\n".join(strip_yaml_comment_line(line) for line in ci_raw.splitlines())

    m_pkg_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', pkg_text)
    m_ci_tc = re.search(r'BLOOD_VERSION\s*:\s*"([^"]+)"', ci_clean)
    if not m_pkg_tc or not m_ci_tc or m_pkg_tc.group(1) != m_ci_tc.group(1):
        errors.append("toolchain mismatch between package.blood and .github/workflows/ci.yml")

    for pat, desc in (
        (r"sha256sum\s+-c\s+-", "must verify downloaded Blood tarball via `sha256sum -c -`"),
        (r"\./scripts/gate\.sh", "must invoke `./scripts/gate.sh`"),
    ):
        if not re.search(pat, ci_clean):
            errors.append(f".github/workflows/ci.yml: {desc}")

    wf_dir = root / ".github" / "workflows"
    for wf in sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))):
        rel_wf = wf.relative_to(root).as_posix()
        audit_workflow_ast(rel_wf, parse_yaml_workflow_fallback(wf.read_text(encoding="utf-8")), errors)


def check_yaml_syntax(
    repo_files: list[str], warnings: list[str], errors: list[str], root: Path
) -> None:
    """Validates YAML files and frontmatter via Ruby or PyYAML and re-audits workflow ASTs."""
    targets = [r for r in repo_files if r.endswith((".yml", ".yaml", ".md"))]
    ruby = shutil.which("ruby")
    if ruby:
        script = (
            'require "yaml"; require "date"; require "json"; root = ARGV.shift; '
            'ARGV.each do |rel| p = File.join(root, rel); next unless File.file?(p); '
            't = File.read(p).gsub("\\r\\n", "\\n"); '
            'if rel.end_with?(".yml", ".yaml"); '
            'begin d = YAML.safe_load(t, permitted_classes: [Date, Time], aliases: true); '
            'puts "WFJSON\\t#{rel}\\t#{JSON.generate(d)}" if rel.start_with?(".github/workflows/"); '
            'rescue => e; puts "#{rel}: #{e.message}"; end; '
            'elsif t.start_with?("---\\n"); ps = t.split(/^---\\s*$/, 3); next if ps.length < 3; '
            'begin d = YAML.safe_load(ps[1], permitted_classes: [Date, Time]); '
            'd.each { |k, v| v.each_with_index { |x, i| '
            'puts "#{rel}: frontmatter #{k}[#{i}] parsed as #{x.class} instead of String" unless x.is_a?(String) '
            '} if v.is_a?(Array) } if d.is_a?(Hash); '
            'rescue => e; puts "#{rel}: #{e.message}"; end; end; end'
        )
        res = subprocess.run([ruby, "-e", script, str(root), *targets], capture_output=True, text=True, check=False)
        if res.returncode != 0:
            errors.append(f"YAML check failed (exit {res.returncode}): {res.stderr.strip()}")
        for line in res.stdout.splitlines():
            if line.startswith("WFJSON\t"):
                _, rel, payload = line.split("\t", 2)
                audit_workflow_ast(rel, json.loads(payload), errors)
            elif line.strip():
                errors.append(f"YAML syntax error: {line.strip()}")
        return

    try:
        import yaml  # type: ignore[import-not-found]
    except ImportError:
        warnings.append("neither `ruby` nor Python `PyYAML` available; skipped external YAML syntax pass")
        return

    for rel in targets:
        text = (root / rel).read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
        try:
            if rel.endswith((".yml", ".yaml")):
                doc = yaml.safe_load(text)
                if rel.startswith(".github/workflows/"):
                    audit_workflow_ast(rel, doc, errors)
            elif text.startswith("---\n"):
                parts = re.split(r"(?m)^---\s*$", text, maxsplit=2)
                if len(parts) >= 3:
                    yaml.safe_load(parts[1])
        except Exception as exc:  # noqa: BLE001
            errors.append(f"YAML syntax error: {rel}: {exc}")
