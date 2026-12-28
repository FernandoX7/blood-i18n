"""Pure-Blood 0.0.25 lexical scanner shared by architecture sensors and tests."""

from __future__ import annotations


def _is_ident_char(ch: str) -> bool:
    return ch.isalnum() or ch == "_"


def _space_preserving_newlines(chunk: str) -> str:
    return "".join("\n" if c == "\n" else " " for c in chunk)


def lex_char_literal(src: str, i: int) -> int:
    """Returns index after a Blood char literal at `i`, or -1 if not a char literal."""
    n = len(src)
    if i >= n or src[i] != "'":
        return -1
    j = i + 1
    if j >= n:
        return -1
    if src[j] == "\\" and j + 1 < n:
        esc = src[j + 1]
        j += 2
        if esc == "u" and j < n and src[j] == "{":
            j += 1
            while j < n and src[j] not in ("}", "\n"):
                j += 1
            if j < n and src[j] == "}":
                j += 1
        elif esc == "x":
            while j < n and src[j] in "0123456789abcdefABCDEF":
                j += 1
    elif src[j] not in ("'", "\n"):
        j += 1
    else:
        return -1
    if j < n and src[j] == "'":
        return j + 1
    return -1


def lex_raw_string(src: str, i: int, out: list[str] | None, str_mode: str) -> int:
    """Consumes `r"..."` or `r#"..."#` at `i`, returning new index or -1."""
    n = len(src)
    if i >= n or src[i] != "r":
        return -1
    if i > 0 and _is_ident_char(src[i - 1]):
        return -1
    j = i + 1
    hashes = 0
    while j < n and src[j] == "#":
        hashes += 1
        j += 1
    if j >= n or src[j] != '"':
        return -1
    closing = '"' + ("#" * hashes)
    end = src.find(closing, j + 1)
    stop = n if end == -1 else end + len(closing)
    if out is not None:
        chunk = src[i:stop]
        if str_mode in ("keep", "keep_offsets"):
            out.append(chunk)
        elif str_mode == "mask":
            prefix = src[i : j + 1]
            if end == -1:
                out.append(prefix + _space_preserving_newlines(src[j + 1 : stop]))
            else:
                out.append(prefix + _space_preserving_newlines(src[j + 1 : end]) + closing)
        elif str_mode == "single":
            nl = chunk.count("\n")
            out.append(chunk if nl == 0 else '""' + ("\n" * nl) + '""')
        else:
            out.append(" " + ("\n" * chunk.count("\n")))
    return stop


def _lex_prefixed_string(src: str, i: int, out: list[str], str_mode: str) -> int:
    """Consumes `b"..."` or `c"..."` at `i`, returning new index or -1."""
    n = len(src)
    ch = src[i]
    if ch not in ("b", "c") or i + 1 >= n or src[i + 1] != '"':
        return -1
    if i > 0 and _is_ident_char(src[i - 1]):
        return -1
    s_start = i
    i += 2
    while i < n:
        if src[i] == "\\" and i + 1 < n:
            i += 2
        elif src[i] == '"':
            i += 1
            break
        else:
            i += 1
    chunk = src[s_start:i]
    if str_mode in ("keep", "keep_offsets"):
        out.append(chunk)
    elif str_mode == "mask":
        if len(chunk) >= 3 and chunk.endswith('"'):
            out.append(chunk[:2] + _space_preserving_newlines(chunk[2:-1]) + '"')
        else:
            out.append(chunk[:2] + _space_preserving_newlines(chunk[2:]))
    elif str_mode == "single":
        nl = chunk.count("\n")
        out.append(chunk if nl == 0 else '""' + ("\n" * nl) + '""')
    else:
        marker = " __BLOOD_CSTR__ " if ch == "c" else " "
        out.append(marker + ("\n" * chunk.count("\n")))
    return i


def _lex_quoted_string(src: str, start: int, out: list[str], str_mode: str) -> int:
    """Consumes `"..."` including `${...}` and `$ident` interpolations."""
    n = len(src)
    keep = str_mode in ("keep", "single", "keep_offsets")
    mask = str_mode == "mask"
    target: list[str] = [] if str_mode == "single" else out
    target.append('"' if (keep or mask) else " ")
    i = start + 1
    while i < n:
        c = src[i]
        c_nxt = src[i + 1] if i + 1 < n else ""
        if c == "\\" and i + 1 < n:
            if keep:
                target.append(src[i : i + 2])
            elif mask:
                target.append(_space_preserving_newlines(src[i : i + 2]))
            elif c_nxt == "\n":
                target.append("\n")
            i += 2
        elif c == '"':
            target.append('"' if (keep or mask) else " ")
            i += 1
            break
        elif c == "$" and c_nxt == "$":
            if keep:
                target.append("$$")
            elif mask:
                target.append("  ")
            i += 2
        elif c == "$" and c_nxt == "{":
            if keep:
                target.append("${")
                nested_mode = "keep_offsets" if str_mode == "keep_offsets" else "keep"
                i = _lex_blood_segment(src, i + 2, True, nested_mode, target)
                if i > 0 and i <= n and src[i - 1] == "}":
                    target.append("}")
            elif mask:
                inner_start = i
                i = _lex_blood_segment(src, i + 2, True, "discard", [])
                target.append(_space_preserving_newlines(src[inner_start:i]))
            else:
                target.append(" ")
                i = _lex_blood_segment(src, i + 2, True, "strip", target)
                target.append(" ")
        elif c == "$" and (c_nxt.isalpha() or c_nxt == "_"):
            j = i + 1
            while j < n and _is_ident_char(src[j]):
                j += 1
            if keep:
                target.append(src[i:j])
            elif mask:
                target.append(" " * (j - i))
            else:
                target.append(" " + src[i + 1 : j] + " ")
            i = j
        else:
            if keep:
                target.append(c)
            elif mask:
                target.append("\n" if c == "\n" else " ")
            elif c == "\n":
                target.append("\n")
            i += 1
    if str_mode == "single":
        chunk = "".join(target)
        nl = chunk.count("\n")
        out.append(chunk if nl == 0 else '""' + ("\n" * nl) + '""')
    return i


def _lex_blood_segment(
    src: str, start: int, stop_on_rbrace: bool, str_mode: str, out: list[str]
) -> int:
    """Lexes Blood source, handling comments, char literals, raw/byte/c/interpolated strings."""
    n = len(src)
    i = start
    brace_depth = 0
    preserve_offsets = str_mode in ("mask", "keep_offsets")
    emit = str_mode != "discard"
    inner_mode = str_mode

    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""
        if stop_on_rbrace:
            if ch == "{":
                brace_depth += 1
            elif ch == "}":
                if brace_depth == 0:
                    return i + 1
                brace_depth -= 1

        if ch == "/" and nxt == "/":
            c_start = i
            i += 2
            while i < n and src[i] != "\n":
                i += 1
            if emit and preserve_offsets:
                out.append(" " * (i - c_start))
            continue

        if ch == "/" and nxt == "*":
            c_start = i
            depth = 1
            i += 2
            while i < n and depth > 0:
                if src[i] == "/" and i + 1 < n and src[i + 1] == "*":
                    depth += 1
                    i += 2
                elif src[i] == "*" and i + 1 < n and src[i + 1] == "/":
                    depth -= 1
                    i += 2
                else:
                    i += 1
            if emit:
                if preserve_offsets:
                    out.append(_space_preserving_newlines(src[c_start:i]))
                else:
                    out.append(("\n" * src[c_start:i].count("\n")) + " ")
            continue

        if ch == "'":
            after_char = lex_char_literal(src, i)
            if after_char != -1:
                if emit:
                    if str_mode == "strip":
                        out.append(" ")
                    elif str_mode == "mask":
                        out.append("'" + (" " * (after_char - i - 2)) + "'")
                    else:
                        out.append(src[i:after_char])
                i = after_char
                continue

        if ch == "r" and nxt in ("#", '"'):
            after_raw = lex_raw_string(src, i, out if emit else None, inner_mode)
            if after_raw != -1:
                i = after_raw
                continue

        if ch in ("b", "c") and nxt == '"':
            after_pfx = _lex_prefixed_string(src, i, out if emit else [], inner_mode)
            if after_pfx != -1:
                i = after_pfx
                continue

        if ch == '"':
            i = _lex_quoted_string(src, i, out if emit else [], inner_mode)
            continue

        if emit:
            out.append(ch)
        i += 1
    return i


def strip_blood_comments_and_strings(src: str) -> str:
    """Strips comments and string bodies while preserving `${...}`/`$ident` code and newlines."""
    out: list[str] = []
    _lex_blood_segment(src, 0, False, "strip", out)
    return "".join(out)


def strip_blood_comments_only(src: str) -> str:
    """Strips comments while keeping all string and char literals intact."""
    out: list[str] = []
    _lex_blood_segment(src, 0, False, "keep", out)
    return "".join(out)


def strip_blood_comments_and_multiline_strings(src: str) -> str:
    """Strips comments and multiline string bodies while keeping single-line strings."""
    out: list[str] = []
    _lex_blood_segment(src, 0, False, "single", out)
    return "".join(out)


def mask_blood_for_fuzz_scan(src: str) -> tuple[str, str]:
    """Returns `(no_comments, masked_strings)` with identical character offsets and newlines."""
    no_comments: list[str] = []
    masked: list[str] = []
    _lex_blood_segment(src, 0, False, "keep_offsets", no_comments)
    _lex_blood_segment(src, 0, False, "mask", masked)
    return "".join(no_comments), "".join(masked)


def extract_balanced_parens(text: str, open_idx: int) -> str:
    """Extracts the substring inside balanced `(...)` starting at `open_idx`."""
    depth = 0
    j = open_idx
    n = len(text)
    while j < n:
        ch = text[j]
        if ch == "r" and j + 1 < n and text[j + 1] in ("#", '"'):
            after = lex_raw_string(text, j, None, "keep")
            if after != -1:
                j = after
                continue
        if ch == '"':
            j += 1
            while j < n:
                if text[j] == "\\" and j + 1 < n:
                    j += 2
                elif text[j] == '"':
                    j += 1
                    break
                else:
                    j += 1
            continue
        if ch == "'":
            after_char = lex_char_literal(text, j)
            if after_char != -1:
                j = after_char
                continue
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1 : j]
        j += 1
    return ""


def preceding_attrs(masked: str, pos: int) -> tuple[int, int]:
    """Finds the `[start, pos)` span of stacked `@attr` / `@attr(...)` annotations before `pos`."""
    i = pos
    while i > 0:
        j = i
        while j > 0 and masked[j - 1].isspace():
            j -= 1
        if j == 0:
            break
        if masked[j - 1] == ")":
            depth = 1
            k = j - 2
            while k >= 0 and depth > 0:
                if masked[k] == ")":
                    depth += 1
                elif masked[k] == "(":
                    depth -= 1
                k -= 1
            if depth != 0:
                break
            j = k + 1
            while j > 0 and masked[j - 1].isspace():
                j -= 1
        k = j
        while k > 0 and _is_ident_char(masked[k - 1]):
            k -= 1
        if k > 0 and k < j and masked[k - 1] == "@":
            i = k - 1
            continue
        break
    return i, pos
