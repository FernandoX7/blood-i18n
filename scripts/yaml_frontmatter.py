"""Pure-Python YAML 1.2 frontmatter parser shared by harness sensors and tests."""

from __future__ import annotations

from pathlib import Path
import re

YAML_BLOCK_RE = re.compile(r"^([>|])(?:([+-])([1-9])?|([1-9])([+-])?)?(?:\s+#.*)?$")
_YAML_DQ_ESC_RE = re.compile(r'\\(["\\/nrt0]|x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8})')
_YAML_SIMPLE_ESC = {'"': '"', "\\": "\\", "/": "/", "n": "\n", "r": "\r", "t": "\t", "0": "\0"}


def advance_quoted_yaml(text: str, start: int) -> int:
    """Returns index after a single- or double-quoted YAML scalar starting at `start`."""
    quote, i, n = text[start], start + 1, len(text)
    while i < n:
        if quote == '"' and text[i] == "\\" and i + 1 < n:
            i += 2
        elif quote == "'" and text[i] == "'" and i + 1 < n and text[i + 1] == "'":
            i += 2
        elif text[i] == quote:
            return i + 1
        else:
            i += 1
    return i


def split_yaml_kv(content: str) -> tuple[str, str] | None:
    """Splits a block mapping `key: value` line while respecting quoted keys with colons."""
    if not content or content[0] in "{[":
        return None
    i, n = 0, len(content)
    while i < n:
        ch = content[i]
        if ch in ("'", '"'):
            i = advance_quoted_yaml(content, i)
            continue
        if ch == ":" and (i + 1 == n or content[i + 1].isspace()):
            key = content[:i].strip()
            if len(key) >= 2 and key[0] in ("'", '"') and key[-1] == key[0]:
                key = unquote_yaml(key)
            return key, content[i + 1 :].strip()
        i += 1
    return None


def strip_yaml_comment_line(line: str) -> str:
    """Strips an unquoted `# ...` YAML comment from a single line."""
    quote = ""
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                if quote == "'":
                    quote = ""
                else:
                    bs = 0
                    k = i - 1
                    while k >= 0 and line[k] == "\\":
                        bs += 1
                        k -= 1
                    if bs % 2 == 0:
                        quote = ""
        elif ch in ("'", '"'):
            quote = ch
        elif ch == "#" and (i == 0 or line[i - 1].isspace()):
            return line[:i].rstrip()
    return line


def _decode_dq_escape(match: re.Match[str]) -> str:
    tok = match.group(1)
    if tok in _YAML_SIMPLE_ESC:
        return _YAML_SIMPLE_ESC[tok]
    return chr(int(tok[1:], 16))


def unquote_yaml(val: str) -> str:
    """Unquotes a single- or double-quoted YAML scalar string."""
    s = val.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return _YAML_DQ_ESC_RE.sub(_decode_dq_escape, s[1:-1])
    if len(s) >= 2 and s[0] == "'" and s[-1] == "'":
        return s[1:-1].replace("''", "'")
    return s


def finish_yaml_block(
    style: str,
    chomp: str,
    raw_lines: list[str],
    exp_ind: int | None,
    parent_ind: int,
    rel: Path,
) -> tuple[str | None, str | None]:
    if exp_ind is not None:
        exp_ind += parent_ind
    else:
        first_idx = next((idx for idx, line in enumerate(raw_lines) if line.strip(" \t")), None)
        if first_idx is None:
            if any("\t" in line for line in raw_lines):
                return None, f"{rel}: invalid tab in YAML block scalar indentation"
            return ("\n" * len(raw_lines) if chomp == "+" else ""), None
        exp_ind = len(raw_lines[first_idx]) - len(raw_lines[first_idx].lstrip(" "))
        if any("\t" in line or len(line) > exp_ind for line in raw_lines[:first_idx]):
            return None, f"{rel}: invalid YAML block scalar leading indentation"

    if exp_ind <= parent_ind or any(
        line.strip(" ") and (len(line) - len(line.lstrip(" "))) < exp_ind for line in raw_lines
    ):
        return None, f"{rel}: invalid YAML block scalar indentation"

    def is_empty(line: str) -> bool:
        return not line.strip(" ") and len(line) <= exp_ind

    end = len(raw_lines)
    while end > 0 and is_empty(raw_lines[end - 1]):
        end -= 1
    body = raw_lines[:end]
    trail = len(raw_lines) - end
    if not body:
        return ("\n" * trail if chomp == "+" else ""), None

    stripped = ["" if is_empty(line) else line[exp_ind:] for line in body]
    if style == "|":
        val = "\n".join(stripped)
    else:
        out: list[str] = []
        i = 0
        n = len(stripped)
        while i < n:
            if stripped[i] == "":
                blanks = 0
                while i < n and stripped[i] == "":
                    blanks += 1
                    i += 1
                if not out:
                    out.append("\n" * blanks)
                elif i < n:
                    more_indented = out[-1].startswith((" ", "\t")) or stripped[i].startswith((" ", "\t"))
                    out.append("\n" * (blanks + (1 if more_indented else 0)))
            else:
                if out and not out[-1].endswith("\n"):
                    more_indented = out[-1].startswith((" ", "\t")) or stripped[i].startswith((" ", "\t"))
                    out.append("\n" if more_indented else " ")
                out.append(stripped[i])
                i += 1
        val = "".join(out)

    if chomp == "-":
        return val, None
    return val + "\n" + ("\n" * trail if chomp == "+" else ""), None


def parse_block_header(match: re.Match[str]) -> tuple[str, str, int | None]:
    style = match.group(1)
    chomp = match.group(2) or match.group(5) or ""
    ind_str = match.group(3) or match.group(4)
    exp_ind = int(ind_str) if ind_str else None
    return style, chomp, exp_ind


def parse_yaml_frontmatter(
    path: Path, root: Path | None = None
) -> tuple[dict[str, object] | None, str | None]:
    """Parses YAML frontmatter from a Markdown file into a dict of strings, lists, and flat dicts."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    rel = path.relative_to(root) if root is not None and path.is_relative_to(root) else Path(path.name)
    m_start = re.match(r"^---[ \t]*\n", text)
    if not m_start:
        return None, f"{rel}: missing YAML frontmatter"
    body_start = m_start.end()
    m_end = re.search(r"\n---[ \t]*(?:\n|$)", text[body_start:])
    if not m_end:
        return None, f"{rel}: unterminated YAML frontmatter"

    data: dict[str, object] = {}
    cur: str | None = None
    blk: tuple[dict[str, object], str, str, str, list[str], int | None, int] | None = None

    for raw in text[body_start : body_start + m_end.start()].split("\n"):
        if blk is not None:
            if not raw.strip(" ") or (len(raw) - len(raw.lstrip(" "))) > blk[6]:
                blk[4].append(raw)
                continue
            val, err = finish_yaml_block(blk[2], blk[3], blk[4], blk[5], blk[6], rel)
            if err is not None:
                return None, err
            blk[0][blk[1]] = val
            blk = None

        line = strip_yaml_comment_line(raw).rstrip()
        if not line:
            continue

        lm = re.match(r"^(\s*)-\s+(.*)$", line)
        if lm and cur is not None:
            if data[cur] is None:
                data[cur] = []
            if not isinstance(data[cur], list):
                return None, f"{rel}: unexpected list item: {line}"
            data[cur].append(unquote_yaml(lm.group(2)))  # type: ignore[union-attr]
            continue

        if line.startswith(" ") and cur is not None and (sub_kv := split_yaml_kv(line.strip())) is not None:
            if data[cur] is None:
                data[cur] = {}
            if not isinstance(data[cur], dict):
                return None, f"{rel}: unexpected mapping entry: {line}"
            m_ind = len(line) - len(line.lstrip(" "))
            k_sub, vs_sub = sub_kv
            bm = YAML_BLOCK_RE.match(vs_sub)
            if bm:
                style, chomp, exp_ind = parse_block_header(bm)
                blk = (data[cur], k_sub, style, chomp, [], exp_ind, m_ind)  # type: ignore[arg-type]
            else:
                data[cur][k_sub] = unquote_yaml(vs_sub)  # type: ignore[index]
            continue

        if not line.startswith((" ", "\t")) and (top_kv := split_yaml_kv(line)) is not None:
            k, vs = top_kv
            if not vs:
                data[k] = None
                cur = k
            elif bm := YAML_BLOCK_RE.match(vs):
                style, chomp, exp_ind = parse_block_header(bm)
                blk = (data, k, style, chomp, [], exp_ind, 0)
                cur = None
            else:
                data[k] = unquote_yaml(vs)
                cur = None
            continue

        return None, f"{rel}: unsupported frontmatter line: {line}"

    if blk is not None:
        val, err = finish_yaml_block(blk[2], blk[3], blk[4], blk[5], blk[6], rel)
        if err is not None:
            return None, err
        blk[0][blk[1]] = val

    return data, None
