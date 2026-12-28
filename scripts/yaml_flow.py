"""Pure-Python YAML flow collection, scalar, anchor/alias, and merge-key helpers."""

from __future__ import annotations

import re

from yaml_frontmatter import advance_quoted_yaml, strip_yaml_comment_line, unquote_yaml

ANCHOR_RE = re.compile(r"^&([^\s,\[\]{}]+)(?:\s+(.*))?$")
TAG_RE = re.compile(r"^!![^\s,\[\]{}]+(?:\s+(.*))?$")
ALIAS_RE = re.compile(r"^\*([^\s,\[\]{}]+)$")
INT_RE = re.compile(r"^[+-]?\d+$")
DOC_END_MARKERS = ("---", "...")


def is_doc_marker(clean_line: str, ind: int) -> bool:
    """Returns True if a column-0 YAML document start/end marker is present."""
    if ind != 0:
        return False
    s = clean_line.strip()
    return s in DOC_END_MARKERS or s.startswith("--- ")


def convert_scalar(raw: str) -> object:
    """Converts a single YAML scalar token to bool, None, int, or str."""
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


def strip_anchor_and_tag(text: str) -> tuple[str | None, str]:
    """Strips leading `&anchor` and `!!tag` prefixes from a YAML node fragment."""
    anchor, s = None, text.strip()
    while s:
        if s.startswith("&") and (m := ANCHOR_RE.match(s)):
            anchor, s = m.group(1), (m.group(2) or "").strip()
        elif s.startswith("!!") and (m := TAG_RE.match(s)):
            s = (m.group(1) or "").strip()
        else:
            break
    return anchor, s


def resolve_key(raw_key: str, anchors: dict[str, object]) -> object:
    """Resolves an anchored, aliased, or scalar YAML mapping key."""
    anchor, rest = strip_anchor_and_tag(raw_key)
    if m_al := ALIAS_RE.match(rest):
        val: object = anchors.get(m_al.group(1))
    else:
        val = convert_scalar(rest)
    if anchor is not None:
        anchors[anchor] = val
    return val


def _is_closed_quote(text: str) -> bool:
    if len(text) < 2 or text[0] not in ("'", '"'):
        return False
    quote, i, n = text[0], 1, len(text)
    while i < n:
        if quote == '"' and text[i] == "\\" and i + 1 < n:
            i += 2
        elif quote == "'" and text[i] == "'" and i + 1 < n and text[i + 1] == "'":
            i += 2
        elif text[i] == quote:
            return not strip_yaml_comment_line(text[i + 1 :]).strip()
        else:
            i += 1
    return False


def _ends_with_odd_backslashes(s: str) -> bool:
    bs = 0
    k = len(s) - 1
    while k >= 0 and s[k] == "\\":
        bs += 1
        k -= 1
    return bs % 2 == 1


def collect_scalar(lines: list[str], idx: int, first_rest: str, parent_ind: int) -> tuple[object, int]:
    """Collects single- or multi-line quoted/plain YAML scalars."""
    if first_rest and first_rest[0] in ("'", '"'):
        quote = first_rest[0]
        buf = first_rest
        idx += 1
        while not _is_closed_quote(buf) and idx < len(lines):
            nxt = lines[idx]
            idx += 1
            if quote == '"' and _ends_with_odd_backslashes(buf):
                buf = buf[:-1] + nxt.lstrip(" \t")
            elif not nxt.strip():
                buf += "\n"
            else:
                buf = buf.rstrip(" \t") + " " + nxt.lstrip(" \t")
        end = advance_quoted_yaml(buf, 0)
        return unquote_yaml(buf[:end]), idx

    parts = [first_rest]
    idx += 1
    while idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx])
        s = clean.strip()
        if not s:
            idx += 1
            continue
        ind = len(clean) - len(clean.lstrip(" "))
        if ind <= parent_ind or is_doc_marker(clean, ind):
            break
        parts.append(s)
        idx += 1
    return convert_scalar(" ".join(parts)), idx


def hashable_key(key: object) -> object:
    """Returns `key` if hashable for Python dict storage, else a deterministic string fallback."""
    try:
        hash(key)
        return key
    except TypeError:
        return repr(key)


def _scan_flow_chunk(chunk: str, quote: str, bal: int) -> tuple[str, str, int]:
    """Scans a flow line fragment, stripping unquoted `#` comments and tracking quote/bracket state."""
    i, n = 0, len(chunk)
    while i < n:
        ch = chunk[i]
        if quote:
            if quote == '"' and ch == "\\" and i + 1 < n:
                i += 2
                continue
            if quote == "'" and ch == "'" and i + 1 < n and chunk[i + 1] == "'":
                i += 2
                continue
            if ch == quote:
                quote = ""
            i += 1
        elif ch in ("'", '"'):
            quote = ch
            i += 1
        elif ch == "#" and (i == 0 or chunk[i - 1].isspace()):
            return chunk[:i].rstrip(), quote, bal
        else:
            if ch in "{[":
                bal += 1
            elif ch in "}]":
                bal -= 1
            i += 1
    return chunk, quote, bal


def collect_flow_text(lines: list[str], idx: int, first_fragment: str) -> tuple[str, int]:
    """Collects a single- or multi-line YAML flow collection while preserving multiline quoted scalars."""
    buf, quote, bal = _scan_flow_chunk(first_fragment, "", 0)
    idx += 1
    while (bal > 0 or quote) and idx < len(lines):
        raw = lines[idx]
        idx += 1
        if quote:
            if quote == '"' and _ends_with_odd_backslashes(buf):
                buf = buf[:-1]
                cont = raw.lstrip(" \t")
            elif not raw.strip():
                buf += "\n"
                continue
            else:
                buf = buf.rstrip(" \t") + " "
                cont = raw.lstrip(" \t")
            scanned, quote, bal = _scan_flow_chunk(cont, quote, bal)
            buf += scanned
        else:
            scanned, quote, bal = _scan_flow_chunk(raw.strip(), "", bal)
            if scanned:
                buf = f"{buf} {scanned}" if buf else scanned
    return buf, idx


def merge_dicts(base: dict[object, object], merges: list[object]) -> dict[object, object]:
    """Applies YAML `<<` merge keys with left-to-right precedence overridden by `base`."""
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


class FlowParser:
    """Recursive-descent parser for YAML flow mappings, sequences, anchors, and aliases."""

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
            end = advance_quoted_yaml(self.text, self.pos)
            val = unquote_yaml(self.text[self.pos : end])
            self.pos = end
        else:
            val = convert_scalar(self._read_plain())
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
                end = advance_quoted_yaml(self.text, self.pos)
                key: object = unquote_yaml(self.text[self.pos : end])
                self.pos = end
            else:
                key = resolve_key(self._read_plain(stop_on_colon=True), self.anchors)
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
                raw_map[hashable_key(key)] = val
            self._skip_ws()
            if self.pos < self.n and self.text[self.pos] == ",":
                self.pos += 1
        return merge_dicts(raw_map, merges) if merges else raw_map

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
