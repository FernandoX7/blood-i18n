#!/usr/bin/env python3
"""AI harness, 3-role ownership, vendor-ban, AGENTS.md caps, skill schema, stale-claims, hygiene, link/anchor, CI, and 15-README parity sensor."""

from __future__ import annotations
from pathlib import Path, PurePosixPath
import json, re, shutil, subprocess, sys, unicodedata, urllib.parse

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_ROLE_KEYS = {"name", "owns", "reads", "forbidden", "required_skills", "gate_commands", "handoff_contract"}
ROLE_LIST_KEYS = ("owns", "reads", "forbidden", "required_skills", "gate_commands", "handoff_contract")
EXPECTED_ROLES = {"core-standards-engineer", "message-catalog-engineer", "docs-qa-release-auditor"}
ALLOWED_SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
README_LANGS = ("es", "zh-hans", "hi", "fr", "de", "ja", "pt-br", "nl", "ko", "pl", "it", "ru", "tr", "id")
ROOT_AGENTS_MAX_LINES, NESTED_AGENTS_MAX_LINES = 100, 80
SKILL_MAX_LINES, SKILL_DESC_MAX_CHARS = 150, 300
LINE_SOFT_LIMIT, LINE_HARD_LIMIT = 500, 650
CODE_EXTS, HYGIENE_EXTS = {".blood", ".py", ".sh"}, {".blood", ".py", ".sh", ".md", ".yml", ".yaml", ".svg", ".txt"}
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
YAML_BLOCK_RE = re.compile(r"^([>|])(?:([+-])([1-9])?|([1-9])([+-])?)?(?:\s+#.*)?$")
EM_DASH = "\u2014"
HOME_PREFIXES = (chr(47) + "Users" + chr(47), chr(47) + "home" + chr(47))
OWNER_GITHUB_REPO_RE = re.compile(r"github\.com/fernandox7/([a-z0-9_.-]+)", re.IGNORECASE)
ALLOWED_OWNER_REPOS = {"blood-i18n"}
MD_LINK_RE = re.compile(r"!?\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)]+)\)")
MD_INNER_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_REF_RE = re.compile(r"""<(?:a|img)\b[^>]*?\b(?:href|src)=["']([^"']+)["']""", re.IGNORECASE)
ANCHOR_TAG_RE = re.compile(r"""<a\b[^>]*?\b(?:id|name)=["']([^"']+)["']""", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
ACTION_USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)")
ACTION_SHA_RE = re.compile(r"@[0-9a-f]{40}$")


def list_repo_files(errors: list[str]) -> list[str]:
    res = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard"], capture_output=True, text=True, check=False)
    if res.returncode != 0:
        errors.append(f"git ls-files failed (exit {res.returncode}): {res.stderr.strip()}")
        return []
    return sorted({rel for raw in res.stdout.splitlines() if (rel := raw.strip()) and rel not in (".blood", "dist") and not rel.startswith((".blood/", "dist/")) and (ROOT / rel).is_file()})

def unquote_yaml(val: str) -> str:
    s = val.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return re.sub(r'\\(["\\nt])', lambda m: {'"': '"', "\\": "\\", "n": "\n", "t": "\t"}[m.group(1)], s[1:-1])
    if len(s) >= 2 and s[0] == "'" and s[-1] == "'": return s[1:-1].replace("''", "'")
    return s

def _finish_yaml_block(style: str, chomp: str, raw_lines: list[str], exp_ind: int | None, parent_ind: int, rel: Path) -> tuple[str | None, str | None]:
    if exp_ind is not None: exp_ind += parent_ind
    else:
        first_idx = next((idx for idx, l in enumerate(raw_lines) if l.strip(" \t")), None)
        if first_idx is None:
            return (None, f"{rel}: invalid tab in YAML block scalar indentation") if any("\t" in l for l in raw_lines) else ("\n" * len(raw_lines) if chomp == "+" else "", None)
        exp_ind = len(raw_lines[first_idx]) - len(raw_lines[first_idx].lstrip(" "))
        if any("\t" in l or len(l) > exp_ind for l in raw_lines[:first_idx]): return None, f"{rel}: invalid YAML block scalar leading indentation"
    if exp_ind <= parent_ind or any(l.strip(" ") and (len(l) - len(l.lstrip(" "))) < exp_ind for l in raw_lines): return None, f"{rel}: invalid YAML block scalar indentation"
    is_empty = lambda l: not l.strip(" ") and len(l) <= exp_ind
    end = len(raw_lines)
    while end > 0 and is_empty(raw_lines[end - 1]): end -= 1
    body, trail = raw_lines[:end], len(raw_lines) - end
    if not body: return ("\n" * trail if chomp == "+" else ""), None
    stripped = ["" if is_empty(l) else l[exp_ind:] for l in body]
    if style == "|": val = "\n".join(stripped)
    else:
        out, i, n = [], 0, len(stripped)
        while i < n:
            if stripped[i] == "":
                blanks = 0
                while i < n and stripped[i] == "": blanks, i = blanks + 1, i + 1
                if not out: out.append("\n" * blanks)
                elif i < n: out.append("\n" * (blanks + (1 if (out[-1].startswith((" ", "\t")) or stripped[i].startswith((" ", "\t"))) else 0)))
            else:
                if out and not out[-1].endswith("\n"): out.append("\n" if (out[-1].startswith((" ", "\t")) or stripped[i].startswith((" ", "\t"))) else " ")
                out.append(stripped[i]); i += 1
        val = "".join(out)
    return (val, None) if chomp == "-" else (val + "\n" + ("\n" * trail if chomp == "+" else ""), None)

def parse_yaml_frontmatter(path: Path) -> tuple[dict[str, object] | None, str | None]:
    text, rel = path.read_text(encoding="utf-8").replace("\r\n", "\n"), path.relative_to(ROOT)
    if not text.startswith("---\n"): return None, f"{rel}: missing YAML frontmatter"
    if not (m_end := re.search(r"\n---[ \t]*(?:\n|$)", text[4:])): return None, f"{rel}: unterminated YAML frontmatter"
    data: dict[str, object] = {}
    cur: str | None = None
    blk: tuple[dict[str, object], str, str, str, list[str], int | None, int] | None = None
    for raw in text[4 : 4 + m_end.start()].split("\n"):
        if blk is not None:
            if not raw.strip(" ") or (len(raw) - len(raw.lstrip(" "))) > blk[6]: blk[4].append(raw); continue
            val, err = _finish_yaml_block(blk[2], blk[3], blk[4], blk[5], blk[6], rel)
            if err is not None: return None, err
            blk[0][blk[1]], blk = val, None
        line = _strip_yaml_comment_line(raw).rstrip()
        if not line: continue
        if (lm := re.match(r"^(\s+)-\s+(.*)$", line)) and cur is not None:
            data[cur] = [] if data[cur] is None else data[cur]
            if not isinstance(data[cur], list): return None, f"{rel}: unexpected list item: {line}"
            data[cur].append(unquote_yaml(lm.group(2)))  # type: ignore[union-attr]
        elif line.startswith(" ") and ":" in line and cur is not None:
            data[cur] = {} if data[cur] is None else data[cur]
            if not isinstance(data[cur], dict): return None, f"{rel}: unexpected mapping entry: {line}"
            m_ind, (mk, _, mv) = len(line) - len(line.lstrip(" ")), line.strip().partition(":")
            k_sub, vs_sub = unquote_yaml(mk), mv.strip()
            if bm := YAML_BLOCK_RE.match(vs_sub):
                blk = (data[cur], k_sub, bm.group(1), bm.group(2) or bm.group(5) or "", [], int(bm.group(3) or bm.group(4)) if (bm.group(3) or bm.group(4)) else None, m_ind)  # type: ignore[arg-type]
            else: data[cur][k_sub] = unquote_yaml(vs_sub)  # type: ignore[index]
        elif ":" in line and not line.startswith((" ", "\t")):
            key, _, val_raw = line.partition(":")
            k, vs = unquote_yaml(key), val_raw.strip()
            if not vs: data[k], cur = None, k
            elif bm := YAML_BLOCK_RE.match(vs):
                blk, cur = (data, k, bm.group(1), bm.group(2) or bm.group(5) or "", [], int(bm.group(3) or bm.group(4)) if (bm.group(3) or bm.group(4)) else None, 0), None
            else: data[k], cur = unquote_yaml(vs), None
        else: return None, f"{rel}: unsupported frontmatter line: {line}"
    if blk is not None:
        val, err = _finish_yaml_block(blk[2], blk[3], blk[4], blk[5], blk[6], rel)
        if err is not None: return None, err
        blk[0][blk[1]] = val
    return data, None

def norm_own(p: str) -> str: return p.strip().rstrip("/")
def owns_match(rel: str, pat: str) -> bool: return rel == (np := norm_own(pat)) or rel.startswith(np + "/")
def paths_overlap(a: str, b: str) -> bool:
    na, nb = norm_own(a), norm_own(b)
    return na == nb or na.startswith(nb + "/") or nb.startswith(na + "/")


def check_vendor_agnostic(repo_files: list[str], errors: list[str]) -> None:
    for rel in repo_files:
        low, base = rel.lower(), PurePosixPath(rel).name
        low_base = base.lower()
        if low_base in FORBIDDEN_VENDOR_FILES or low_base.endswith(".instructions.md"): errors.append(f"{rel}: forbidden vendor-specific agent file (use AGENTS.md and .agents/skills/ instead)")
        if low_base in ("agents.md", "skill.md") and base != ("AGENTS.md" if low_base == "agents.md" else "SKILL.md"): errors.append(f"{rel}: mis-cased `{base}` must be exact uppercase for Linux portability")
        errors.extend(f"{rel}: forbidden vendor-specific agent directory `{d}` (use .agents/ instead)" for d in FORBIDDEN_VENDOR_DIRS if low.startswith(d) or f"/{d}" in low)

def check_agents_docs(repo_files: list[str], resolved_links: dict[Path, set[Path]], errors: list[str]) -> None:
    if not (root_agents := ROOT / "AGENTS.md").is_file(): errors.append("AGENTS.md: root AGENTS.md is missing"); return
    if not 1 <= (n := len(root_agents.read_text(encoding="utf-8").splitlines())) <= ROOT_AGENTS_MAX_LINES: errors.append(f"AGENTS.md: {n} lines must be 1..{ROOT_AGENTS_MAX_LINES}")
    root_links = resolved_links.get(root_agents.resolve(), set())
    for rel in repo_files:
        if rel == "AGENTS.md" or PurePosixPath(rel).name != "AGENTS.md": continue
        p = ROOT / rel
        if not 1 <= (nl := len(p.read_text(encoding="utf-8").splitlines())) <= NESTED_AGENTS_MAX_LINES: errors.append(f"{rel}: {nl} lines must be 1..{NESTED_AGENTS_MAX_LINES}")
        if p.resolve() not in root_links: errors.append(f"{rel}: nested AGENTS.md is not linked from root AGENTS.md")

def check_roles_skills_and_ownership(repo_files: list[str], resolved_links: dict[Path, set[Path]], errors: list[str]) -> int:
    if not (role_files := sorted((ROOT / ".agents" / "roles").glob("*.md"))): errors.append(".agents/roles/: no role files found"); return 0
    seen_names, ownerships, referenced_skills, skills_dir = set(), [], set(), ROOT / ".agents" / "skills"
    for rf in role_files:
        rel_rf, (fm, err) = rf.relative_to(ROOT), parse_yaml_frontmatter(rf)
        if err or fm is None: errors.append(err or f"{rel_rf}: invalid frontmatter"); continue
        missing, extra = REQUIRED_ROLE_KEYS - set(fm), set(fm) - REQUIRED_ROLE_KEYS
        if missing or extra:
            if missing: errors.append(f"{rel_rf}: missing frontmatter keys: {sorted(missing)}")
            if extra: errors.append(f"{rel_rf}: unexpected frontmatter keys: {sorted(extra)}")
            continue
        if not isinstance(name := fm["name"], str) or name != rf.stem: errors.append(f"{rel_rf}: frontmatter `name` ({name!r}) must match filename `{rf.stem}`"); continue
        seen_names.add(name)
        errors.extend(f"{rel_rf}: `{lk}` must be a non-empty list of strings" for lk in ROLE_LIST_KEYS if not (isinstance(v := fm[lk], list) and v and all(isinstance(x, str) and x for x in v)))
        owns, forb = (fm["owns"] if isinstance(fm["owns"], list) else []), (fm["forbidden"] if isinstance(fm["forbidden"], list) else [])
        for p_item in owns:
            ownerships.append((name, str(p_item)))
            if not (ROOT / norm_own(str(p_item))).exists(): errors.append(f"{rel_rf}: `owns` path `{p_item}` does not exist")
            errors.extend(f"{rel_rf}: `owns` ({p_item}) overlaps own `forbidden` ({f})" for f in forb if paths_overlap(str(p_item), str(f)))
        errors.extend(f"{rel_rf}: `reads` path `{r}` does not exist" for r in (fm["reads"] if isinstance(fm["reads"], list) else []) if not (ROOT / norm_own(str(r))).exists())
        for sk in (fm["required_skills"] if isinstance(fm["required_skills"], list) else []):
            referenced_skills.add(str(sk))
            if not (skills_dir / str(sk) / "SKILL.md").is_file(): errors.append(f"{rel_rf}: required_skill `{sk}` missing")
    if seen_names != EXPECTED_ROLES: errors.append(f".agents/roles/: expected {sorted(EXPECTED_ROLES)}, found {sorted(seen_names)}")
    for i, (ra, pa) in enumerate(ownerships): errors.extend(f"role ownership overlap: `{ra}` ({pa}) vs `{rb}` ({pb})" for rb, pb in ownerships[i + 1 :] if ra != rb and paths_overlap(pa, pb))
    root_links, idx_links = resolved_links.get((ROOT / "AGENTS.md").resolve(), set()), resolved_links.get((ROOT / ".agents" / "AGENTS.md").resolve(), set())
    entries = sorted(skills_dir.iterdir()) if skills_dir.is_dir() else []
    errors.extend(f"{e.relative_to(ROOT)}: stray file directly in `.agents/skills/`" for e in entries if not e.is_dir())
    if not (skill_dirs := [e for e in entries if e.is_dir()]): errors.append(".agents/skills/: no skills found")
    for sdir in skill_dirs:
        sk_name, sk_file = sdir.name, sdir / "SKILL.md"
        if not sk_file.is_file(): errors.append(f".agents/skills/{sk_name}/: missing SKILL.md"); continue
        rel_sk, (fm, err) = sk_file.relative_to(ROOT), parse_yaml_frontmatter(sk_file)
        if err or fm is None: errors.append(err or f"{rel_sk}: invalid frontmatter")
        else:
            if extra_sk := set(fm) - ALLOWED_SKILL_KEYS: errors.append(f"{rel_sk}: unexpected frontmatter keys: {sorted(extra_sk)}")
            fm_name, fm_desc = fm.get("name"), fm.get("description")
            if not isinstance(fm_name, str) or fm_name != sk_name: errors.append(f"{rel_sk}: frontmatter `name` ({fm_name!r}) must match folder `{sk_name}`")
            elif not SKILL_NAME_RE.match(fm_name) or len(fm_name) > 64: errors.append(f"{rel_sk}: invalid skill `name` `{fm_name}`")
            if not isinstance(fm_desc, str) or not fm_desc.strip() or len(fm_desc) > SKILL_DESC_MAX_CHARS: errors.append(f"{rel_sk}: `description` must be a non-empty 1..{SKILL_DESC_MAX_CHARS} char string")
            if "metadata" in fm and not isinstance(fm["metadata"], dict): errors.append(f"{rel_sk}: `metadata` must be a key-value mapping")
        if (sk_lines := len(sk_file.read_text(encoding="utf-8").splitlines())) > SKILL_MAX_LINES: errors.append(f"{rel_sk}: {sk_lines} lines exceeds {SKILL_MAX_LINES}-line skill cap")
        errors.extend(f"orphaned skill `{sk_name}`: not referenced in {w}" for c, w in ((sk_name not in referenced_skills, "any role `required_skills`"), (sk_file.resolve() not in idx_links, "`.agents/AGENTS.md`"), (sk_file.resolve() not in root_links, "root `AGENTS.md`")) if c)
    unowned, multi_owned = [], []
    for rel in repo_files:
        owners = {role for role, pat in ownerships if owns_match(rel, pat)}
        if not owners: unowned.append(rel)
        elif len(owners) > 1: multi_owned.append(f"{rel} ({sorted(owners)})")
    if unowned: errors.append(f"unowned files ({len(unowned)}): {', '.join(unowned[:10])}" + (" ..." if len(unowned) > 10 else ""))
    if multi_owned: errors.append(f"multiply-owned files ({len(multi_owned)}): {', '.join(multi_owned[:10])}")
    return len(skill_dirs)

def check_stale_claims(repo_files: list[str], errors: list[str]) -> None:
    if not (claims_path := ROOT / "docs" / "stale-claims.txt").is_file(): errors.append("docs/stale-claims.txt is missing"); return
    rules: list[tuple[str, re.Pattern[str] | None]] = []
    for lineno, raw in enumerate(claims_path.read_text(encoding="utf-8").splitlines(), 1):
        if not (entry := raw.strip()) or entry.startswith("#"): continue
        if entry.startswith("re:"):
            try: rules.append((entry, re.compile(entry[3:])))
            except re.error as exc: errors.append(f"docs/stale-claims.txt:{lineno}: invalid regex `{entry}`: {exc}")
        else: rules.append((entry, None))
    if not rules: errors.append("docs/stale-claims.txt contains no active retired-claim rules"); return
    skip = {"CHANGELOG.md", "docs/stale-claims.txt", "scripts/check-harness.py", "scripts/check-arch.py"}
    for rel in repo_files:
        if rel in skip or not (rel.endswith(".md") or rel.startswith((".github/", ".githooks/")) or (rel.startswith("scripts/") and rel.endswith(".sh"))): continue
        for idx, line in enumerate((ROOT / rel).read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            errors.extend(f"{rel}:{idx}: matches retired claim `{label}` (see docs/stale-claims.txt)" for label, rx in rules if ((rx.search(line) is not None) if rx is not None else (label in line)))

def check_line_limits_and_hygiene(repo_files: list[str], warnings: list[str], errors: list[str]) -> None:
    for rel in repo_files:
        p, is_hook = ROOT / rel, rel.startswith(".githooks/")
        is_code, is_hygiene = p.suffix in CODE_EXTS or is_hook, p.suffix in HYGIENE_EXTS or is_hook
        if not is_code and not is_hygiene: continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        if is_code:
            if (nlines := len(text.splitlines())) > LINE_HARD_LIMIT: errors.append(f"{rel}: {nlines} lines exceeds {LINE_HARD_LIMIT}-line hard limit")
            elif nlines > LINE_SOFT_LIMIT: warnings.append(f"{rel}: {nlines} lines exceeds {LINE_SOFT_LIMIT}-line soft target")
        if is_hygiene:
            if EM_DASH in text: errors.append(f"{rel}: contains forbidden em dash (U+2014)")
            errors.extend(f"{rel}: contains local home path prefix {pfx!r}" for pfx in HOME_PREFIXES if pfx in text)
            errors.extend(f"{rel}: contains forbidden private repo reference `github.com/FernandoX7/{m.group(1)}`" for m in OWNER_GITHUB_REPO_RE.finditer(text) if m.group(1).removesuffix(".git").lower() not in ALLOWED_OWNER_REPOS)

def strip_fenced_and_inline_code(text: str) -> tuple[str, str]:
    kept, in_fence, fence_char, fence_len = [], False, "", 0
    for line in text.splitlines():
        s = line.lstrip()
        if not in_fence:
            if m := re.match(r"^(`{3,}|~{3,})", s):
                in_fence, fence_char, fence_len = True, m.group(1)[0], len(m.group(1))
                continue
            kept.append(line)
        elif re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", s): in_fence = False
    no_fenced = "\n".join(kept)
    return no_fenced, re.sub(r"(`+)[^\n]*?\1", "", no_fenced)

def github_slug(heading_text: str) -> str:
    txt = re.sub(r"<[^>]+>", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text))
    for ch in ("`", "*", "_", "~"): txt = txt.replace(ch, "")
    return "".join("-" if ch == " " else ch for ch in txt.strip().lower() if ch in (" ", "-", "_") or unicodedata.category(ch)[:1] in ("L", "N", "M"))

def collect_anchors(md_path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if (resolved := md_path.resolve()) in cache: return cache[resolved]
    anchors: set[str] = set()
    if resolved.is_file():
        no_fenced, _ = strip_fenced_and_inline_code(resolved.read_text(encoding="utf-8", errors="ignore"))
        anchors.update(m.group(1).strip() for m in ANCHOR_TAG_RE.finditer(no_fenced))
        counts: dict[str, int] = {}
        for line in no_fenced.splitlines():
            if (hm := HEADING_RE.match(line.strip())) and (base := github_slug(hm.group(2))):
                cnt = counts.get(base, 0)
                counts[base] = cnt + 1
                anchors.add(base if cnt == 0 else f"{base}-{cnt}")
    cache[resolved] = anchors
    return anchors

def _clean_md_target(raw: str) -> str:
    r = raw.strip()
    return r[1 : r.index(">")].strip() if r.startswith("<") and ">" in r else r.split(" ", 1)[0].strip()

def check_markdown_links(repo_files: list[str], errors: list[str]) -> dict[Path, set[Path]]:
    anchor_cache, resolved_links, root_res = {}, {}, ROOT.resolve()
    for md in sorted({ROOT / rel for rel in repo_files if rel.endswith(".md")}):
        rel = md.relative_to(ROOT)
        _, no_inline = strip_fenced_and_inline_code(md.read_text(encoding="utf-8", errors="ignore"))
        targets = [m.group(1).strip() for m in HTML_REF_RE.finditer(no_inline)]
        for m in MD_LINK_RE.finditer(no_inline):
            targets.append(_clean_md_target(m.group(2)))
            targets.extend(_clean_md_target(im.group(1)) for im in MD_INNER_LINK_RE.finditer(m.group(1)))
        links_set: set[Path] = set()
        for raw in targets:
            if not raw or raw.startswith(("http://", "https://", "mailto:", "data:", "$")): continue
            path_part, _, frag = raw.partition("#")
            if (path_part := path_part.split("?", 1)[0]).startswith("/"): errors.append(f"{rel}: absolute filesystem link `{raw}` is forbidden (use repo-relative paths)"); continue
            target = md.resolve() if not path_part else (md.parent / urllib.parse.unquote(path_part)).resolve()
            if not target.is_relative_to(root_res): errors.append(f"{rel}: relative link `{raw}` escapes repository root"); continue
            if path_part:
                if not target.exists(): errors.append(f"{rel}: broken relative link `{raw}`"); continue
                links_set.add(target)
            if frag and target.is_file() and target.suffix == ".md" and urllib.parse.unquote(frag) not in collect_anchors(target, anchor_cache): errors.append(f"{rel}: broken markdown anchor `#{frag}` in `{target.relative_to(root_res)}`")
        resolved_links[md.resolve()] = links_set
    return resolved_links

def check_readme_parity(resolved_links: dict[Path, set[Path]], errors: list[str]) -> None:
    readmes = [ROOT / "README.md"] + [ROOT / "docs" / "i18n" / f"README.{lang}.md" for lang in README_LANGS]
    if missing := [p for p in readmes if not p.is_file()]: errors.extend(f"missing localized README: {p.relative_to(ROOT)}" for p in missing); return
    all_resolved, mark_path = {p.resolve() for p in readmes}, (ROOT / "assets" / "blood-i18n-mark.svg").resolve()
    pkg_text = (ROOT / "package.blood").read_text(encoding="utf-8")
    m_tc, m_ver = re.search(r'toolchain\s*:\s*"([^"]+)"', pkg_text), re.search(r'version\s*:\s*"([^"]+)"', pkg_text)
    expected_tc, expected_tag = (f'toolchain: "{m_tc.group(1)}"' if m_tc else None), (f'tag: "v{m_ver.group(1)}"' if m_ver else None)
    for p in readmes:
        rel, text, links = p.relative_to(ROOT), p.read_text(encoding="utf-8", errors="ignore"), resolved_links.get(p.resolve(), set())
        if missing_others := sorted(o.relative_to(ROOT).as_posix() for o in (all_resolved - {p.resolve()} - links)): errors.append(f"{rel}: missing cross-links to other READMEs: {', '.join(missing_others[:5])}")
        if "https://tinyblood.com/" not in text: errors.append(f"{rel}: must link to https://tinyblood.com/ in Used in Production")
        if mark_path not in links and "assets/blood-i18n-mark.svg" not in text: errors.append(f"{rel}: must include assets/blood-i18n-mark.svg")
        if expected_tc and expected_tc not in text: errors.append(f"{rel}: must pin `{expected_tc}` in quick start manifest snippet")
        if expected_tag and expected_tag not in text: errors.append(f"{rel}: must cite `{expected_tag}` in quick start dependency snippet")

def _strip_yaml_comment_line(line: str) -> str:
    quote = ""
    for i, ch in enumerate(line):
        if quote:
            if ch == quote and (quote == "'" or i == 0 or line[i - 1] != "\\"): quote = ""
        elif ch in ("'", '"'): quote = ch
        elif ch == "#" and (i == 0 or line[i - 1].isspace()): return line[:i].rstrip()
    return line

def _step_block(lines: list[str], idx: int) -> str:
    is_seq = lambda s: s == "-" or s.startswith("- ")
    ind, start = len(lines[idx]) - len(lines[idx].lstrip()), idx
    while start > 0 and not is_seq(lines[start].lstrip()):
        prev = lines[start - 1]
        if prev.strip() and (len(prev) - len(prev.lstrip())) < ind:
            start -= 1 if is_seq(prev.lstrip()) else 0
            break
        start -= 1
    s_ind, out = len(lines[start]) - len(lines[start].lstrip()), [lines[start]]
    for nxt in lines[start + 1 :]:
        if nxt.strip() and ((ni := len(nxt) - len(nxt.lstrip())) < s_ind or (ni == s_ind and is_seq(nxt.lstrip()))): break
        out.append(nxt)
    return "\n".join(out)

def _has_write_permissions(wf_lines: list[str]) -> bool:
    wval = re.compile(r"""(?:^|:)\s*(?:(?:&\S+|!!\S+)\s+)*['"]?write['"]?(?=\s*[,}]|$)""", re.IGNORECASE)
    wall = re.compile(r"""(?:^|[\s:,{])(?:(?:&\S+|!!\S+)\s+)*['"]?write-all['"]?(?=\s*[,}]|$)""", re.IGNORECASE)
    pkey = re.compile(r"""(?:^\s*|[{,]\s*)['"]?permissions['"]?\s*:(.*)$""", re.IGNORECASE)
    perm_indent, flow_depth = None, 0
    for line in wf_lines:
        if not line.strip(): continue
        ind = len(line) - len(line.lstrip())
        if flow_depth > 0:
            if wval.search(line) or wall.search(line): return True
            flow_depth = max(0, flow_depth + line.count("{") - line.count("}"))
            continue
        if perm_indent is not None:
            if ind > perm_indent:
                if wval.search(line) or wall.search(line): return True
                if (delta := line.count("{") - line.count("}")) > 0: flow_depth = delta
                continue
            perm_indent = None
        if m := pkey.search(line):
            val = m.group(1).strip()
            if wall.search(val): return True
            if "{" in val:
                sub, bal, end_i = val[val.index("{") :], 0, -1
                for ci, ch in enumerate(sub):
                    bal += (1 if ch == "{" else -1 if ch == "}" else 0)
                    if bal == 0: end_i = ci; break
                if wval.search(sub[: end_i + 1] if end_i != -1 else sub) or wall.search(sub[: end_i + 1] if end_i != -1 else sub): return True
                if end_i == -1: flow_depth = bal
            elif wval.search(val): return True
            elif (not val or val.startswith(("&", "!"))) and re.match(r"""^\s*['"]?permissions['"]?\s*:""", line, re.IGNORECASE): perm_indent = ind
    return False

def _has_top_level_contents_read(wf_lines: list[str]) -> bool:
    in_perm = False
    for line in wf_lines:
        if not line.strip(): continue
        if in_perm:
            if not line.startswith(" "): in_perm = False
            elif re.match(r"""^\s+['"]?contents['"]?\s*:\s*['"]?read['"]?\s*$""", line): return True
        if not line.startswith(" ") and (m := re.match(r"""^['"]?permissions['"]?\s*:(.*)$""", line)):
            val = m.group(1).strip()
            if re.search(r"""\{[^}]*['"]?contents['"]?\s*:\s*['"]?read['"]?(?=\s*[,}])""", val): return True
            if not val or val.startswith("&"): in_perm = True
    return False

def _top_flow_has_timeout(text: str) -> bool:
    top, depth = [], 0
    for ch in text:
        if ch in "{[": depth += 1
        elif ch in "}]": depth -= 1
        elif depth == 1: top.append(ch)
    return bool(re.search(r"""(?:^|,)\s*['"]?timeout-minutes['"]?\s*:\s*[1-9]\d*(?=\s*,|$)""", "".join(top)))

def _audit_workflow_ast(rel: str, doc: object, errors: list[str]) -> None:
    if not isinstance(doc, dict): return
    add = lambda msg: errors.append(msg) if msg not in errors else None
    has_w = lambda v: (isinstance(v, str) and v.strip().lower() in ("write", "write-all")) or (isinstance(v, dict) and any(isinstance(x, str) and x.strip().lower() == "write" for x in v.values()))
    jobs = doc.get("jobs")
    if has_w(doc.get("permissions")) or (isinstance(jobs, dict) and any(isinstance(j, dict) and has_w(j.get("permissions")) for j in jobs.values())): add(f"{rel}: workflow must not grant write permissions")
    if rel == ".github/workflows/ci.yml" and not (isinstance(p := doc.get("permissions"), dict) and p.get("contents") == "read"): add(".github/workflows/ci.yml: must restrict `permissions` to `contents: read`")
    if isinstance(jobs, dict):
        for jname, jbody in jobs.items():
            if not isinstance(jbody, dict): continue
            tm = jbody.get("timeout-minutes")
            if isinstance(tm, bool) or not isinstance(tm, int) or tm <= 0: add(f"{rel}: job `{jname}` must set explicit `timeout-minutes`")
            for st in (jbody.get("steps") if isinstance(jbody.get("steps"), list) else []):
                if not isinstance(st, dict) or not isinstance(ref := st.get("uses"), str): continue
                if not ref.startswith("./") and not ACTION_SHA_RE.search(ref) and not any(f"{rel}:" in e and f"action `{ref}`" in e for e in errors): add(f"{rel}: action `{ref}` must be pinned to a 40-char commit SHA")
                if ref.startswith("actions/checkout@") and not (isinstance(w := st.get("with"), dict) and w.get("persist-credentials") is False) and not any(f"{rel}:" in e and "persist-credentials: false" in e for e in errors): add(f"{rel}: `actions/checkout` must set `persist-credentials: false`")

def check_ci_and_sync(errors: list[str]) -> None:
    pkg_text = (ROOT / "package.blood").read_text(encoding="utf-8")
    ci_lines = [_strip_yaml_comment_line(l) for l in (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8").splitlines()]
    ci_clean = "\n".join(ci_lines)
    m_pkg_tc, m_ci_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', pkg_text), re.search(r'BLOOD_VERSION\s*:\s*"([^"]+)"', ci_clean)
    if not m_pkg_tc or not m_ci_tc or m_pkg_tc.group(1) != m_ci_tc.group(1): errors.append("toolchain mismatch between package.blood and .github/workflows/ci.yml")
    if not _has_top_level_contents_read(ci_lines): errors.append(".github/workflows/ci.yml: must restrict `permissions` to `contents: read`")
    for pat, desc in ((r"sha256sum\s+-c\s+-", "must verify downloaded Blood tarball via `sha256sum -c -`"), (r"\./scripts/gate\.sh", "must invoke `./scripts/gate.sh`")):
        if not re.search(pat, ci_clean): errors.append(f".github/workflows/ci.yml: {desc}")
    wf_dir = ROOT / ".github" / "workflows"
    for wf in sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))):
        rel_wf, wf_lines = wf.relative_to(ROOT).as_posix(), [_strip_yaml_comment_line(l) for l in wf.read_text(encoding="utf-8").splitlines()]
        if _has_write_permissions(wf_lines): errors.append(f"{rel_wf}: workflow must not grant write permissions")
        in_jobs, job_indent, cur_job, job_prop_indent, job_has_timeout, flow_buf, flow_bal = False, None, None, None, False, "", 0
        for idx, line in enumerate(wf_lines):
            if m := ACTION_USES_RE.match(line):
                ref = m.group(1).strip("\"'")
                if not ref.startswith("./") and not ACTION_SHA_RE.search(ref): errors.append(f"{rel_wf}:{idx + 1}: action `{ref}` must be pinned to a 40-char commit SHA")
                if ref.startswith("actions/checkout@") and not re.search(r"persist-credentials:\s*false\b", _step_block(wf_lines, idx)): errors.append(f"{rel_wf}:{idx + 1}: `actions/checkout` must set `persist-credentials: false`")
            if re.match(r"""^['"]?jobs['"]?\s*:\s*$""", line): in_jobs = True
            elif in_jobs and line and not line.startswith(" "): in_jobs = False
            elif in_jobs and line.strip():
                if flow_bal > 0:
                    flow_buf += " " + line.strip(); flow_bal += line.count("{") - line.count("}")
                    if flow_bal <= 0: job_has_timeout, flow_bal = _top_flow_has_timeout(flow_buf), 0
                    continue
                ind = len(line) - len(line.lstrip())
                if (job_indent is None or ind == job_indent) and (jm := re.match(r"""^\s+(['"]?[a-zA-Z0-9_-]+['"]?)\s*:(.*)$""", line)):
                    if cur_job is not None and not job_has_timeout: errors.append(f"{rel_wf}: job `{cur_job}` must set explicit `timeout-minutes`")
                    job_indent, cur_job, job_prop_indent, job_has_timeout = (ind if job_indent is None else job_indent), jm.group(1).strip("\"'"), None, False
                    if "{" in (rest := jm.group(2).strip()):
                        flow_buf = rest[rest.index("{") :]; flow_bal = flow_buf.count("{") - flow_buf.count("}")
                        if flow_bal <= 0: job_has_timeout, flow_bal = _top_flow_has_timeout(flow_buf), 0
                elif cur_job is not None and job_indent is not None and ind > job_indent:
                    if job_prop_indent is None: job_prop_indent = ind
                    if ind == job_prop_indent and re.match(r"""^\s+['"]?timeout-minutes['"]?\s*:\s*[1-9]\d*\s*$""", line): job_has_timeout = True
        if cur_job is not None and not job_has_timeout: errors.append(f"{rel_wf}: job `{cur_job}` must set explicit `timeout-minutes`")

def check_yaml_syntax(repo_files: list[str], warnings: list[str], errors: list[str]) -> None:
    targets = [r for r in repo_files if r.endswith((".yml", ".yaml", ".md"))]
    if ruby := shutil.which("ruby"):
        script = (
            'require "yaml"; require "date"; require "json"; root = ARGV.shift; ARGV.each do |rel| p = File.join(root, rel); next unless File.file?(p); '
            't = File.read(p).gsub("\\r\\n", "\\n"); '
            'if rel.end_with?(".yml", ".yaml"); begin d = YAML.safe_load(t, permitted_classes: [Date, Time], aliases: true); '
            'puts "WFJSON\\t#{rel}\\t#{JSON.generate(d)}" if rel.start_with?(".github/workflows/"); rescue => e; puts "#{rel}: #{e.message}"; end; '
            'elsif t.start_with?("---\\n"); ps = t.split(/^---\\s*$/, 3); next if ps.length < 3; '
            'begin d = YAML.safe_load(ps[1], permitted_classes: [Date, Time]); '
            'd.each { |k, v| v.each_with_index { |x, i| puts "#{rel}: frontmatter #{k}[#{i}] parsed as #{x.class} instead of String" unless x.is_a?(String) } if v.is_a?(Array) } if d.is_a?(Hash); '
            'rescue => e; puts "#{rel}: #{e.message}"; end; end; end'
        )
        res = subprocess.run([ruby, "-e", script, str(ROOT), *targets], capture_output=True, text=True, check=False)
        if res.returncode != 0: errors.append(f"YAML check failed (exit {res.returncode}): {res.stderr.strip()}")
        for l in res.stdout.splitlines():
            if l.startswith("WFJSON\t"): _audit_workflow_ast((p := l.split("\t", 2))[1], json.loads(p[2]), errors)
            elif l.strip(): errors.append(f"YAML syntax error: {l.strip()}")
        return
    try: import yaml  # type: ignore[import-not-found]
    except ImportError: warnings.append("neither `ruby` nor Python `PyYAML` available; skipped external YAML syntax pass"); return
    for rel in targets:
        t = (ROOT / rel).read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
        try:
            if rel.endswith((".yml", ".yaml")):
                doc = yaml.safe_load(t)
                if rel.startswith(".github/workflows/"): _audit_workflow_ast(rel, doc, errors)
            elif t.startswith("---\n") and len(ps := re.split(r"(?m)^---\s*$", t, maxsplit=2)) >= 3: yaml.safe_load(ps[1])
        except Exception as exc: errors.append(f"YAML syntax error: {rel}: {exc}")  # noqa: BLE001

def main() -> int:
    errors, warnings = [], []
    repo_files = list_repo_files(errors)
    check_vendor_agnostic(repo_files, errors)
    resolved_links = check_markdown_links(repo_files, errors)
    check_agents_docs(repo_files, resolved_links, errors)
    skill_count = check_roles_skills_and_ownership(repo_files, resolved_links, errors)
    check_stale_claims(repo_files, errors)
    check_line_limits_and_hygiene(repo_files, warnings, errors)
    check_readme_parity(resolved_links, errors)
    check_ci_and_sync(errors)
    check_yaml_syntax(repo_files, warnings, errors)
    for w in warnings: print(f"[check-harness] warn: {w}")
    if errors:
        for e in errors: print(f"[check-harness] error: {e}", file=sys.stderr)
        return 1
    print(f"[check-harness] ok (agent-agnostic, AGENTS.md caps, {len(EXPECTED_ROLES)} roles, {skill_count} skills, 0 stale claims, links/CI/15-README parity)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
