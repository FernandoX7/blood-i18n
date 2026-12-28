"""Pure-Python YAML subset parser for GitHub Actions workflows (block, flow, anchors, aliases, merges)."""

from __future__ import annotations

from pathlib import Path
import re

from yaml_flow import (
    ALIAS_RE,
    DOC_END_MARKERS,
    FlowParser,
    collect_scalar,
    flow_bracket_delta,
    is_doc_marker,
    merge_dicts,
    resolve_key,
    strip_anchor_and_tag,
)
from yaml_frontmatter import (
    YAML_BLOCK_RE,
    finish_yaml_block,
    parse_block_header,
    split_yaml_kv,
    strip_yaml_comment_line,
)


def _is_seq_line(stripped: str) -> bool:
    return stripped == "-" or stripped.startswith("- ")


def _collect_flow_text(lines: list[str], idx: int, first_fragment: str) -> tuple[str, int]:
    parts, bal, idx = [first_fragment], flow_bracket_delta(first_fragment), idx + 1
    while bal > 0 and idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx]).strip()
        if clean:
            parts.append(clean)
            bal += flow_bracket_delta(clean)
        idx += 1
    return " ".join(parts), idx


def _parse_block_scalar(
    lines: list[str], idx: int, parent_ind: int, header: re.Match[str]
) -> tuple[str, int]:
    raw_lines: list[str] = []
    while idx < len(lines):
        raw = lines[idx]
        if not raw.strip(" "):
            raw_lines.append(raw)
            idx += 1
            continue
        if len(raw) - len(raw.lstrip(" ")) <= parent_ind:
            break
        raw_lines.append(raw)
        idx += 1
    style, chomp, exp_ind = parse_block_header(header)
    val, err = finish_yaml_block(style, chomp, raw_lines, exp_ind, parent_ind, Path("workflow.yml"))
    if err is None and val is not None:
        return val, idx
    return "\n".join(line.strip() for line in raw_lines), idx


def _parse_map_value(
    lines: list[str], idx: int, base_ind: int, raw_rest: str, anchors: dict[str, object]
) -> tuple[object, int]:
    anchor, rest = strip_anchor_and_tag(raw_rest)
    if bm := YAML_BLOCK_RE.match(rest):
        val: object
        val, idx = _parse_block_scalar(lines, idx + 1, base_ind, bm)
    elif rest.startswith(("{", "[")):
        flow_text, idx = _collect_flow_text(lines, idx, rest)
        val = FlowParser(flow_text, anchors).parse()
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
            if not is_doc_marker(p_clean, p_ind):
                if p_ind > base_ind:
                    val, idx = _parse_block_node(lines, peek, base_ind + 1, anchors)
                elif p_ind == base_ind and _is_seq_line(p_clean[p_ind:]):
                    val, idx = _parse_block_seq(lines, peek, p_ind, anchors)
    else:
        val, idx = collect_scalar(lines, idx, rest, base_ind)
    if anchor is not None:
        anchors[anchor] = val
    return val, idx


def _parse_block_node(
    lines: list[str], idx: int, min_ind: int, anchors: dict[str, object]
) -> tuple[object, int]:
    while idx < len(lines):
        clean = strip_yaml_comment_line(lines[idx])
        s = clean.strip()
        if s and not (clean.startswith("---") and s == "---"):
            break
        idx += 1
    if idx >= len(lines):
        return None, idx
    clean = strip_yaml_comment_line(lines[idx])
    ind = len(clean) - len(clean.lstrip(" "))
    stripped = clean[ind:]
    if ind < min_ind or (ind == 0 and stripped == "..."):
        return None, idx
    if ind == 0 and stripped.startswith("--- "):
        stripped = stripped[3:].lstrip()
    if _is_seq_line(stripped):
        return _parse_block_seq(lines, idx, ind, anchors)
    if stripped == "?" or stripped.startswith("? "):
        return _parse_block_map(lines, idx, ind, anchors)
    anchor, rest = strip_anchor_and_tag(stripped)
    if rest.startswith(("{", "[")):
        flow_text, next_idx = _collect_flow_text(lines, idx, rest)
        val = FlowParser(flow_text, anchors).parse()
        if anchor is not None:
            anchors[anchor] = val
        return val, next_idx
    if split_yaml_kv(stripped) is not None and (anchor is None or ":" in rest):
        return _parse_block_map(lines, idx, ind, anchors)
    if m_al := ALIAS_RE.match(rest):
        val, next_idx = anchors.get(m_al.group(1)), idx + 1
    else:
        val, next_idx = collect_scalar(lines, idx, rest, max(ind - 1, -1))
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
        if ind < base_ind or is_doc_marker(clean, ind):
            break
        if ind > base_ind:
            idx += 1
            continue
        stripped = clean[ind:]
        if stripped == "?" or stripped.startswith("? "):
            key, idx = _parse_map_value(lines, idx, base_ind, stripped[1:].strip(), anchors)
            while idx < len(lines) and not strip_yaml_comment_line(lines[idx]).strip():
                idx += 1
            val: object = None
            if idx < len(lines):
                vc = strip_yaml_comment_line(lines[idx])
                vind = len(vc) - len(vc.lstrip(" "))
                vs = vc[vind:]
                if vind == base_ind and (vs == ":" or vs.startswith(": ")):
                    val, idx = _parse_map_value(lines, idx, base_ind, vs[1:].strip(), anchors)
        else:
            kv = split_yaml_kv(stripped)
            if kv is None:
                break
            key = resolve_key(kv[0], anchors)
            val, idx = _parse_map_value(lines, idx, base_ind, kv[1], anchors)
        if key == "<<":
            merges.append(val)
        else:
            raw_map[key] = val
    return (merge_dicts(raw_map, merges) if merges else raw_map), idx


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
        anchor, rest = strip_anchor_and_tag(after)
        if not rest:
            val, idx = _parse_block_node(lines, idx + 1, base_ind + 1, anchors)
        elif rest.startswith(("{", "[")):
            flow_text, idx = _collect_flow_text(lines, idx, rest)
            val = FlowParser(flow_text, anchors).parse()
        elif split_yaml_kv(after.lstrip()) is not None:
            item_lines = [(" " * (ind + 1)) + after]
            idx += 1
            while idx < len(lines):
                nxt_raw = lines[idx]
                nxt_clean = strip_yaml_comment_line(nxt_raw)
                if nxt_clean.strip():
                    nind = len(nxt_clean) - len(nxt_clean.lstrip(" "))
                    if nind <= base_ind or is_doc_marker(nxt_clean, nind):
                        break
                item_lines.append(nxt_raw)
                idx += 1
            val, _ = _parse_block_node(item_lines, 0, base_ind + 1, anchors)
        elif m_al := ALIAS_RE.match(rest):
            val, idx = anchors.get(m_al.group(1)), idx + 1
        else:
            val, idx = collect_scalar(lines, idx, rest, base_ind)
        if anchor is not None:
            anchors[anchor] = val
        items.append(val)
    return items, idx


def parse_yaml_workflow_docs(text: str) -> list[object]:
    """Parses one or more YAML documents from a GitHub Actions workflow without third-party deps."""
    lines = text.replace("\r\n", "\n").splitlines()
    docs: list[object] = []
    idx, n = 0, len(lines)
    while idx < n:
        while idx < n:
            clean = strip_yaml_comment_line(lines[idx])
            s = clean.strip()
            if s and not (len(clean) - len(clean.lstrip(" ")) == 0 and s in DOC_END_MARKERS):
                break
            idx += 1
        if idx >= n:
            break
        anchors: dict[str, object] = {}
        start_idx = idx
        doc, idx = _parse_block_node(lines, idx, 0, anchors)
        docs.append(doc)
        if idx == start_idx:
            idx += 1
        while idx < n:
            c = strip_yaml_comment_line(lines[idx])
            if len(c) - len(c.lstrip(" ")) == 0 and c.strip() == "...":
                idx += 1
            else:
                break
    return docs


def parse_yaml_workflow_fallback(text: str) -> object:
    """Pure-Python YAML subset parser returning the first document in a workflow file."""
    docs = parse_yaml_workflow_docs(text)
    return docs[0] if docs else None
