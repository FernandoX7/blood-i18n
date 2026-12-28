"""Pure-Python YAML subset parser for GitHub Actions workflows (block, flow, anchors, aliases, merges)."""

from __future__ import annotations

import re

from yaml_frontmatter import YAML_BLOCK_RE, strip_yaml_comment_line, unquote_yaml

ANCHOR_RE = re.compile(r"^&([^\s,\[\]{}]+)(?:\s+(.*))?$")
TAG_RE = re.compile(r"^!![^\s,\[\]{}]+(?:\s+(.*))?$")
ALIAS_RE = re.compile(r"^\*([^\s,\[\]{}]+)$")
INT_RE = re.compile(r"^[+-]?\d+$")


def _convert_scalar(raw: str) -> object:
    s = raw.strip()
    if not s:
        return None
    if len(s) >= 2 and s[0] in ("'", '"') and s[-1] == s[0]:
        return unquote_yaml(s)
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low in ("null", "~"):
        return None
    return int(s) if INT_RE.match(s) else s


def _strip_anchor_and_tag(text: str) -> tuple[str | None, str]:
    anchor, s = None, text.strip()
    while s:
        if s.startswith("&") and (m := ANCHOR_RE.match(s)):
            anchor, s = m.group(1), (m.group(2) or "").strip()
        elif s.startswith("!!") and (m := TAG_RE.match(s)):
            s = (m.group(1) or "").strip()
        else:
            break
    return anchor, s


def _advance_quoted(text: str, start: int) -> int:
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


def _flow_bracket_delta(line: str) -> int:
    delta, i, n = 0, 0, len(line)
    while i < n:
        ch = line[i]
        if ch in ("'", '"'):
            i = _advance_quoted(line, i)
            continue
        if ch in "{[":
            delta += 1
        elif ch in "}]":
            delta -= 1
        i += 1
    return delta


def _merge_dicts(base: dict[object, object], merges: list[object]) -> dict[object, object]:
    merged: dict[object, object] = {}
    for item in merges:
        sources = item if isinstance(item, list) else [item]
        for sub in sources:
            if isinstance(sub, dict):
                for k, v in sub.items():
                    if k not in merged:
                        merged[k] = v
    merged.update(base)
    return merged


class _FlowParser:
    """Minimal recursive-descent parser for YAML flow mappings, sequences, anchors, and aliases."""

    def __init__(self, text: str, anchors: dict[str, object]) -> None:
        self.text, self.n, self.pos, self.anchors = text, len(text), 0, anchors

    def _skip_ws(self) -> None:
        while self.pos < self.n and self.text[self.pos].isspace():
            self.pos += 1

    def _read_token(self) -> str:
        self.pos += 1
        start = self.pos
        while self.pos < self.n and not self.text[self.pos].isspace() and self.text[self.pos] not in ",[]{}":
            self.pos += 1
        return self.text[start : self.pos]

    def _read_plain(self, stop_on_colon: bool = False) -> str:
        start = self.pos
        while self.pos < self.n:
            ch = self.text[self.pos]
            if ch in ",[]{}":
                break
            if stop_on_colon and ch == ":":
                nxt = self.text[self.pos + 1] if self.pos + 1 < self.n else ""
                if not nxt or nxt.isspace() or nxt in ",[]{}":
                    break
            self.pos += 1
        return self.text[start : self.pos].strip()

    def parse(self) -> object:
        anchor: str | None = None
        while self.pos < self.n:
            self._skip_ws()
            if self.pos < self.n and self.text[self.pos] == "&":
                anchor = self._read_token()
            elif self.text.startswith("!!", self.pos):
                self._read_token()
            else:
                break
        self._skip_ws()
        if self.pos >= self.n:
            val: object = None
        elif self.text[self.pos] == "{":
            val = self._parse_map()
        elif self.text[self.pos] == "[":
            val = self._parse_seq()
        elif self.text[self.pos] == "*":
            val = self.anchors.get(self._read_token())
        elif self.text[self.pos] in ("'", '"'):
            end = _advance_quoted(self.text, self.pos)
            val = unquote_yaml(self.text[self.pos : end])
            self.pos = end
        else:
            val = _convert_scalar(self._read_plain())
        if anchor is not None:
            self.anchors[anchor] = val
        return val

    def _parse_map(self) -> dict[object, object]:
        self.pos += 1
        raw_map: dict[object, object] = {}
        merges: list[object] = []
        while self.pos < self.n:
            self._skip_ws()
            if self.pos >= self.n or self.text[self.pos] == "}":
                self.pos += 1 if self.pos < self.n else 0
                break
            if self.text[self.pos] == ",":
                self.pos += 1
                continue
            if self.text[self.pos] in ("'", '"'):
                end = _advance_quoted(self.text, self.pos)
                key = unquote_yaml(self.text[self.pos : end])
                self.pos = end
            else:
                key = self._read_plain(stop_on_colon=True)
            self._skip_ws()
            val: object = None
            if self.pos < self.n and self.text[self.pos] == ":":
                self.pos += 1
                self._skip_ws()
                if self.pos < self.n and self.text[self.pos] not in ",}":
                    val = self.parse()
            if key == "<<":
                merges.append(val)
            else:
                raw_map[key] = val
            self._skip_ws()
            if self.pos < self.n and self.text[self.pos] == ",":
                self.pos += 1
        return _merge_dicts(raw_map, merges) if merges else raw_map

    def _parse_seq(self) -> list[object]:
        self.pos += 1
        items: list[object] = []
        while self.pos < self.n:
            self._skip_ws()
            if self.pos >= self.n or self.text[self.pos] == "]":
                self.pos += 1 if self.pos < self.n else 0
                break
            if self.text[self.pos] == ",":
                self.pos += 1
                continue
            items.append(self.parse())
            self._skip_ws()
            if self.pos < self.n and self.text[self.pos] == ",":
                self.pos += 1
        return items


def _split_block_kv(content: str) -> tuple[str, str] | None:
    if not content or content[0] in "{[":
        return None
    if content[0] in ("'", '"'):
        end = _advance_quoted(content, 0)
        rest = content[end:].lstrip()
        if rest.startswith(":") and (len(rest) == 1 or rest[1].isspace()):
            return unquote_yaml(content[:end]), rest[1:].strip()
        return None
    for i, ch in enumerate(content):
        if ch == ":" and (i + 1 == len(content) or content[i + 1].isspace()):
            return content[:i].strip(), content[i + 1 :].strip()
    return None


def _is_seq_line(stripped: str) -> bool:
    return stripped == "-" or stripped.startswith("- ")


def _collect_flow_text(lines: list[str], idx: int, first_fragment: str) -> tuple[str, int]:
    parts, bal, idx = [first_fragment], _flow_bracket_delta(first_fragment), idx + 1
    while bal > 0 and idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx]).strip()
        if clean:
            parts.append(clean)
            bal += _flow_bracket_delta(clean)
        idx += 1
    return " ".join(parts), idx


def _parse_block_scalar(lines: list[str], idx: int, parent_ind: int) -> tuple[str, int]:
    out: list[str] = []
    while idx < len(lines):
        raw = lines[idx]
        if not raw.strip():
            out.append("")
            idx += 1
            continue
        if len(raw) - len(raw.lstrip(" ")) <= parent_ind:
            break
        out.append(raw)
        idx += 1
    return "\n".join(out), idx


def _parse_block_node(
    lines: list[str], idx: int, min_ind: int, anchors: dict[str, object]
) -> tuple[object, int]:
    while idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx])
        if clean.strip() and clean.strip() != "---":
            break
        idx += 1
    if idx >= len(lines):
        return None, idx
    clean = strip_yaml_comment_line(lines[idx])
    ind = len(clean) - len(clean.lstrip(" "))
    if ind < min_ind or clean.strip() == "...":
        return None, idx
    stripped = clean[ind:]
    if _is_seq_line(stripped):
        return _parse_block_seq(lines, idx, ind, anchors)
    anchor, rest = _strip_anchor_and_tag(stripped)
    if rest.startswith(("{", "[")):
        flow_text, next_idx = _collect_flow_text(lines, idx, rest)
        val = _FlowParser(flow_text, anchors).parse()
        if anchor is not None:
            anchors[anchor] = val
        return val, next_idx
    if anchor is None and _split_block_kv(stripped) is not None:
        return _parse_block_map(lines, idx, ind, anchors)
    if m_al := ALIAS_RE.match(rest):
        val, next_idx = anchors.get(m_al.group(1)), idx + 1
    else:
        val, next_idx = _convert_scalar(rest), idx + 1
    if anchor is not None:
        anchors[anchor] = val
    return val, next_idx


def _parse_block_map(
    lines: list[str], idx: int, base_ind: int, anchors: dict[str, object]
) -> tuple[dict[object, object], int]:
    raw_map: dict[object, object] = {}
    merges: list[object] = []
    while idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx])
        if not clean.strip():
            idx += 1
            continue
        ind = len(clean) - len(clean.lstrip(" "))
        if ind < base_ind or clean.strip() == "...":
            break
        if ind > base_ind:
            idx += 1
            continue
        kv = _split_block_kv(clean[ind:])
        if kv is None:
            break
        key, raw_rest = kv
        anchor, rest = _strip_anchor_and_tag(raw_rest)
        if YAML_BLOCK_RE.match(rest):
            val, idx = _parse_block_scalar(lines, idx + 1, base_ind)
        elif rest.startswith(("{", "[")):
            flow_text, idx = _collect_flow_text(lines, idx, rest)
            val = _FlowParser(flow_text, anchors).parse()
        elif m_al := ALIAS_RE.match(rest):
            val, idx = anchors.get(m_al.group(1)), idx + 1
        elif not rest:
            idx += 1
            peek = idx
            while peek < len(lines) and not strip_yaml_comment_line(lines[peek]).strip():
                peek += 1
            val = None
            if peek < len(lines):
                p_clean = strip_yaml_comment_line(lines[peek])
                p_ind = len(p_clean) - len(p_clean.lstrip(" "))
                if p_ind > base_ind:
                    val, idx = _parse_block_node(lines, peek, base_ind + 1, anchors)
                elif p_ind == base_ind and _is_seq_line(p_clean[p_ind:]):
                    val, idx = _parse_block_seq(lines, peek, p_ind, anchors)
        else:
            val, idx = _convert_scalar(rest), idx + 1

        if anchor is not None:
            anchors[anchor] = val
        if key == "<<":
            merges.append(val)
        else:
            raw_map[key] = val
    return (_merge_dicts(raw_map, merges) if merges else raw_map), idx


def _parse_block_seq(
    lines: list[str], idx: int, base_ind: int, anchors: dict[str, object]
) -> tuple[list[object], int]:
    items: list[object] = []
    while idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx])
        if not clean.strip():
            idx += 1
            continue
        ind = len(clean) - len(clean.lstrip(" "))
        if ind != base_ind or not _is_seq_line(clean[ind:]):
            break
        after = clean[ind + 1 :]
        anchor, rest = _strip_anchor_and_tag(after)
        if not rest:
            val, idx = _parse_block_node(lines, idx + 1, base_ind + 1, anchors)
        elif rest.startswith(("{", "[")):
            flow_text, idx = _collect_flow_text(lines, idx, rest)
            val = _FlowParser(flow_text, anchors).parse()
        elif _split_block_kv(after.lstrip()) is not None:
            item_lines = [(" " * (ind + 1)) + after]
            idx += 1
            while idx < len(lines):
                nxt_raw = lines[idx]
                nxt_clean = strip_yaml_comment_line(nxt_raw)
                if nxt_clean.strip() and len(nxt_clean) - len(nxt_clean.lstrip(" ")) <= base_ind:
                    break
                item_lines.append(nxt_raw)
                idx += 1
            val, _ = _parse_block_node(item_lines, 0, base_ind + 1, anchors)
        elif m_al := ALIAS_RE.match(rest):
            val, idx = anchors.get(m_al.group(1)), idx + 1
        else:
            val, idx = _convert_scalar(rest), idx + 1
        if anchor is not None:
            anchors[anchor] = val
        items.append(val)
    return items, idx


def parse_yaml_workflow_fallback(text: str) -> object:
    """Pure-Python YAML subset parser for GitHub Actions workflows (block + flow + anchors)."""
    anchors: dict[str, object] = {}
    doc, _ = _parse_block_node(text.replace("\r\n", "\n").splitlines(), 0, 0, anchors)
    return doc
