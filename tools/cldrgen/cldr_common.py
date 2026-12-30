"""Shared constants, packing primitives, and profile definitions for tools/cldrgen."""

from __future__ import annotations

import hashlib
from pathlib import Path
import sys

sys.dont_write_bytecode = True

TOOL_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOL_DIR.parent.parent
DATA_DIR = TOOL_DIR / "data"
LOCK_PATH = TOOL_DIR / "cldr-lock.json"
IR_PATH = DATA_DIR / "cldr-48.2.3-ir.json.gz"
TEXT_IR_PATH = DATA_DIR / "unicode18-cldr48-text-ir.json.gz"

CLDR_VERSION = "48.2.3"
CLDR_ARCHIVE_NAME = "cldr-48.2.3-json-full.zip"
CLDR_ARCHIVE_URL = (
    "https://github.com/unicode-org/cldr-json/releases/download/48.2.3/"
    "cldr-48.2.3-json-full.zip"
)
CLDR_ARCHIVE_SHA256 = "d580253a99baea84f7fc361b91a73023f2268331a1671244cf8180b4e008e0e4"

BDAT_MAGIC = b"BDAT"
BDAT_VERSION = 1
BDAT_SECTION_COUNT = 16
BDAT_HEADER_SIZE = 64
BDAT_DIR_ENTRY_SIZE = 16

# Canonical 48 MeasureUnit base IDs (0..43 direct CLDR units, 44..47 IEC binary digital units).
CLDR_BASE_UNIT_KEYS = (
    # Length (0..7)
    "length-millimeter", "length-centimeter", "length-meter", "length-kilometer",
    "length-inch", "length-foot", "length-yard", "length-mile",
    # Mass (8..12)
    "mass-milligram", "mass-gram", "mass-kilogram", "mass-ounce", "mass-pound",
    # Temperature (13..15)
    "temperature-celsius", "temperature-fahrenheit", "temperature-kelvin",
    # Duration (16..25)
    "duration-nanosecond", "duration-microsecond", "duration-millisecond", "duration-second",
    "duration-minute", "duration-hour", "duration-day", "duration-week", "duration-month", "duration-year",
    # Digital SI (26..32)
    "digital-bit", "digital-byte", "digital-kilobyte", "digital-megabyte",
    "digital-gigabyte", "digital-terabyte", "digital-petabyte",
    # Digital IEC binary (33..36, composed from 1024p1..1024p4 + digital-byte)
    "digital-kibibyte", "digital-mebibyte", "digital-gibibyte", "digital-tebibyte",
    # Speed (37..39)
    "speed-kilometer-per-hour", "speed-meter-per-second", "speed-mile-per-hour",
    # Volume (40..43)
    "volume-milliliter", "volume-liter", "volume-fluid-ounce", "volume-gallon",
    # Area (44..47)
    "area-square-meter", "area-square-kilometer", "area-square-foot", "area-acre",
)
UNIT_KEY_TO_ID = {k: i for i, k in enumerate(CLDR_BASE_UNIT_KEYS)}
UNIT_WIDTHS = ("short", "narrow", "long")
UNIT_WIDTH_TO_ID = {"short": 0, "narrow": 1, "long": 2}

# Core locales baked into data/cldr_units.blood (--profile core); full 766 locales live in full.bdat.
CORE_UNIT_LOCALES = (
    "ar", "de", "en", "es", "fi", "fr", "he", "hi", "id", "it",
    "ja", "ko", "nl", "pl", "pt", "ru", "sl", "tr", "zh",
)

# Canonical CLDR date/time availableFormats skeletons (indices 0..11).
DATE_SKELETON_KEYS = (
    "yMd", "yMMMd", "MMMd", "MMMEd", "yMMM", "yMMMM", "yQQQ",
    "Hm", "hm", "Hms", "hms", "dt_med",
)

# Canonical CLDR date/time intervalFormats (kind 1..6) and diff-field indices.
DATE_INTERVAL_GROUPS = (
    (1, "yMMMd", ("y", "M", "d")),
    (2, "yMd", ("y", "M", "d")),
    (3, "yMMMM", ("y", "M")),
    (4, "MMMd", ("M", "d")),
    (5, "Hm", ("H", "m")),
    (6, "hm", ("a", "h", "m")),
)

SUPPORTED_NUMBERING_SYSTEMS = ("latn", "arab", "arabext", "deva", "beng")
NS_TO_ID = {name: idx for idx, name in enumerate(SUPPORTED_NUMBERING_SYSTEMS)}

PLURAL_CATS = ("zero", "one", "two", "few", "many", "other")
PLURAL_CAT_TO_ID = {name: idx for idx, name in enumerate(PLURAL_CATS)}

# Active non-tender ISO 4217 codes included alongside active legal-tender currencies (~166 total).
EXTRA_ISO_4217 = frozenset({
    "BOV", "CHE", "CHW", "CLF", "COU", "MXV", "UYI", "UYW",
    "XAG", "XAU", "XDR", "XPD", "XPT",
})

# ISO 4217 official minor units where CLDR currencyData.json sets display/cash _digits=0.
ISO_4217_MINOR_OVERRIDES = {
    "IDR": 2,
}

# Disambiguated international symbol / narrow-symbol overrides preserving v0.3.0 parity.
CURRENCY_SYMBOL_OVERRIDES: dict[str, tuple[str | None, str | None]] = {
    "USD": ("US$", "$"),
    "JPY": ("JP\u00a5", "\u00a5"),
    "SGD": ("S$", "$"),
    "CLP": ("CLP$", "$"),
    "DKK": ("kr.", "kr"),
    "KWD": ("KWD", "KD"),
    "BHD": ("BHD", "BD"),
    "JOD": ("JOD", "JD"),
    "TND": ("TND", "DT"),
    "SAR": ("SAR", "SR"),
    "AED": ("AED", "DH"),
}

# Core locales baked into --profile core (top ~35+ global locales plus regional overrides).
CORE_BASE_LOCALES = (
    "ar", "az", "bg", "bn", "bs", "ca", "cs", "cy", "da", "de",
    "el", "en", "es", "et", "fa", "fi", "fil", "fr", "he", "hi",
    "hr", "hu", "id", "it", "ja", "ko", "lt", "lv", "mr", "ms",
    "nb", "nl", "nn", "no", "pa", "pl", "pt", "ro", "ru", "sk",
    "sl", "sr", "sv", "ta", "th", "tr", "uk", "ur", "uz", "vi",
    "yue", "zh",
)

CORE_REGIONAL_LOCALES = (
    "ar-AE", "ar-BH", "ar-DJ", "ar-DZ", "ar-EG", "ar-ER", "ar-IL", "ar-IQ",
    "ar-JO", "ar-KM", "ar-KW", "ar-LB", "ar-LY", "ar-MA", "ar-MR", "ar-OM",
    "ar-PS", "ar-QA", "ar-SA", "ar-SD", "ar-SO", "ar-SS", "ar-SY", "ar-TD",
    "ar-TN", "ar-YE", "az-Arab", "bn-IN", "de-CH", "en-GB", "en-IN", "en-US",
    "es-419", "es-AR", "es-CL", "es-CO", "es-DO", "es-EC", "es-GT", "es-MX",
    "es-PA", "es-PE", "es-PR", "es-US", "es-UY", "fa-AF", "it-CH", "pa-Arab",
    "pt-PT", "sr-Latn", "ur-IN", "uz-Arab", "zh-Hant",
)

CORE_DATE_LOCALES = (
    "ar", "bn", "cs", "cy", "da", "de", "el", "en", "es", "fa",
    "fi", "fr", "he", "hi", "hu", "id", "it", "ja", "ko", "lt",
    "mr", "nb", "nl", "pl", "pt", "ro", "ru", "sk", "sl", "sv",
    "th", "tr", "uk", "ur", "vi", "zh",
)

CORE_DISPLAY_LOCALES = (
    "en", "de", "fr", "es", "pt", "ja", "zh", "zh-Hant", "ru", "ar",
    "he", "ko", "hi", "pl", "it", "nl", "tr", "sv", "da", "fi",
    "nb", "cs", "ro", "uk", "vi", "th", "el", "hu", "sl", "lt",
    "fa", "ur", "cy", "bn", "id",
)

CORE_DISPLAY_LANG_TARGETS = (
    "ar", "az", "bg", "bn", "bs", "ca", "ckb", "cs", "cy", "da",
    "de", "dv", "el", "en", "es", "et", "fa", "fi", "fil", "fr",
    "he", "hi", "hr", "hu", "id", "it", "ja", "ko", "lt", "lv",
    "mr", "ms", "nb", "nl", "nn", "no", "pa", "pl", "ps", "pt",
    "ro", "ru", "sd", "sk", "sl", "sr", "sv", "ta", "th", "tr",
    "ug", "uk", "ur", "uz", "vi", "yi", "yue", "zh",
)

CORE_DISPLAY_SCRIPTS = (
    "Adlm", "Arab", "Armn", "Beng", "Cyrl", "Deva", "Ethi", "Geor",
    "Grek", "Gujr", "Guru", "Hang", "Hani", "Hans", "Hant", "Hebr",
    "Hira", "Jpan", "Kana", "Khmr", "Knda", "Kore", "Laoo", "Latn",
    "Mlym", "Mong", "Mymr", "Nkoo", "Orya", "Rohg", "Sinh", "Syrc",
    "Taml", "Telu", "Thaa", "Thai", "Tibt",
)

CORE_DISPLAY_REGIONS = (
    "001", "150", "419", "AE", "AF", "AR", "AT", "AU", "BD", "BE",
    "BG", "BH", "BR", "CA", "CD", "CH", "CL", "CN", "CO", "CW",
    "CZ", "DE", "DK", "EE", "EG", "ES", "FI", "FR", "GB", "GR",
    "HK", "HR", "HU", "ID", "IE", "IL", "IN", "IQ", "IR", "IS",
    "IT", "JO", "JP", "KR", "KW", "LT", "LV", "MA", "MM", "MO",
    "MV", "MX", "MY", "NL", "NO", "NZ", "OM", "PE", "PH", "PK",
    "PL", "PT", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK",
    "TH", "TL", "TN", "TR", "TW", "UA", "US", "VN", "YE", "ZA",
)

# Short territory overrides where CLDR -alt-short is the standard short form (e.g. Hong Kong).
SHORT_TERRITORY_CODES = frozenset({"HK", "MO"})

# Major core currencies localized across display locales in --profile core.
CORE_DISPLAY_CURRENCIES = (
    "AED", "AUD", "BHD", "BRL", "CAD", "CHF", "CLP", "CNY", "CZK", "DKK",
    "EUR", "GBP", "HKD", "IDR", "ILS", "INR", "ISK", "JOD", "JPY", "KRW",
    "KWD", "MXN", "NOK", "NZD", "OMR", "PLN", "RON", "RUB", "SAR", "SEK",
    "SGD", "THB", "TND", "TRY", "TWD", "UAH", "USD", "VND", "ZAR",
)

FULL_DISPLAY_LOCALES = (
    "en", "es", "zh", "zh-Hant", "hi", "fr", "de", "ja", "pt", "nl",
    "ko", "pl", "it", "ru", "tr", "id", "vi", "sv", "da", "fi",
    "uk", "cs", "ro", "th", "nb", "nn", "ar", "he", "fa", "ur",
    "bn", "mr", "cy", "sl", "lt", "el", "hu", "sk", "bg", "hr",
    "sr", "sr-Latn", "et", "lv", "ca", "ms", "fil", "ta", "az", "pa",
    "uz", "yue",
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fnv1a_64(data: bytes) -> int:
    h = 0xCBF29CE484222325
    for b in data:
        h ^= b
        h = (h * 0x00000100000001B3) & 0xFFFFFFFFFFFFFFFF
    return h


def pack_lang_u64(code: str) -> int:
    """Packs 2..8 lowercase ASCII language bytes big-endian into u64 (matching Language.raw)."""
    raw = code.lower().encode("ascii")
    if not raw or len(raw) > 8:
        raise ValueError(f"invalid language code: {code!r}")
    val = 0
    for i, b in enumerate(raw):
        val |= b << ((7 - i) * 8)
    return val


def pack_script_u32(code: str) -> int:
    """Packs 4 Title Case ASCII script bytes big-endian into u32 (matching Script.raw)."""
    if len(code) != 4:
        raise ValueError(f"invalid script code: {code!r}")
    norm = code[0].upper() + code[1:].lower()
    raw = norm.encode("ascii")
    return (raw[0] << 24) | (raw[1] << 16) | (raw[2] << 8) | raw[3]


def pack_region_u32(code: str) -> int:
    """Packs 2-alpha or 3-digit ASCII region big-endian into u32 (matching Region.raw)."""
    norm = code.upper()
    raw = norm.encode("ascii")
    if len(raw) == 2:
        return (raw[0] << 24) | (raw[1] << 16)
    if len(raw) == 3 and norm.isdigit():
        return (raw[0] << 24) | (raw[1] << 16) | (raw[2] << 8)
    raise ValueError(f"invalid region code: {code!r}")


def pack_iso3_u32(code: str) -> int:
    """Packs 3 uppercase ASCII ISO 4217 bytes big-endian with trailing zero."""
    raw = code.upper().encode("ascii")
    if len(raw) != 3:
        raise ValueError(f"invalid ISO 4217 code: {code!r}")
    return (raw[0] << 24) | (raw[1] << 16) | (raw[2] << 8)


def pack_qual_u32(tag_tail: str | None) -> int:
    """Packs optional script (4-char) or region (2-char/3-digit) qualifier into u32 (0 = none)."""
    if not tag_tail:
        return 0
    if len(tag_tail) == 4 and tag_tail.isalpha():
        return pack_script_u32(tag_tail)
    return pack_region_u32(tag_tail)


def try_split_locale_key(tag: str) -> tuple[int, int] | None:
    """Splits a CLDR locale key like 'en', 'zh-Hant', 'ar-SA' into (lang_raw, qual_raw), or None for variants."""
    parts = tag.replace("_", "-").split("-")
    if not parts or not parts[0].isalpha() or len(parts[0]) > 8:
        return None
    lang_raw = pack_lang_u64(parts[0])
    if len(parts) == 1:
        return lang_raw, 0
    if len(parts) == 2:
        tail = parts[1]
        if (len(tail) == 4 and tail.isalpha()) or (len(tail) == 2 and tail.isalpha()) or (len(tail) == 3 and tail.isdigit()):
            return lang_raw, pack_qual_u32(tail)
        return None
    return None


def split_locale_key(tag: str) -> tuple[int, int]:
    """Splits a CLDR locale key like 'en', 'zh-Hant', 'ar-SA' into (lang_raw, qual_raw)."""
    res = try_split_locale_key(tag)
    if res is None:
        raise ValueError(f"unsupported locale key: {tag!r}")
    return res


def escape_blood_str(s: str) -> str:
    """Escapes a Python str as a Blood string literal with zero U+2014 em dashes or interpolation."""
    out = ['"']
    for ch in s:
        cp = ord(ch)
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "$":
            out.append("$$")
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        elif cp < 0x20 or cp in (0x00A0, 0x200E, 0x200F, 0x2014, 0x202F, 0x061C):
            out.append(f"\\u{{{cp:04X}}}")
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def format_blood_bytes_literal(data: bytes) -> str:
    """Encodes raw bytes as a Blood b\"...\" byte array literal."""
    return 'b"' + "".join(f"\\x{b:02x}" for b in data) + '"'


def pack_u16_le(v: int) -> bytes:
    if not (0 <= v <= 0xFFFF):
        raise ValueError(f"u16 overflow: {v}")
    return v.to_bytes(2, "little")


def pack_u32_le(v: int) -> bytes:
    return v.to_bytes(4, "little")


def pack_lang3_bytes(code: str) -> bytes:
    """Packs 2..3 lowercase ASCII language bytes (big-endian order, right-padded with 0)."""
    raw = code.lower().encode("ascii")
    if not (2 <= len(raw) <= 3):
        raise ValueError(f"expected 2..3 char language code, got {code!r}")
    return bytes([raw[0], raw[1], raw[2] if len(raw) == 3 else 0])


def pack_lang3_u32(code: str) -> int:
    b = pack_lang3_bytes(code)
    return (b[0] << 16) | (b[1] << 8) | b[2]


class StringPool:
    """Deterministic longest-first substring & suffix-prefix overlap UTF-8 string pool."""

    def __init__(self) -> None:
        self._buf = bytearray()
        self._pending: set[str] = set()
        self._index: dict[str, tuple[int, int]] = {}

    def add(self, text: str) -> None:
        if text not in self._index:
            self._pending.add(text)

    def pack(self) -> None:
        if not self._pending:
            return
        items = sorted(
            ((s.encode("utf-8"), s) for s in self._pending),
            key=lambda kv: (-len(kv[0]), kv[0]),
        )
        self._pending.clear()
        for raw, text in items:
            pos = self._buf.find(raw)
            if pos != -1:
                self._index[text] = (pos, len(raw))
                continue
            max_ov = min(len(raw) - 1, len(self._buf))
            ov = 0
            for k in range(max_ov, 0, -1):
                if self._buf[-k:] == raw[:k]:
                    ov = k
                    break
            off = len(self._buf) - ov
            self._buf.extend(raw[ov:])
            self._index[text] = (off, len(raw))

    def ref(self, text: str) -> tuple[int, int]:
        return self._index[text]

    def raw_bytes(self) -> bytes:
        self.pack()
        return bytes(self._buf)
