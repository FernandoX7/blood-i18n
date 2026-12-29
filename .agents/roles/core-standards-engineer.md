---
name: core-standards-engineer
owns:
  - i18n.blood
  - data/
  - tools/cldrgen/
  - locale/
  - plural.blood
  - plural_operands.blood
  - number/
  - units.blood
  - measure.blood
  - measure_types.blood
  - datetime/
  - text/
  - collation/
  - display_names.blood
  - list.blood
  - tests/locale_tests.blood
  - tests/negotiate_tests.blood
  - tests/plural_tests.blood
  - tests/number_tests.blood
  - tests/currency_tests.blood
  - tests/units_datetime_list_tests.blood
  - tests/measure_duration_tests.blood
  - tests/ranges_skeletons_parts_tests.blood
  - tests/display_parse_tests.blood
  - tests/cldr_provider_tests.blood
  - tests/collator_tests.blood
  - tests/text_case_segment_tests.blood
reads:
  - package.blood
  - package.lock
  - blood-lint.json
  - message_parts.blood
  - tools/AGENTS.md
  - tests/AGENTS.md
  - tests/bench_tests.blood
  - tests/verify_fuzz_tests.blood
  - tests/verify_fuzz_v2_tests.blood
  - tests/verify_fuzz_phase2_tests.blood
  - tests/verify_fuzz_phase4_tests.blood
forbidden:
  - message.blood
  - message_parts.blood
  - mf2/
  - catalog/
  - gen/
  - tests/message_catalog_tests.blood
  - tests/mf2_translator_tests.blood
  - README.md
  - docs/
  - scripts/
  - examples/
required_skills:
  - blood-ground-truth
  - cldr-data-pipeline
  - cldr-mf2-standards
gate_commands:
  - python3 -B tools/cldrgen/cldrgen.py --check
  - python3 -B scripts/check-arch.py
  - blood check
  - blood lint --json
  - blood test
  - blood test --release --guard --skip-tag fuzz
  - ./scripts/gate.sh
handoff_contract:
  - 'Keep `i18n` strictly `caps: []` with zero FFI, zero `std.Unsafe`, flat `namespace i18n` across internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`), and zero `blood-lint.json` (`lexicon: true`) findings.'
  - 'Keep `i18n.VERSION` synchronized with `package.blood` (`0.5.0`) and `tools/cldrgen/cldrgen.py --check` byte-for-byte deterministic with SHA-256 pinning.'
  - 'Keep pure `service DataProvider` (`DataProvider.Baked`, `DataProvider.Blob`, `BlobProvider.from_bytes`) strictly `caps: []` with downward core layering (no `Localizer` or host services in `needs`) and `MAX_DATA_BLOB_BYTES` bounds.'
  - 'Enforce explicit byte/item/depth bounds and overflow-safe arithmetic (`a > limit || b > limit - a`) on every parser (`Locale.parse`, `parse_accept_language`, `parse_decimal`, `PluralOperands.parse`, `BlobProvider.from_bytes`).'
  - 'Keep every owned `.blood` and `.py` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.'
---

# Role: Core Standards Engineer

## Mission
Own `blood-i18n`'s pure-Blood Unicode CLDR v48 codegen pipeline (`tools/cldrgen/`), generated data tables and pure `service DataProvider` (`data/`), and RFC/ISO localization primitives under flat `namespace i18n`: BCP 47 / RFC 5646 locale parsing, aliases, likely subtags, and 37-script RTL directionality (`locale/`), RFC 9110 / RFC 4647 language negotiation (`locale/negotiate.blood`), 6-category CLDR v48 cardinal, ordinal, and range pluralization (`plural*.blood`), exact `decimal.Decimal` numbering-system formatting/parsing and all 166 active ISO 4217 currencies (`number/`), SI/IEC units (`units.blood`), proleptic Gregorian date/weekday/quarter/era/dayPeriod formatting and relative time (`datetime/`), CLDR list formatting (`list.blood`), `Intl.DisplayNames` (`display_names.blood`), POSIX helpers (`i18n.blood`), and their 8 dedicated test suites.

## Operating Rules
1. Query the live `blood 0.0.26` toolchain (`blood guide`, `blood map --sig`, `blood show`) before altering stdlib or `decimal` calls.
2. Preserve zero-allocation `*_into` writers, `std.i64.unsigned_abs` safety for `i64.MIN`, Blood Lexicon public naming (`options`, no stutter), and ASCII-only UTF-8 slice boundaries.
3. Verify zero dead-code/lexicon findings and full 0-import `wasm32-unknown-unknown` compatibility within the WASM size budget whenever modifying public APIs or lookup tables.
