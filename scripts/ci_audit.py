"""CI workflow supply-chain, permission, timeout, and YAML audit (AST + pure-Python fallback)."""

from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess

from blood_lexer import strip_blood_comments_only
from yaml_frontmatter import strip_yaml_comment_line
from yaml_subset import parse_yaml_workflow_docs

ACTION_SHA_RE = re.compile(r"@[0-9a-f]{40}\Z")
# Optional scoped write allowlist: tag-only release workflow may request `contents: write`
# strictly when triggered exclusively by `on.push.tags` (never `pull_request`).
SCOPED_WRITE_WORKFLOWS: dict[str, set[str]] = {
    ".github/workflows/release.yml": {"contents"},
}


def _collect_write_scopes(val: object, out: set[str]) -> None:
    if isinstance(val, str):
        if val.strip().lower() in ("write", "write-all"):
            out.add("*")
    elif isinstance(val, dict):
        for k, v in val.items():
            if isinstance(v, str) and v.strip().lower() in ("write", "write-all"):
                out.add(str(k).strip().lower())
            elif isinstance(v, dict):
                _collect_write_scopes(v, out)


def _is_tag_only_trigger(on_val: object) -> bool:
    if not isinstance(on_val, dict):
        return False
    if set(on_val.keys()) != {"push"}:
        return False
    push = on_val.get("push")
    return isinstance(push, dict) and set(push.keys()) == {"tags"} and bool(push.get("tags"))


def audit_workflow_ast(rel: str, doc: object, errors: list[str]) -> None:
    """Audits a parsed workflow document for permissions, timeouts, SHA pins, and checkout hygiene."""
    def add(msg: str) -> None:
        if msg not in errors:
            errors.append(msg)

    if not isinstance(doc, dict):
        add(f"{rel}: workflow must be a YAML mapping")
        return

    jobs = doc.get("jobs")
    top_perms = doc.get("permissions")
    write_scopes: set[str] = set()
    _collect_write_scopes(top_perms, write_scopes)
    if isinstance(jobs, dict):
        for j in jobs.values():
            if isinstance(j, dict):
                _collect_write_scopes(j.get("permissions"), write_scopes)
    allowed_writes = SCOPED_WRITE_WORKFLOWS.get(rel, set())
    if write_scopes:
        on_val = doc.get("on", doc.get(True, doc.get("true")))
        if not (allowed_writes and write_scopes <= allowed_writes and _is_tag_only_trigger(on_val)):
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
            if ref.strip().lower().startswith("actions/checkout@"):
                w = st.get("with")
                if not (isinstance(w, dict) and w.get("persist-credentials") is False):
                    add(f"{rel}: `actions/checkout` must set `persist-credentials: false`")


def _extract_workflow_env(doc: object, clean: str, key: str) -> str | None:
    if isinstance(doc, dict) and isinstance(env := doc.get("env"), dict):
        val = env.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    m = re.search(rf"""{re.escape(key)}\s*:\s*["']?([^"'\s#]+)["']?""", clean)
    return m.group(1) if m else None


def check_ci_and_sync(errors: list[str], root: Path) -> None:
    """Checks `ci.yml`/`release.yml` toolchain/checksum/gate sync and audits all workflows via pure-Python parser."""
    ws_path = root / "workspace.blood"
    pkg_path = root / "pkg" / "i18n" / "package.blood"
    tc_path = ws_path if ws_path.is_file() else (pkg_path if pkg_path.is_file() else root / "package.blood")
    tc_text = strip_blood_comments_only(tc_path.read_text(encoding="utf-8"))
    ci_raw = (root / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    ci_clean = "\n".join(strip_yaml_comment_line(line) for line in ci_raw.splitlines())
    ci_docs = parse_yaml_workflow_docs(ci_raw)
    ci_doc0 = ci_docs[0] if ci_docs else None

    m_pkg_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', tc_text)
    ci_tc = _extract_workflow_env(ci_doc0, ci_clean, "BLOOD_VERSION")
    if not m_pkg_tc or not ci_tc or m_pkg_tc.group(1) != ci_tc:
        errors.append(f"toolchain mismatch between {tc_path.relative_to(root).as_posix()} and .github/workflows/ci.yml")
    ci_sha = _extract_workflow_env(ci_doc0, ci_clean, "BLOOD_LINUX_X86_64_SHA256")
    if not ci_sha:
        errors.append(".github/workflows/ci.yml: missing `BLOOD_LINUX_X86_64_SHA256` checksum pin")

    for pat, desc in (
        (r"sha256sum\s+-c\s+-", "must verify downloaded Blood tarball via `sha256sum -c -`"),
        (r"\./scripts/gate\.sh", "must invoke `./scripts/gate.sh`"),
    ):
        if not re.search(pat, ci_clean):
            errors.append(f".github/workflows/ci.yml: {desc}")

    rel_wf_path = root / ".github" / "workflows" / "release.yml"
    if rel_wf_path.is_file():
        rel_raw = rel_wf_path.read_text(encoding="utf-8")
        rel_clean = "\n".join(strip_yaml_comment_line(line) for line in rel_raw.splitlines())
        rel_docs = parse_yaml_workflow_docs(rel_raw)
        rel_doc0 = rel_docs[0] if rel_docs else None
        rel_tc = _extract_workflow_env(rel_doc0, rel_clean, "BLOOD_VERSION")
        if not m_pkg_tc or not rel_tc or m_pkg_tc.group(1) != rel_tc:
            errors.append(f"toolchain mismatch between {tc_path.relative_to(root).as_posix()} and .github/workflows/release.yml")
        rel_sha = _extract_workflow_env(rel_doc0, rel_clean, "BLOOD_LINUX_X86_64_SHA256")
        if not rel_sha or (ci_sha and rel_sha != ci_sha):
            errors.append(".github/workflows/release.yml: `BLOOD_LINUX_X86_64_SHA256` mismatch vs .github/workflows/ci.yml")
        for pat, desc in (
            (r"sha256sum\s+-c\s+-", "must verify downloaded Blood tarball via `sha256sum -c -`"),
            (r"tools/cldrgen/cldrgen\.py\s+--check", "must verify `tools/cldrgen/cldrgen.py --check`"),
        ):
            if not re.search(pat, rel_clean):
                errors.append(f".github/workflows/release.yml: {desc}")

    wf_dir = root / ".github" / "workflows"
    for wf in sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))):
        rel_wf = wf.relative_to(root).as_posix()
        docs = parse_yaml_workflow_docs(wf.read_text(encoding="utf-8"))
        if len(docs) > 1:
            msg = f"{rel_wf}: workflow must be a single YAML document"
            if msg not in errors:
                errors.append(msg)
        if not docs:
            audit_workflow_ast(rel_wf, None, errors)
        else:
            for doc in docs:
                audit_workflow_ast(rel_wf, doc, errors)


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
            'begin stream = Psych.parse_stream(t); '
            'if rel.start_with?(".github/workflows/") && stream.children.length > 1; '
            'puts "WFMULTI\\t#{rel}"; end; '
            'd = YAML.safe_load(t, permitted_classes: [Date, Time], aliases: true); '
            'puts "WFJSON\\t#{rel}\\t#{JSON.generate(d)}" if rel.start_with?(".github/workflows/"); '
            'rescue => e; puts "#{rel}: #{e.message}"; end; '
            'elsif t =~ /\\A---[ \\t]*\\n/; ps = t.split(/^---[ \\t]*$/, 3); next if ps.length < 3; '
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
            if line.startswith("WFMULTI\t"):
                rel = line.split("\t", 1)[1]
                msg = f"{rel}: workflow must be a single YAML document"
                if msg not in errors:
                    errors.append(msg)
            elif line.startswith("WFJSON\t"):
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
            elif re.match(r"^---[ \t]*\n", text):
                parts = re.split(r"(?m)^---[ \t]*$", text, maxsplit=2)
                if len(parts) >= 3:
                    fm_doc = yaml.safe_load(parts[1])
                    if isinstance(fm_doc, dict):
                        for k, v in fm_doc.items():
                            if isinstance(v, list):
                                for i, x in enumerate(v):
                                    if not isinstance(x, str):
                                        errors.append(
                                            f"YAML syntax error: {rel}: frontmatter {k}[{i}] parsed as "
                                            f"{type(x).__name__} instead of String"
                                        )
        except Exception as exc:  # noqa: BLE001
            errors.append(f"YAML syntax error: {rel}: {exc}")
