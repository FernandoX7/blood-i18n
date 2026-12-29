---
name: cldr-data-pipeline
description: "Run and maintain the offline SHA-256-pinned CLDR v48 generator (tools/cldrgen/), deduplicated baked Blood tables (data/cldr_*.blood), zero-copy BDAT v1 binary packs, and pure service DataProvider (BakedProvider / BlobProvider) within the WASM budget."
---

# CLDR v48 Codegen & DataProvider Playbook

## 1. Offline Generator Architecture (`tools/cldrgen/`)

`tools/cldrgen/` is a 100% Python stdlib-only compiler that turns pinned Unicode CLDR v48 (`48.2.3`) JSON archives into:
- **Compact canonical IR:** `tools/cldrgen/data/cldr-48.2.3-ir.json.gz` (committed, SHA-256 pinned in `tools/cldrgen/cldr-lock.json`).
- **Baked `--profile core` Blood modules (`data/cldr_*.blood`):** flat `namespace i18n`, `caps: []`, zero FFI, zero `blood lint --json` findings:
  - `data/cldr_plurals.blood`: 224 cardinal -> 40 deduplicated rules, 108 ordinal -> 25 rules, 91 plural ranges -> 19 nibble-packed tables.
  - `data/cldr_locale.blood`: 435 language aliases, 27 territory aliases, 37 RTL scripts, 258 RTL default languages, core likely subtags.
  - `data/cldr_currencies.blood`: all 166 active ISO 4217 currencies (`CurrencyCode`) + 255 region-to-currency mappings.
  - `data/cldr_numbers.blood`: numbering systems (`latn`, `arab`, `arabext`, `deva`, `beng`), CLDR `U+2212` minus signs, pluralized compact patterns.
  - `data/cldr_dates.blood`: format & standalone months/weekdays (separate pool for tree-shaking) + quarters, eras, and AM/PM dayPeriods.
  - `data/cldr_display.blood`: per-marker string pools (`language_name`, `script_name`, `region_name`, `currency_name`).
- **Binary `.bdat` v1 packs (`emit_bdat.py`):** deterministic 12-section little-endian packs (`--profile core`, `--profile full`, `--locales ...`) with a 64-byte header, FNV-1a 64-bit checksum over bytes `[24..]`, UTF-8 string pool (Section 0), and sorted fixed-width binary-searchable record tables (Sections 1..11).

## 2. Exact Commands

```sh
# Determinism & SHA-256 lock gate (offline; runs in ./scripts/gate.sh)
python3 -B tools/cldrgen/cldrgen.py --check

# Regenerate data/cldr_*.blood from committed IR
python3 -B tools/cldrgen/cldrgen.py --generate --profile core

# Build a binary .bdat pack for runtime BlobProvider loading
python3 -B tools/cldrgen/cldrgen.py --profile full --out-bdat /tmp/cldr48-full.bdat
python3 -B tools/cldrgen/cldrgen.py --locales en,es,fr,de,ja,ar --out-bdat /tmp/subset.bdat

# Refresh IR and lockfile from a downloaded official Unicode CLDR JSON zip
python3 -B tools/cldrgen/cldrgen.py --from-archive /path/to/cldr-48.2.3-json-full.zip --update-lock
```

Always run with `python3 -B` (zero `__pycache__`/`*.pyc`). When refreshing from an upstream zip, `extract.py` automatically self-verifies the LDML plural rule compiler against all 7,327 official CLDR `@integer`/`@decimal` sample assertions before writing IR.

## 3. Pure `service DataProvider` & `BlobProvider` Contracts (`data/blob.blood`, `data/provider.blood`)

- **`caps: []` & Downward Core Layering:** `service DataProvider`, `DataProvider.Baked`, `DataProvider.Blob`, `BakedProvider`, and `BlobProvider` belong to the core layer (`CORE_MODULES`). They may only name `DataProvider` in `needs { ... }` (never host services or `Localizer`, enforced by `scripts/arch_localizer.py` and `scripts/check-arch.py`).
- **Bounds & Zero-Copy Safety (`BlobProvider.from_bytes`):**
  - Enforce `raw.len() <= MAX_DATA_BLOB_BYTES` (`32 MiB`), header/directory length `>= 256`, magic `"BDAT"`, version `1`, exact declared byte length, 12 ordered sections, overflow-safe `soff <= total && slen <= total - soff`, `scnt <= slen / rsz && scnt * rsz == slen`, zero reserved bytes, FNV-1a 64-bit checksum, and UTF-8 validity across Section 0 and the CLDR version ref.
  - Keep `BlobProvider` backed directly by `std.bytes.Bytes` (`view_range` / `to_str_range`) with zero payload copying.
- **WASM Byte Budget:** After any table or emitter change, run `./scripts/verify-wasm.sh` and confirm 0 host imports and `i18n_probe.wasm <= 360,000` B.

## 4. Required Verification

```sh
python3 -B tools/cldrgen/cldrgen.py --check
python3 -B scripts/check-arch.py
blood lint --json
blood test
blood test --fuzz 10s --tag fuzz
./scripts/verify-wasm.sh
```
