#!/usr/bin/env python3
"""AI harness, 4-role ownership, vendor-ban, AGENTS.md caps, skills, stale-claims, hygiene, links, CI & 15-README sensor."""

from __future__ import annotations

from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

sys.dont_write_bytecode = True

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from ci_audit import check_ci_and_sync, check_yaml_syntax  # noqa: E402
from markdown_links import check_markdown_links, check_readme_parity  # noqa: E402
from yaml_frontmatter import parse_yaml_frontmatter  # noqa: E402

ROOT = SCRIPT_DIR.parent

REQUIRED_ROLE_KEYS = {
    "name", "owns", "reads", "forbidden", "required_skills", "gate_commands", "handoff_contract",
}
ROLE_LIST_KEYS = ("owns", "reads", "forbidden", "required_skills", "gate_commands", "handoff_contract")
EXPECTED_ROLES = {
    "core-standards-engineer",
    "message-catalog-engineer",
    "ecosystem-bridges-engineer",
    "docs-qa-release-auditor",
}
ALLOWED_SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

ROOT_AGENTS_MAX_LINES = 100
NESTED_AGENTS_MAX_LINES = 80
SKILL_MAX_LINES = 150
SKILL_DESC_MAX_CHARS = 300
LINE_SOFT_LIMIT = 500
LINE_HARD_LIMIT = 650

CODE_EXTS = {".blood", ".py", ".sh"}
HYGIENE_EXTS = {".blood", ".py", ".sh", ".md", ".yml", ".yaml", ".svg", ".txt", ".json"}

FORBIDDEN_VENDOR_FILES = {
    "agent.md", "claude.md", "claude.local.md", "gemini.md", "gemini.local.md", "codex.md",
    "cursor.md", "copilot.md", "opencode.md", "antigravity.md", "windsurf.md", ".cursorrules",
    ".clinerules", ".windsurfrules", ".roorules", ".aider.conf.yml", "copilot-instructions.md",
    ".claudeignore", ".cursorignore", ".geminiignore", ".aiderignore",
}
FORBIDDEN_VENDOR_DIRS = (
    ".claude/", ".gemini/", ".cursor/", ".windsurf/", ".cline/", ".roo/", ".codex/", ".opencode/",
    ".agent/", "_agent/", "_agents/", ".antigravity/", ".kilocode/", ".continue/", ".amazonq/",
    ".trae/", ".junie/", ".kiro/", ".augment/", ".qoder/",
    ".github/instructions/", ".github/prompts/", ".github/agents/",
)

EM_DASH = "\u2014"
HOME_PREFIXES = (chr(47) + "Users" + chr(47), chr(47) + "home" + chr(47))
OWNER_GITHUB_REPO_RE = re.compile(r"github\.com/fernandox7/([a-z0-9_.-]+)", re.IGNORECASE)
ALLOWED_OWNER_REPOS = {"blood-i18n"}


def list_repo_files(errors: list[str], root: Path = ROOT) -> list[str]:
    """Lists tracked and non-ignored untracked files in `root` via git."""
    res = subprocess.run(
        ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        errors.append(f"git ls-files failed (exit {res.returncode}): {res.stderr.strip()}")
        return []
    files = {
        rel
        for raw in res.stdout.splitlines()
        if (rel := raw.strip())
        and rel not in (".blood", "dist")
        and not rel.startswith((".blood/", "dist/"))
        and (root / rel).is_file()
    }
    return sorted(files)


def _norm_own(path: str) -> str:
    return path.strip().rstrip("/")


def _owns_match(rel: str, pat: str) -> bool:
    np = _norm_own(pat)
    return rel == np or rel.startswith(np + "/")


def _paths_overlap(a: str, b: str) -> bool:
    na, nb = _norm_own(a), _norm_own(b)
    return na == nb or na.startswith(nb + "/") or nb.startswith(na + "/")


def check_vendor_agnostic(repo_files: list[str], errors: list[str]) -> None:
    """Rejects vendor-specific agent files/directories and mis-cased AGENTS.md/SKILL.md."""
    for rel in repo_files:
        low = rel.lower()
        base = PurePosixPath(rel).name
        low_base = base.lower()
        if low_base in FORBIDDEN_VENDOR_FILES or low_base.endswith(".instructions.md"):
            errors.append(
                f"{rel}: forbidden vendor-specific agent file (use AGENTS.md and .agents/skills/ instead)"
            )
        if low_base in ("agents.md", "skill.md"):
            expected = "AGENTS.md" if low_base == "agents.md" else "SKILL.md"
            if base != expected:
                errors.append(f"{rel}: mis-cased `{base}` must be exact uppercase for Linux portability")
        for d in FORBIDDEN_VENDOR_DIRS:
            if low.startswith(d) or f"/{d}" in low:
                errors.append(f"{rel}: forbidden vendor-specific agent directory `{d}` (use .agents/ instead)")


def check_agents_docs(
    repo_files: list[str], resolved_links: dict[Path, set[Path]], errors: list[str], root: Path = ROOT
) -> None:
    """Enforces AGENTS.md line caps and root-to-nested link discovery."""
    root_agents = root / "AGENTS.md"
    if not root_agents.is_file():
        errors.append("AGENTS.md: root AGENTS.md is missing")
        return
    root_lines = len(root_agents.read_text(encoding="utf-8").splitlines())
    if not 1 <= root_lines <= ROOT_AGENTS_MAX_LINES:
        errors.append(f"AGENTS.md: {root_lines} lines must be 1..{ROOT_AGENTS_MAX_LINES}")
    root_links = resolved_links.get(root_agents.resolve(), set())
    for rel in repo_files:
        if rel == "AGENTS.md" or PurePosixPath(rel).name != "AGENTS.md":
            continue
        p = root / rel
        nlines = len(p.read_text(encoding="utf-8").splitlines())
        if not 1 <= nlines <= NESTED_AGENTS_MAX_LINES:
            errors.append(f"{rel}: {nlines} lines must be 1..{NESTED_AGENTS_MAX_LINES}")
        if p.resolve() not in root_links:
            errors.append(f"{rel}: nested AGENTS.md is not linked from root AGENTS.md")


def check_roles_skills_and_ownership(
    repo_files: list[str], resolved_links: dict[Path, set[Path]], errors: list[str], root: Path = ROOT
) -> int:
    """Validates 4-role schemas, 100% zero-overlap ownership, and progressive skill contracts."""
    role_files = sorted((root / ".agents" / "roles").glob("*.md"))
    if not role_files:
        errors.append(".agents/roles/: no role files found")
        return 0

    seen_names: set[str] = set()
    ownerships: list[tuple[str, str]] = []
    referenced_skills: set[str] = set()
    skills_dir = root / ".agents" / "skills"

    for rf in role_files:
        rel_rf = rf.relative_to(root)
        fm, err = parse_yaml_frontmatter(rf, root)
        if err or fm is None:
            errors.append(err or f"{rel_rf}: invalid frontmatter")
            continue
        missing, extra = REQUIRED_ROLE_KEYS - set(fm), set(fm) - REQUIRED_ROLE_KEYS
        if missing or extra:
            if missing:
                errors.append(f"{rel_rf}: missing frontmatter keys: {sorted(missing)}")
            if extra:
                errors.append(f"{rel_rf}: unexpected frontmatter keys: {sorted(extra)}")
            continue
        name = fm["name"]
        if not isinstance(name, str) or name != rf.stem:
            errors.append(f"{rel_rf}: frontmatter `name` ({name!r}) must match filename `{rf.stem}`")
            continue
        seen_names.add(name)
        for lk in ROLE_LIST_KEYS:
            v = fm[lk]
            if not (isinstance(v, list) and v and all(isinstance(x, str) and x for x in v)):
                errors.append(f"{rel_rf}: `{lk}` must be a non-empty list of strings")
        owns = fm["owns"] if isinstance(fm["owns"], list) else []
        forb = fm["forbidden"] if isinstance(fm["forbidden"], list) else []
        for p_item in owns:
            ownerships.append((name, str(p_item)))
            if not (root / _norm_own(str(p_item))).exists():
                errors.append(f"{rel_rf}: `owns` path `{p_item}` does not exist")
            for f_item in forb:
                if _paths_overlap(str(p_item), str(f_item)):
                    errors.append(f"{rel_rf}: `owns` ({p_item}) overlaps own `forbidden` ({f_item})")
        for r_item in (fm["reads"] if isinstance(fm["reads"], list) else []):
            if not (root / _norm_own(str(r_item))).exists():
                errors.append(f"{rel_rf}: `reads` path `{r_item}` does not exist")
        for sk in (fm["required_skills"] if isinstance(fm["required_skills"], list) else []):
            referenced_skills.add(str(sk))
            if not (skills_dir / str(sk) / "SKILL.md").is_file():
                errors.append(f"{rel_rf}: required_skill `{sk}` missing")

    if seen_names != EXPECTED_ROLES:
        errors.append(f".agents/roles/: expected {sorted(EXPECTED_ROLES)}, found {sorted(seen_names)}")
    for i, (ra, pa) in enumerate(ownerships):
        for rb, pb in ownerships[i + 1 :]:
            if ra != rb and _paths_overlap(pa, pb):
                errors.append(f"role ownership overlap: `{ra}` ({pa}) vs `{rb}` ({pb})")

    root_links = resolved_links.get((root / "AGENTS.md").resolve(), set())
    idx_links = resolved_links.get((root / ".agents" / "AGENTS.md").resolve(), set())
    entries = sorted(skills_dir.iterdir()) if skills_dir.is_dir() else []
    for entry in entries:
        if not entry.is_dir():
            errors.append(f"{entry.relative_to(root)}: stray file directly in `.agents/skills/`")
    skill_dirs = [e for e in entries if e.is_dir()]
    if not skill_dirs:
        errors.append(".agents/skills/: no skills found")

    for sdir in skill_dirs:
        sk_name = sdir.name
        sk_file = sdir / "SKILL.md"
        if not sk_file.is_file():
            errors.append(f".agents/skills/{sk_name}/: missing SKILL.md")
            continue
        rel_sk = sk_file.relative_to(root)
        fm, err = parse_yaml_frontmatter(sk_file, root)
        if err or fm is None:
            errors.append(err or f"{rel_sk}: invalid frontmatter")
        else:
            extra_sk = set(fm) - ALLOWED_SKILL_KEYS
            if extra_sk:
                errors.append(f"{rel_sk}: unexpected frontmatter keys: {sorted(extra_sk)}")
            fm_name, fm_desc = fm.get("name"), fm.get("description")
            if not isinstance(fm_name, str) or fm_name != sk_name:
                errors.append(f"{rel_sk}: frontmatter `name` ({fm_name!r}) must match folder `{sk_name}`")
            elif not SKILL_NAME_RE.match(fm_name) or len(fm_name) > 64:
                errors.append(f"{rel_sk}: invalid skill `name` `{fm_name}`")
            if not isinstance(fm_desc, str) or not fm_desc.strip() or len(fm_desc) > SKILL_DESC_MAX_CHARS:
                errors.append(f"{rel_sk}: `description` must be a non-empty 1..{SKILL_DESC_MAX_CHARS} char string")
            if "metadata" in fm and not isinstance(fm["metadata"], dict):
                errors.append(f"{rel_sk}: `metadata` must be a key-value mapping")
        sk_lines = len(sk_file.read_text(encoding="utf-8").splitlines())
        if sk_lines > SKILL_MAX_LINES:
            errors.append(f"{rel_sk}: {sk_lines} lines exceeds {SKILL_MAX_LINES}-line skill cap")
        for cond, where in (
            (sk_name not in referenced_skills, "any role `required_skills`"),
            (sk_file.resolve() not in idx_links, "`.agents/AGENTS.md`"),
            (sk_file.resolve() not in root_links, "root `AGENTS.md`"),
        ):
            if cond:
                errors.append(f"orphaned skill `{sk_name}`: not referenced in {where}")

    unowned: list[str] = []
    multi_owned: list[str] = []
    for rel in repo_files:
        owners = {role for role, pat in ownerships if _owns_match(rel, pat)}
        if not owners:
            unowned.append(rel)
        elif len(owners) > 1:
            multi_owned.append(f"{rel} ({sorted(owners)})")
    if unowned:
        suffix = " ..." if len(unowned) > 10 else ""
        errors.append(f"unowned files ({len(unowned)}): {', '.join(unowned[:10])}{suffix}")
    if multi_owned:
        errors.append(f"multiply-owned files ({len(multi_owned)}): {', '.join(multi_owned[:10])}")
    return len(skill_dirs)


def check_stale_claims(repo_files: list[str], errors: list[str], root: Path = ROOT) -> None:
    """Blocks retired claims registered in `docs/stale-claims.txt` across active docs/CI/hooks."""
    claims_path = root / "docs" / "stale-claims.txt"
    if not claims_path.is_file():
        errors.append("docs/stale-claims.txt is missing")
        return
    rules: list[tuple[str, re.Pattern[str] | None]] = []
    for lineno, raw in enumerate(claims_path.read_text(encoding="utf-8").splitlines(), 1):
        entry = raw.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.startswith("re:"):
            try:
                rules.append((entry, re.compile(entry[3:])))
            except re.error as exc:
                errors.append(f"docs/stale-claims.txt:{lineno}: invalid regex `{entry}`: {exc}")
        else:
            rules.append((entry, None))
    if not rules:
        errors.append("docs/stale-claims.txt contains no active retired-claim rules")
        return

    skip = {"CHANGELOG.md", "docs/stale-claims.txt"}
    for rel in repo_files:
        if rel in skip:
            continue
        is_target = (
            rel.endswith(".md")
            or rel.startswith((".github/", ".githooks/"))
            or (rel.startswith("scripts/") and rel.endswith(".sh"))
        )
        if not is_target:
            continue
        lines = (root / rel).read_text(encoding="utf-8", errors="ignore").splitlines()
        for idx, line in enumerate(lines, 1):
            for label, rx in rules:
                matched = (rx.search(line) is not None) if rx is not None else (label in line)
                if matched:
                    errors.append(f"{rel}:{idx}: matches retired claim `{label}` (see docs/stale-claims.txt)")


def check_line_limits_and_hygiene(
    repo_files: list[str], warnings: list[str], errors: list[str], root: Path = ROOT
) -> None:
    """Enforces code line limits, zero em dashes, zero local home paths, and zero private repo links."""
    for rel in repo_files:
        p = root / rel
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
            for pfx in HOME_PREFIXES:
                if pfx in text:
                    errors.append(f"{rel}: contains local home path prefix {pfx!r}")
            for m in OWNER_GITHUB_REPO_RE.finditer(text):
                repo_name = m.group(1).removesuffix(".git").lower()
                if repo_name not in ALLOWED_OWNER_REPOS:
                    errors.append(f"{rel}: contains forbidden private repo reference `github.com/FernandoX7/{m.group(1)}`")


def main(root: Path = ROOT) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    repo_files = list_repo_files(errors, root)
    check_vendor_agnostic(repo_files, errors)
    resolved_links = check_markdown_links(repo_files, errors, root)
    check_agents_docs(repo_files, resolved_links, errors, root)
    skill_count = check_roles_skills_and_ownership(repo_files, resolved_links, errors, root)
    check_stale_claims(repo_files, errors, root)
    check_line_limits_and_hygiene(repo_files, warnings, errors, root)
    check_readme_parity(resolved_links, errors, root)
    check_ci_and_sync(errors, root)
    check_yaml_syntax(repo_files, warnings, errors, root)

    for w in warnings:
        print(f"[check-harness] warn: {w}")
    if errors:
        for e in errors:
            print(f"[check-harness] error: {e}", file=sys.stderr)
        return 1
    print(
        f"[check-harness] ok (agent-agnostic, AGENTS.md caps, {len(EXPECTED_ROLES)} roles, "
        f"{skill_count} skills, 0 stale claims, links/CI/15-README parity)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
