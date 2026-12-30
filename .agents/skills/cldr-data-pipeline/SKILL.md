---
name: cldr-data-pipeline
description: "Run and maintain the offline SHA-256-pinned CLDR v48 generator (tools/cldrgen/), deduplicated baked Blood tables (data/cldr_*.blood), zero-copy BDAT v1 binary packs, and pure service DataProvider (BakedProvider / BlobProvider) within the WASM budget."
---

# CLDR v48 Codegen & DataProvider Playbook

## 1. Offline Generator Architecture (`tools/cldrgen/`)

`tools/cldrgen/` is a 100% Python stdlib-only compiler that turns pinned Unicode CLDR v48 (`48.2.3`) and Unicode `18.0.0` archives into:
- **Compact canonical IRs:** `tools/cldrgen/data/cldr-48.2.3-ir.json.gz` and `tools/cldrgen/data/unicode18-cldr48-text-ir.json.gz` (committed, SHA-256 pinned in `tools/cldrgen/cldr-lock.json`).
- **12 Baked `--profile core` Blood modules (`pkg/i18n/data/*.blood`):** flat `namespace i18n`, `caps: []`, zero FFI, zero `blood lint --json` findings:
  - `pkg/i18n/data/cldr_plurals.blood`: 224 cardinal, 108 ordinal, and 91 plural-range rules compiled to a zero-alloc bytecode VM (`cldr_plural_eval_vm`).
  - `pkg/i18n/data/cldr_locale.blood`: 435 language aliases, 27 territory aliases, 37 RTL scripts, 258 RTL default languages, core likely subtags, shared `cldr_bpe_decode_buf`.
  - `pkg/i18n/data/cldr_currencies.blood`: all 166 active ISO 4217 currencies (`CurrencyCode`) + 255 region-to-currency mappings.
  - `pkg/i18n/data/cldr_numbers.blood`: deduplicated numbering symbol sets (`latn`, `arab`, `arabext`, `deva`, `beng`), `U+2212` minus, pluralized compact patterns.
  - `pkg/i18n/data/cldr_dates.blood`: format & standalone months/weekdays/quarters/eras/dayPeriods (BPE+phrase+overlap pooled).
  - `pkg/i18n/data/cldr_display.blood`: display names (`language_name`, `script_name`, `region_name`, `currency_name`, `endonym`).
  - `pkg/i18n/data/cldr_units.blood` & `pkg/i18n/data/cldr_ranges_skeletons.blood`: 48 CLDR units (`Short`/`Long`/`Narrow`), numeric ranges, time separators, date skeletons, and interval formats.
  - `pkg/i18n/data/{unicode_casing,unicode_break,cldr_collation,cldr_collation_han}.blood`: Unicode 18.0.0 SpecialCasing, UAX #29 break tables, and UCA 17.0.0 / CLDR 48.2 DUCET + Han tables (UAX #15 NFD/CCC/NFC delegate directly to `std.text.{combining_class, compose, decompose, mark_kind}`).
- **Binary `.bdat` v1 packs (`emit_bdat.py`):** deterministic 16-section little-endian packs (`--profile core`, `--profile full`, `--locales ...`) with a 64-byte header, FNV-1a 64-bit checksum over bytes `[24..]`, UTF-8 string pool (Section 0), and sorted fixed-width binary-searchable record tables (Sections 1..15).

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

## 3. Pure `service DataProvider` & `BlobProvider` Contracts (`pkg/i18n/data/blob*.blood`, `pkg/i18n/data/provider.blood`)

- **`caps: []` & Downward Core Layering:** `service DataProvider`, `DataProvider.Baked`, `DataProvider.Blob`, `BakedProvider`, and `BlobProvider` belong to the core layer (`CORE_MODULES`). They may only name `DataProvider` in `needs { ... }` (never host services or `Localizer`, enforced by `scripts/arch_localizer.py` and `scripts/check-arch.py`).
- **Bounds & Zero-Copy Safety (`BlobProvider.from_bytes`):**
  - Enforce `raw.len() <= MAX_DATA_BLOB_BYTES` (`32 MiB`), header/directory length `>= 256`, magic `"BDAT"`, version `1`, exact declared byte length, 12..=16 ordered sections, overflow-safe `soff <= total && slen <= total - soff`, `scnt <= slen / rsz && scnt * rsz == slen`, zero reserved bytes, FNV-1a 64-bit checksum, and UTF-8 validity across Section 0 and the CLDR version ref.
  - Keep `BlobProvider` backed directly by `std.bytes.Bytes` (`view_range` / `to_str_range`) with zero payload copying.
- **WASM Byte Budget:** After any table or emitter change, run `./scripts/verify-wasm.sh` and confirm 0 host imports on both full (`<= 360,000` B) and minimal core-only (`<= 90,000` B) probes.

## 4. Required Verification

```sh
python3 -B tools/cldrgen/cldrgen.py --check
python3 -B scripts/check-arch.py
blood lint --json
blood test
blood test --fuzz 10s --tag fuzz
./scripts/verify-wasm.sh
```
