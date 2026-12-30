"""Deterministic per-string BPE + phrase + overlap string pool compressor for CLDR v48 tables."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from cldr_common import pack_u16_le

_BPE_FREE1 = tuple(list(range(2, 32)) + [0x7F, 0xC0, 0xC1] + list(range(0xF5, 0x100)))
_BPE_TOK_IDX = {tok: i for i, tok in enumerate(_BPE_FREE1)}
_BPE_RESERVED = frozenset({1} | set(_BPE_FREE1))


class CompressedStringPool:
    """Deterministic per-string BPE(44) + phrase(<=256) + overlap StringPool with 100% lossless verification."""

    def __init__(self, max_phrases: int = 200) -> None:
        self._pending: set[str] = set()
        self._index: dict[str, tuple[int, int]] = {}
        self._d1 = b""
        self._d2_off = b""
        self._d2_buf = b""
        self._buf = b""
        self._max_phrases = max_phrases
        self._packed = False

    def add(self, text: str) -> None:
        assert not self._packed
        self._pending.add(text)

    @staticmethod
    def _decode(d1: bytes, d2_off: bytes, d2_buf: bytes, raw: bytes) -> tuple[bytes, int]:
        out = bytearray()
        max_sp = 0
        i = 0
        n = len(raw)
        while i < n:
            stk: list[int] = []
            b = raw[i]
            i += 1
            if b == 1 and i < n:
                pid = raw[i]
                i += 1
                ps = int.from_bytes(d2_off[pid * 2 : pid * 2 + 2], "little")
                pe = int.from_bytes(d2_off[pid * 2 + 2 : pid * 2 + 4], "little")
                for k in range(pe - 1, ps - 1, -1):
                    stk.append(d2_buf[k])
            else:
                stk.append(b)
            while stk:
                if len(stk) > max_sp:
                    max_sp = len(stk)
                cur = stk.pop()
                ti = _BPE_TOK_IDX.get(cur)
                if ti is not None and ti * 2 + 1 < len(d1):
                    stk.append(d1[ti * 2 + 1])
                    stk.append(d1[ti * 2])
                else:
                    out.append(cur)
        return bytes(out), max_sp

    def pack(self) -> None:
        if self._packed:
            return
        self._packed = True
        texts = sorted(self._pending)
        encoded: dict[str, bytes] = {}
        for t in texts:
            b = t.encode("utf-8")
            assert len(b) <= 120, f"CLDR string exceeds 120B stack decode buffer: {len(b)} ({t!r})"
            assert not any(x in _BPE_RESERVED for x in b), f"reserved BPE byte in {t!r}"
            encoded[t] = b

        # 1. Train up to 44 recursive 1-byte BPE tokens strictly within string boundaries.
        d1 = bytearray()
        for tok in _BPE_FREE1:
            counts: dict[bytes, int] = {}
            for raw in encoded.values():
                for i in range(len(raw) - 1):
                    pair = raw[i : i + 2]
                    counts[pair] = counts.get(pair, 0) + 1
            if not counts:
                break
            best_pair, best_cnt = max(counts.items(), key=lambda kv: (kv[1], kv[0]))
            if best_cnt <= 3:
                break
            p0, p1 = best_pair[0], best_pair[1]
            for t, raw in list(encoded.items()):
                if best_pair not in raw:
                    continue
                out = bytearray()
                i = 0
                n = len(raw)
                while i < n:
                    if i + 1 < n and raw[i] == p0 and raw[i + 1] == p1:
                        out.append(tok)
                        i += 2
                    else:
                        out.append(raw[i])
                        i += 1
                encoded[t] = bytes(out)
            d1.extend(best_pair)

        # 2. Train up to max_phrases non-recursive 2-byte phrases (0x01, pid) over d1-encoded strings.
        phrases: list[bytes] = []
        for pid in range(min(self._max_phrases, 255)):
            best_gain = 0
            best_sub = b""
            for L in range(3, 13):
                counts2: dict[bytes, int] = {}
                for raw in encoded.values():
                    n = len(raw)
                    i = 0
                    while i < n:
                        if raw[i] == 1:
                            i += 2
                            continue
                        seg_end = i
                        while seg_end < n and raw[seg_end] != 1:
                            seg_end += 1
                        for j in range(i, seg_end - L + 1):
                            sub = raw[j : j + L]
                            counts2[sub] = counts2.get(sub, 0) + 1
                        i = seg_end
                for sub, cnt in counts2.items():
                    gain = (L - 2) * cnt - (L + 2)
                    if gain > best_gain or (gain == best_gain and gain > 0 and sub < best_sub):
                        best_gain = gain
                        best_sub = sub
            if best_gain < 4:
                break
            L = len(best_sub)
            hits = 0
            updated: dict[str, bytes] = {}
            for t, raw in encoded.items():
                if best_sub not in raw:
                    continue
                out = bytearray()
                i = 0
                n = len(raw)
                while i < n:
                    if raw[i] == 1 and i + 1 < n:
                        out.append(1)
                        out.append(raw[i + 1])
                        i += 2
                    elif i + L <= n and raw[i : i + L] == best_sub:
                        out.append(1)
                        out.append(pid)
                        i += L
                        hits += 1
                    else:
                        out.append(raw[i])
                        i += 1
                updated[t] = bytes(out)
            if (L - 2) * hits - (L + 2) < 4:
                break
            encoded.update(updated)
            phrases.append(best_sub)

        d2_off = bytearray(pack_u16_le(0))
        d2_buf = bytearray()
        for phr in phrases:
            d2_buf.extend(phr)
            d2_off.extend(pack_u16_le(len(d2_buf)))

        # 3. Longest-first substring & suffix-prefix overlap pooling over compressed byte slices.
        buf = bytearray()
        items = sorted(((raw, t) for t, raw in encoded.items()), key=lambda kv: (-len(kv[0]), kv[0]))
        for raw, t in items:
            pos = buf.find(raw)
            if pos != -1:
                self._index[t] = (pos, len(raw))
                continue
            max_ov = min(len(raw) - 1, len(buf))
            ov = 0
            for k in range(max_ov, 0, -1):
                if buf[-k:] == raw[:k]:
                    ov = k
                    break
            off = len(buf) - ov
            buf.extend(raw[ov:])
            self._index[t] = (off, len(raw))

        self._d1 = bytes(d1)
        self._d2_off = bytes(d2_off)
        self._d2_buf = bytes(d2_buf)
        self._buf = bytes(buf)

        # 4. Mechanically self-verify 100% lossless round-trip and <= 64B stack bound for every string.
        for t in texts:
            off, ln = self._index[t]
            dec, sp = self._decode(self._d1, self._d2_off, self._d2_buf, self._buf[off : off + ln])
            assert sp <= 64, f"BPE stack overflow ({sp} > 64) for {t!r}"
            assert dec.decode("utf-8") == t, f"BPE decode mismatch: {dec!r} != {t!r}"

    def ref(self, text: str) -> tuple[int, int]:
        return self._index[text]

    def tables(self) -> tuple[bytes, bytes, bytes, bytes]:
        self.pack()
        return self._d1, self._d2_off, self._d2_buf, self._buf
