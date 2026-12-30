"""Markdown relative-link, `#anchor`, nested badge, root-escape, and 15-README parity checks."""

from __future__ import annotations

from pathlib import Path, PurePosixPath
import re
import unicodedata
import urllib.parse

from blood_lexer import strip_blood_comments_only

README_LANGS = ("es", "zh-hans", "hi", "fr", "de", "ja", "pt-br", "nl", "ko", "pl", "it", "ru", "tr", "id")

MD_LINK_RE = re.compile(r"!?\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)]+)\)")
MD_INNER_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_REF_RE = re.compile(r"""<(?:a|img)\b[^>]*?\b(?:href|src)=["']([^"']+)["']""", re.IGNORECASE)
ANCHOR_TAG_RE = re.compile(r"""<a\b[^>]*?\b(?:id|name)=["']([^"']+)["']""", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


def strip_fenced_and_inline_code(text: str) -> tuple[str, str]:
    """Removes fenced code blocks and inline code spans from Markdown text."""
    kept: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        s = line.lstrip()
        if not in_fence:
            if m := re.match(r"^(`{3,}|~{3,})", s):
                in_fence, fence_char, fence_len = True, m.group(1)[0], len(m.group(1))
                continue
            kept.append(line)
        elif re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", s):
            in_fence = False
    no_fenced = "\n".join(kept)
    return no_fenced, re.sub(r"(`+)[^\n]*?\1", "", no_fenced)


def github_slug(heading_text: str) -> str:
    """Computes GitHub-flavored Markdown heading slug."""
    txt = re.sub(r"<[^>]+>", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text))
    for ch in ("`", "*", "_", "~"):
        txt = txt.replace(ch, "")
    return "".join(
        "-" if ch == " " else ch
        for ch in txt.strip().lower()
        if ch in (" ", "-", "_") or unicodedata.category(ch)[:1] in ("L", "N", "M")
    )


def collect_anchors(md_path: Path, cache: dict[Path, set[str]]) -> set[str]:
    """Collects explicit HTML and heading `#anchors` for a Markdown file."""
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
            if hm and (base := github_slug(hm.group(2))):
                cnt = counts.get(base, 0)
                counts[base] = cnt + 1
                anchors.add(base if cnt == 0 else f"{base}-{cnt}")
    cache[resolved] = anchors
    return anchors


def _clean_md_target(raw: str) -> str:
    r = raw.strip()
    return r[1 : r.index(">")].strip() if r.startswith("<") and ">" in r else r.split(" ", 1)[0].strip()


def check_markdown_links(
    repo_files: list[str], errors: list[str], root: Path
) -> dict[Path, set[Path]]:
    """Checks relative Markdown/HTML links, nested badge links, root escapes, and `#anchors`."""
    anchor_cache: dict[Path, set[str]] = {}
    resolved_links: dict[Path, set[Path]] = {}
    root_res = root.resolve()

    for md in sorted({root / rel for rel in repo_files if rel.endswith(".md")}):
        rel = md.relative_to(root)
        _, no_inline = strip_fenced_and_inline_code(md.read_text(encoding="utf-8", errors="ignore"))
        targets = [m.group(1).strip() for m in HTML_REF_RE.finditer(no_inline)]
        for m in MD_LINK_RE.finditer(no_inline):
            targets.append(_clean_md_target(m.group(2)))
            targets.extend(_clean_md_target(im.group(1)) for im in MD_INNER_LINK_RE.finditer(m.group(1)))
        links_set: set[Path] = set()
        for raw in targets:
            if not raw or raw.startswith(("http://", "https://", "mailto:", "data:", "$")):
                continue
            path_part, _, frag = raw.partition("#")
            path_part = path_part.split("?", 1)[0]
            if path_part.startswith("/"):
                errors.append(f"{rel}: absolute filesystem link `{raw}` is forbidden (use repo-relative paths)")
                continue
            target = md.resolve() if not path_part else (md.parent / urllib.parse.unquote(path_part)).resolve()
            if not target.is_relative_to(root_res):
                errors.append(f"{rel}: relative link `{raw}` escapes repository root")
                continue
            if path_part:
                if not target.exists():
                    errors.append(f"{rel}: broken relative link `{raw}`")
                    continue
                links_set.add(target)
            if frag and target.is_file() and target.suffix == ".md":
                if urllib.parse.unquote(frag) not in collect_anchors(target, anchor_cache):
                    errors.append(f"{rel}: broken markdown anchor `#{frag}` in `{target.relative_to(root_res)}`")
        resolved_links[md.resolve()] = links_set
    return resolved_links


REQUIRED_DOC_PATHS = (
    "docs/GUIDE.md",
    "docs/ARCHITECTURE.md",
    "docs/CONFORMANCE.md",
    "docs/ROADMAP.md",
)
P_BLOCK_RE = re.compile(r"<p\b[^>]*>(.*?)</p>", re.IGNORECASE | re.DOTALL)
URL_TOKEN_RE = re.compile(r"""https?://[^\s<>"')]+""", re.IGNORECASE)
IMG_SRC_RE = re.compile(r"""<img\b[^<>]*?\ssrc=["']([^"']+)["']""", re.IGNORECASE)
A_HREF_RE = re.compile(r"""<a\b[^<>]*?\shref=["']([^"']+)["']""", re.IGNORECASE)
BENCH_ROW_RE = re.compile(
    r"^\|\s*`(i18n\.bench_[A-Za-z0-9_]+)`\s*\|[^|]+\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|$"
)


def _parsed_http_url(raw_url: str) -> urllib.parse.ParseResult | None:
    """Parses an HTTP(S) URL, returning `None` on malformed URLs or non-HTTP(S) schemes."""
    try:
        parsed = urllib.parse.urlparse(raw_url.strip())
        host = parsed.hostname
    except ValueError:
        return None
    if parsed.scheme.lower() not in ("http", "https") or not host:
        return None
    return parsed


def _has_tinyblood_link(text: str) -> bool:
    """Returns True if `text` contains a valid `https://tinyblood.com/` URL."""
    for m in URL_TOKEN_RE.finditer(text):
        parsed = _parsed_http_url(m.group(0))
        if (
            parsed is not None
            and parsed.scheme.lower() == "https"
            and parsed.hostname == "tinyblood.com"
            and parsed.netloc.lower() == "tinyblood.com"
            and parsed.path == "/"
            and not parsed.query
            and not parsed.fragment
        ):
            return True
    return False


def _has_shields_badge(block: str) -> bool:
    """Returns True if `block` contains an `<img>` whose parsed URL host is `img.shields.io`."""
    for m in IMG_SRC_RE.finditer(block):
        parsed = _parsed_http_url(m.group(1))
        if parsed is not None and parsed.hostname == "img.shields.io":
            return True
    return False


def _has_doc_guide_href(block: str) -> bool:
    """Returns True if `block` contains an `<a href>` targeting `GUIDE.md` or `ARCHITECTURE.md`."""
    for m in A_HREF_RE.finditer(block):
        try:
            path = urllib.parse.urlparse(m.group(1).strip()).path
        except ValueError:
            continue
        if PurePosixPath(path).name in ("GUIDE.md", "ARCHITECTURE.md"):
            return True
    return False


def _extract_readme_anchors(text: str) -> list[str]:
    return [m.group(1).strip() for m in ANCHOR_TAG_RE.finditer(text)]


def _extract_readme_benchmarks(text: str) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for line in text.splitlines():
        if m := BENCH_ROW_RE.match(line.strip()):
            rows.append((m.group(1), m.group(2), m.group(3)))
    return rows


def check_readme_parity(
    resolved_links: dict[Path, set[Path]], errors: list[str], root: Path
) -> None:
    """Enforces 15-language README cross-links, emblem, doc links, nav placement, anchors, benchmarks, and manifest pins."""
    readmes = [root / "README.md"] + [root / "docs" / "i18n" / f"README.{lang}.md" for lang in README_LANGS]
    missing = [p for p in readmes if not p.is_file()]
    if missing:
        errors.extend(f"missing localized README: {p.relative_to(root)}" for p in missing)
        return
    all_resolved = {p.resolve() for p in readmes}
    mark_path = (root / "assets" / "blood-i18n-mark.svg").resolve()
    required_docs = [(rel_d, (root / rel_d).resolve()) for rel_d in REQUIRED_DOC_PATHS if (root / rel_d).is_file()]
    ws_path = root / "workspace.blood"
    core_pkg = root / "pkg" / "i18n" / "package.blood"
    legacy_pkg = root / "package.blood"
    tc_text = strip_blood_comments_only((ws_path if ws_path.is_file() else legacy_pkg).read_text(encoding="utf-8"))
    ver_text = strip_blood_comments_only((core_pkg if core_pkg.is_file() else legacy_pkg).read_text(encoding="utf-8"))
    m_tc = re.search(r'toolchain\s*:\s*"([^"]+)"', tc_text)
    m_ver = re.search(r'version\s*:\s*"([^"]+)"', ver_text)
    expected_tc = f'toolchain: "{m_tc.group(1)}"' if m_tc else None
    expected_tag = f'tag: "v{m_ver.group(1)}"' if m_ver else None
    expected_path = 'path: "pkg/i18n"' if core_pkg.is_file() else None
    root_readme_text = (root / "README.md").read_text(encoding="utf-8", errors="ignore")
    require_ubsan = "--ubsan" in root_readme_text
    root_anchors = _extract_readme_anchors(root_readme_text)
    root_benches = _extract_readme_benchmarks(root_readme_text)

    for p in readmes:
        rel = p.relative_to(root)
        text = p.read_text(encoding="utf-8", errors="ignore")
        links = resolved_links.get(p.resolve(), set())
        missing_others = sorted(o.relative_to(root).as_posix() for o in (all_resolved - {p.resolve()} - links))
        if missing_others:
            errors.append(f"{rel}: missing cross-links to other READMEs: {', '.join(missing_others[:5])}")
        if not _has_tinyblood_link(text):
            errors.append(f"{rel}: must link to https://tinyblood.com/ in Used in Production")
        if mark_path not in links and "assets/blood-i18n-mark.svg" not in text:
            errors.append(f"{rel}: must include assets/blood-i18n-mark.svg")
        for doc_rel, doc_res in required_docs:
            if doc_res not in links:
                errors.append(f"{rel}: missing required link to `{doc_rel}`")
        for pm in P_BLOCK_RE.finditer(text):
            block = pm.group(1)
            if _has_shields_badge(block) and _has_doc_guide_href(block):
                errors.append(f"{rel}: GUIDE.md/ARCHITECTURE.md links must live in the nav bar, not the badge row")
                break
        if expected_tc and expected_tc not in text:
            errors.append(f"{rel}: must pin `{expected_tc}` in quick start manifest snippet")
        if expected_tag and expected_tag not in text:
            errors.append(f"{rel}: must cite `{expected_tag}` in quick start dependency snippet")
        if expected_path and expected_path not in text:
            errors.append(f"{rel}: must cite `{expected_path}` in quick start dependency snippet")
        if require_ubsan and "--ubsan" not in text:
            errors.append(f"{rel}: must include `--ubsan` verification command matching README.md")
        if p != root / "README.md":
            if root_anchors and _extract_readme_anchors(text) != root_anchors:
                errors.append(f"{rel}: section `<a id=...>` anchors drift from README.md")
            if root_benches and _extract_readme_benchmarks(text) != root_benches:
                errors.append(f"{rel}: benchmark table rows/numbers drift from README.md")
