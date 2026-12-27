#!/usr/bin/env python3
"""Harness drift, 3-role ownership, line-limit, hygiene, link/anchor, 15-locale README parity, and toolchain sync checker."""

from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_ROLE_KEYS = {
    "name",
    "owns",
    "reads",
    "forbidden",
    "required_skills",
    "gate_commands",
    "handoff_contract",
}
EXPECTED_ROLES = {"core-standards-engineer", "message-catalog-engineer", "docs-qa-release-auditor"}
README_LANGS = ("es", "zh-hans", "hi", "fr", "de", "ja", "pt-br", "nl", "ko", "pl", "it", "ru", "tr", "id")

LINE_SOFT_LIMIT = 500
LINE_HARD_LIMIT = 650
CODE_EXTS = {".blood", ".py", ".sh"}
HYGIENE_EXTS = {".blood", ".py", ".sh", ".md", ".yml", ".yaml", ".svg"}

EM_DASH = "\u2014"
HOME_PREFIXES = (chr(47) + "Users" + chr(47), chr(47) + "home" + chr(47))
OWNER_GITHUB_REPO_RE = re.compile(r"github\.com/fernandox7/([a-z0-9_.-]+)", re.IGNORECASE)
ALLOWED_OWNER_REPOS = {"blood-i18n"}

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_REF_RE = re.compile(r"""<(?:a|img)\b[^>]*?\b(?:href|src)=["']([^"']+)["']""", re.IGNORECASE)
ANCHOR_TAG_RE = re.compile(r"""<a\b[^>]*?\b(?:id|name)=["']([^"']+)["']""", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


def list_repo_files() -> list[str]:
    res = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard"],
        capture_output=True, text=True, check=False,
    )
    if res.returncode != 0:
        return []
    out: list[str] = []
    for raw in res.stdout.splitlines():
        rel = raw.strip()
        if not rel or rel == ".blood" or rel.startswith(".blood/") or rel == "dist" or rel.startswith("dist/"):
            continue
        if (ROOT / rel).is_file():
            out.append(rel)
    return sorted(set(out))


def parse_yaml_frontmatter(path: pathlib.Path) -> tuple[dict[str, object] | None, str | None]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, f"{path.relative_to(ROOT)}: missing YAML frontmatter"
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        return None, f"{path.relative_to(ROOT)}: unterminated YAML frontmatter"
    data: dict[str, object] = {}
    cur: str | None = None
    for raw in text[4:end_idx].splitlines():
        line = raw.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - "):
            if cur is None or not isinstance(data.get(cur), list):
                return None, f"{path.relative_to(ROOT)}: unexpected list item: {line}"
            data[cur].append(line[4:].strip().strip('"').strip("'"))
        elif ":" in line and not line.startswith(" "):
            key, _, val = line.partition(":")
            key, val = key.strip(), val.strip()
            if val == "":
                data[key] = []
                cur = key
            else:
                data[key] = val.strip('"').strip("'")
                cur = None
        else:
            return None, f"{path.relative_to(ROOT)}: unsupported frontmatter line: {line}"
    return data, None


def norm_own(p: str) -> str:
    return p.strip().rstrip("/")


def owns_match(rel: str, pat: str) -> bool:
    np = norm_own(pat)
    return rel == np or rel.startswith(np + "/")


def paths_overlap(a: str, b: str) -> bool:
    na, nb = norm_own(a), norm_own(b)
    return na == nb or na.startswith(nb + "/") or nb.startswith(na + "/")


def check_roles_and_ownership(repo_files: list[str], errors: list[str]) -> None:
    role_files = sorted((ROOT / ".agents" / "roles").glob("*.md"))
    if not role_files:
        errors.append(".agents/roles/: no role files found")
        return

    seen_names: set[str] = set()
    ownerships: list[tuple[str, str]] = []
    referenced_skills: set[str] = set()
    skills_dir = ROOT / ".agents" / "skills"

    for rf in role_files:
        fm, err = parse_yaml_frontmatter(rf)
        if err:
            errors.append(err)
            continue
        assert fm is not None
        missing, extra = REQUIRED_ROLE_KEYS - set(fm.keys()), set(fm.keys()) - REQUIRED_ROLE_KEYS
        if missing:
            errors.append(f"{rf.relative_to(ROOT)}: missing frontmatter keys: {sorted(missing)}")
            continue
        if extra:
            errors.append(f"{rf.relative_to(ROOT)}: unexpected frontmatter keys: {sorted(extra)}")
        name = str(fm["name"])
        seen_names.add(name)
        owns = fm["owns"]
        if not isinstance(owns, list) or not owns:
            errors.append(f"{rf.relative_to(ROOT)}: `owns` must be a non-empty list")
        else:
            ownerships.extend((name, str(item)) for item in owns)
        if isinstance(fm["required_skills"], list):
            for sk in fm["required_skills"]:
                sk_name = str(sk)
                referenced_skills.add(sk_name)
                sk_file = skills_dir / sk_name / "SKILL.md"
                if not sk_file.is_file():
                    errors.append(f"{rf.relative_to(ROOT)}: required_skill `{sk_name}` missing")

    if seen_names != EXPECTED_ROLES:
        errors.append(f".agents/roles/: expected {sorted(EXPECTED_ROLES)}, found {sorted(seen_names)}")

    for i, (role_a, path_a) in enumerate(ownerships):
        for role_b, path_b in ownerships[i + 1 :]:
            if role_a != role_b and paths_overlap(path_a, path_b):
                errors.append(f"role ownership overlap: `{role_a}` ({path_a}) vs `{role_b}` ({path_b})")

    agents_idx = ROOT / ".agents" / "AGENTS.md"
    agents_idx_text = agents_idx.read_text(encoding="utf-8") if agents_idx.is_file() else ""
    if not (skills_dir / "blood-i18n-contributor" / "SKILL.md").is_file():
        errors.append(".agents/skills/blood-i18n-contributor/SKILL.md is missing")

    for sk_file in sorted(skills_dir.glob("*/SKILL.md")):
        sk_name = sk_file.parent.name
        if sk_name not in referenced_skills:
            errors.append(f"orphaned skill `{sk_name}`: not in any role `required_skills`")
        if f"{sk_name}/SKILL.md" not in agents_idx_text:
            errors.append(f"orphaned skill `{sk_name}`: not listed in `.agents/AGENTS.md`")

    unowned: list[str] = []
    multi_owned: list[str] = []
    for rel in repo_files:
        owners = {role for role, pat in ownerships if owns_match(rel, pat)}
        if not owners:
            unowned.append(rel)
        elif len(owners) > 1:
            multi_owned.append(f"{rel} ({sorted(owners)})")
    if unowned:
        errors.append(f"unowned files ({len(unowned)}): {', '.join(unowned[:10])}" + (" ..." if len(unowned) > 10 else ""))
    if multi_owned:
        errors.append(f"multiply-owned files ({len(multi_owned)}): {', '.join(multi_owned[:10])}")


def check_line_limits_and_hygiene(repo_files: list[str], warnings: list[str], errors: list[str]) -> None:
    for rel in repo_files:
        p = ROOT / rel
        is_hook = rel.startswith(".githooks/")
        is_code = p.suffix in CODE_EXTS or is_hook
        is_hygiene = p.suffix in HYGIENE_EXTS or is_hook
        if not is_code and not is_hygiene:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        if is_code:
            nlines = len(text.splitlines())
            if nlines > LINE_HARD_LIMIT:
                errors.append(f"{rel}: {nlines} lines exceeds {LINE_HARD_LIMIT}-line hard limit")
            elif nlines > LINE_SOFT_LIMIT:
                warnings.append(f"{rel}: {nlines} lines exceeds {LINE_SOFT_LIMIT}-line soft target")
        if is_hygiene:
            if EM_DASH in text:
                errors.append(f"{rel}: contains forbidden em dash (U+2014)")
            for prefix in HOME_PREFIXES:
                if prefix in text:
                    errors.append(f"{rel}: contains local home path prefix {prefix!r}")
            for m in OWNER_GITHUB_REPO_RE.finditer(text):
                repo_name = m.group(1).removesuffix(".git").lower()
                if repo_name not in ALLOWED_OWNER_REPOS:
                    errors.append(f"{rel}: contains forbidden private repo reference `github.com/FernandoX7/{m.group(1)}`")


def strip_fenced_and_inline_code(text: str) -> tuple[str, str]:
    kept: list[str] = []
    in_fence, fence_char, fence_len = False, "", 0
    for line in text.splitlines():
        s = line.lstrip()
        if not in_fence:
            m = re.match(r"^(`{3,}|~{3,})", s)
            if m:
                in_fence, fence_char, fence_len = True, m.group(1)[0], len(m.group(1))
                continue
            kept.append(line)
        elif re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", s):
            in_fence = False
    no_fenced = "\n".join(kept)
    no_inline = re.sub(r"(`+)[^\n]*?\1", "", no_fenced)
    return no_fenced, no_inline


def github_slug(heading_text: str) -> str:
    txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text)
    txt = re.sub(r"<[^>]+>", "", txt).replace("`", "").replace("*", "").replace("_", "").replace("~", "")
    out: list[str] = []
    for ch in txt.strip().lower():
        if ch == " ":
            out.append("-")
        elif ch in ("-", "_") or (unicodedata.category(ch)[:1] in ("L", "N", "M")):
            out.append(ch)
    return "".join(out)


def collect_anchors(md_path: pathlib.Path, cache: dict[pathlib.Path, set[str]]) -> set[str]:
    resolved = md_path.resolve()
    if resolved in cache:
        return cache[resolved]
    anchors: set[str] = set()
    if resolved.is_file():
        no_fenced, _ = strip_fenced_and_inline_code(resolved.read_text(encoding="utf-8", errors="ignore"))
        anchors.update(m.group(1).strip() for m in ANCHOR_TAG_RE.finditer(no_fenced))
        counts: dict[str, int] = {}
        for line in no_fenced.splitlines():
            hm = HEADING_RE.match(line.strip())
            if not hm:
                continue
            base = github_slug(hm.group(2))
            if base:
                cnt = counts.get(base, 0)
                counts[base] = cnt + 1
                anchors.add(base if cnt == 0 else f"{base}-{cnt}")
    cache[resolved] = anchors
    return anchors


def extract_link_targets(md_path: pathlib.Path) -> list[str]:
    _, no_inline = strip_fenced_and_inline_code(md_path.read_text(encoding="utf-8", errors="ignore"))
    targets: list[str] = []
    for m in MD_LINK_RE.finditer(no_inline):
        raw = m.group(1).strip()
        if raw.startswith("<") and ">" in raw:
            raw = raw[1 : raw.index(">")].strip()
        elif " " in raw:
            raw = raw.split(" ", 1)[0].strip()
        targets.append(raw)
    targets.extend(m.group(1).strip() for m in HTML_REF_RE.finditer(no_inline))
    return targets


def check_markdown_links(errors: list[str]) -> dict[pathlib.Path, set[pathlib.Path]]:
    md_files = [p for p in sorted(ROOT.glob("*.md")) if p.is_file()]
    for sub in (".agents", ".github", "docs"):
        if (ROOT / sub).is_dir():
            md_files.extend(sorted((ROOT / sub).rglob("*.md")))

    anchor_cache: dict[pathlib.Path, set[str]] = {}
    resolved_links: dict[pathlib.Path, set[pathlib.Path]] = {}
    for md in sorted(set(md_files)):
        rel = md.relative_to(ROOT)
        links_set: set[pathlib.Path] = set()
        for raw in extract_link_targets(md):
            if not raw or raw.startswith(("http://", "https://", "mailto:", "data:", "$")):
                continue
            path_part, _, frag = raw.partition("#")
            path_part = path_part.split("?", 1)[0]
            if not path_part:
                target = md
            else:
                target = (md.parent / urllib.parse.unquote(path_part)).resolve()
                if not target.exists():
                    errors.append(f"{rel}: broken relative link `{raw}`")
                    continue
                links_set.add(target)
            if frag and target.is_file() and target.suffix == ".md":
                if urllib.parse.unquote(frag) not in collect_anchors(target, anchor_cache):
                    errors.append(f"{rel}: broken markdown anchor `#{frag}` in `{target.relative_to(ROOT)}`")
        resolved_links[md.resolve()] = links_set
    return resolved_links


def check_readme_parity(resolved_links: dict[pathlib.Path, set[pathlib.Path]], errors: list[str]) -> None:
    readmes = [ROOT / "README.md"] + [ROOT / "docs" / "i18n" / f"README.{lang}.md" for lang in README_LANGS]
    missing = [p for p in readmes if not p.is_file()]
    for p in missing:
        errors.append(f"missing localized README: {p.relative_to(ROOT)}")
    if missing:
        return

    all_resolved = {p.resolve() for p in readmes}
    mark_path = (ROOT / "assets" / "blood-i18n-mark.svg").resolve()
    pkg_text = (ROOT / "package.blood").read_text(encoding="utf-8")
    m_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', pkg_text)
    m_ver = re.search(r'version\s*:\s*"([^"]+)"', pkg_text)
    expected_tc = f'toolchain: "{m_tc.group(1)}"' if m_tc else None
    expected_tag = f'tag: "v{m_ver.group(1)}"' if m_ver else None
    for p in readmes:
        rel = p.relative_to(ROOT)
        text = p.read_text(encoding="utf-8", errors="ignore")
        links = resolved_links.get(p.resolve(), set())
        missing_others = sorted(o.relative_to(ROOT).as_posix() for o in (all_resolved - {p.resolve()} - links))
        if missing_others:
            errors.append(f"{rel}: missing cross-links to other READMEs: {', '.join(missing_others[:5])}")
        if "https://tinyblood.com/" not in text:
            errors.append(f"{rel}: must link to https://tinyblood.com/ in Used in Production")
        if mark_path not in links and "assets/blood-i18n-mark.svg" not in text:
            errors.append(f"{rel}: must include assets/blood-i18n-mark.svg")
        if expected_tc and expected_tc not in text:
            errors.append(f"{rel}: must pin `{expected_tc}` in quick start manifest snippet")
        if expected_tag and expected_tag not in text:
            errors.append(f"{rel}: must cite `{expected_tag}` in quick start dependency snippet")


def extract_lint_dead(path: pathlib.Path) -> tuple[list[str], list[str]] | None:
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    idx = next((i for i, l in enumerate(lines) if l.lstrip().startswith("blood lint --dead")), -1)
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
    entries, targets, i = [], [], 0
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


def check_manifest_and_sync(errors: list[str]) -> None:
    pkg_text = (ROOT / "package.blood").read_text(encoding="utf-8")
    i18n_text = (ROOT / "i18n.blood").read_text(encoding="utf-8")
    ci_text = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    m_pkg_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', pkg_text)
    m_pkg_ver = re.search(r'version\s*:\s*"([^"]+)"', pkg_text)
    m_i18n_ver = re.search(r'pub\s+const\s+VERSION\s*:\s*str\s*=\s*"([^"]+)"', i18n_text)
    m_ci_tc = re.search(r'BLOOD_VERSION\s*:\s*"([^"]+)"', ci_text)

    if not m_pkg_tc or not m_ci_tc:
        errors.append("missing toolchain / BLOOD_VERSION pin in package.blood or ci.yml")
    elif m_pkg_tc.group(1) != m_ci_tc.group(1):
        errors.append(f"toolchain mismatch: package.blood `{m_pkg_tc.group(1)}` vs ci.yml `{m_ci_tc.group(1)}`")

    if not m_pkg_ver or not m_i18n_ver:
        errors.append("missing version pin in package.blood or i18n.blood")
    elif m_pkg_ver.group(1) != m_i18n_ver.group(1):
        errors.append(f"version mismatch: package.blood `{m_pkg_ver.group(1)}` vs i18n.blood `{m_i18n_ver.group(1)}`")

    if "caps: []" not in pkg_text or "allow_ffi" in pkg_text or "ffi:" in pkg_text:
        errors.append("package.blood must declare caps: [] with zero FFI")

    gate_lint = extract_lint_dead(ROOT / "scripts" / "gate.sh")
    hook_lint = extract_lint_dead(ROOT / ".githooks" / "pre-commit")
    if gate_lint is None or hook_lint is None or gate_lint != hook_lint:
        errors.append("`scripts/gate.sh` and `.githooks/pre-commit` differ in `blood lint --dead` flags")


def check_github_yaml(repo_files: list[str], errors: list[str]) -> None:
    targets = [r for r in repo_files if r.endswith((".yml", ".yaml", ".md"))]
    ruby = shutil.which("ruby")
    if ruby:
        script = (
            'require "yaml"; require "date"; root = ARGV.shift; '
            'ARGV.each do |rel| p = File.join(root, rel); next unless File.file?(p); t = File.read(p); '
            'if rel.end_with?(".yml", ".yaml"); begin YAML.safe_load(t, permitted_classes: [Date, Time]); rescue => e; puts "#{rel}: #{e.message}"; end; '
            'elsif t.start_with?("---\\n"); ps = t.split(/^---\\s*$/, 3); next if ps.length < 3; '
            'begin d = YAML.safe_load(ps[1], permitted_classes: [Date, Time]); '
            'd.each { |k, v| v.each_with_index { |x, i| puts "#{rel}: frontmatter #{k}[#{i}] parsed as #{x.class} instead of String" unless x.is_a?(String) } if v.is_a?(Array) } if d.is_a?(Hash); '
            'rescue => e; puts "#{rel}: #{e.message}"; end; end; end'
        )
        res = subprocess.run([ruby, "-e", script, str(ROOT), *targets], capture_output=True, text=True, check=False)
        if res.returncode != 0:
            errors.append(f"YAML check failed (exit {res.returncode}): {res.stderr.strip()}")
        for line in res.stdout.splitlines():
            if line.strip():
                errors.append(f"YAML syntax error: {line.strip()}")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    repo_files = list_repo_files()

    check_roles_and_ownership(repo_files, errors)
    check_line_limits_and_hygiene(repo_files, warnings, errors)
    resolved_links = check_markdown_links(errors)
    check_readme_parity(resolved_links, errors)
    check_manifest_and_sync(errors)
    check_github_yaml(repo_files, errors)

    for w in warnings:
        print(f"[check-harness] warn: {w}")
    if errors:
        for e in errors:
            print(f"[check-harness] error: {e}", file=sys.stderr)
        return 1

    print("[check-harness] ok (3 roles, 100% ownership, <=650 lines, 0 hygiene issues, links/anchors/15-README parity, synced)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
