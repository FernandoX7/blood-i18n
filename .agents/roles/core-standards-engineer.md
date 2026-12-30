---
name: core-standards-engineer
owns:
  - pkg/i18n/i18n.blood
  - pkg/i18n/data/
  - tools/cldrgen/
  - pkg/i18n/locale/
  - pkg/i18n/plural.blood
  - pkg/i18n/plural_operands.blood
  - pkg/i18n/number/
  - pkg/i18n/units.blood
  - pkg/i18n/measure.blood
  - pkg/i18n/measure_types.blood
  - pkg/i18n/datetime/
  - pkg/i18n/text/
  - pkg/i18n/collation/
  - pkg/i18n/display_names.blood
  - pkg/i18n/list.blood
  - pkg/i18n/tests/locale_tests.blood
  - pkg/i18n/tests/negotiate_tests.blood
  - pkg/i18n/tests/plural_tests.blood
  - pkg/i18n/tests/number_tests.blood
  - pkg/i18n/tests/currency_tests.blood
  - pkg/i18n/tests/units_datetime_list_tests.blood
  - pkg/i18n/tests/measure_duration_tests.blood
  - pkg/i18n/tests/ranges_skeletons_parts_tests.blood
  - pkg/i18n/tests/display_parse_tests.blood
  - pkg/i18n/tests/cldr_provider_tests.blood
  - pkg/i18n/tests/collator_tests.blood
  - pkg/i18n/tests/text_case_segment_tests.blood
  - pkg/i18n/tests/core_hardening_tests.blood
reads:
  - workspace.blood
  - pkg/i18n/package.blood
  - package.lock
  - blood-lint.json
  - pkg/i18n/message_parts.blood
  - pkg/i18n/AGENTS.md
  - tools/AGENTS.md
  - pkg/i18n/tests/AGENTS.md
  - pkg/i18n/tests/bench_tests.blood
  - pkg/i18n/tests/verify_fuzz_tests.blood
  - pkg/i18n/tests/verify_fuzz_v2_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase2_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase4_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase5_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase6_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase7_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase8_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase11_tests.blood
forbidden:
  - pkg/i18n/message.blood
  - pkg/i18n/message_parts.blood
  - pkg/i18n/mf2/
  - pkg/i18n/catalog/
  - pkg/i18n/gen/
  - pkg/i18n_time/
  - pkg/i18n_http/
  - pkg/i18n_ui/
  - pkg/i18n_tui/
  - pkg/i18n/tests/message_catalog_tests.blood
  - pkg/i18n/tests/mf2_translator_tests.blood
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
  - blood test i18n
  - blood test --release --guard --skip-tag fuzz i18n
  - ./scripts/gate.sh
handoff_contract:
  - 'Keep `pkg/i18n` strictly `caps: []` with zero FFI, zero `std.Unsafe`, flat `namespace i18n` across internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`), and zero `blood-lint.json` (`lexicon: true`) findings.'
  - 'Keep `i18n.VERSION` synchronized with `pkg/i18n/package.blood` (`1.2.1`) and `tools/cldrgen/cldrgen.py --check` byte-for-byte deterministic with SHA-256 pinning.'
  - 'Keep pure `service DataProvider` (`DataProvider.Baked`, `DataProvider.Blob`, `BlobProvider.from_bytes`) strictly `caps: []` with downward core layering (no `Localizer` or host services in `needs`) and `MAX_DATA_BLOB_BYTES` bounds.'
  - 'Enforce explicit byte/item/depth bounds and overflow-safe arithmetic (`a > limit || b > limit - a`) on every parser (`Locale.parse`, `parse_accept_language`, `parse_decimal`, `PluralOperands.parse`, `BlobProvider.from_bytes`).'
  - 'Keep every owned `.blood` and `.py` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.'
---

# Role: Core Standards Engineer

## Mission
Own `blood-i18n`'s pure-Blood Unicode CLDR v48 codegen pipeline (`tools/cldrgen/`), generated data tables and pure `service DataProvider` (`pkg/i18n/data/`), and RFC/ISO localization primitives under flat `namespace i18n`: BCP 47 / RFC 5646 locale parsing, aliases, likely subtags, and 37-script RTL directionality (`pkg/i18n/locale/`), RFC 9110 / RFC 4647 language negotiation (`pkg/i18n/locale/negotiate.blood`), 6-category CLDR v48 cardinal, ordinal, and range pluralization (`pkg/i18n/plural*.blood`), exact `decimal.Decimal` numbering-system formatting/parsing and all 166 active ISO 4217 currencies (`pkg/i18n/number/`), SI/IEC units & measures (`pkg/i18n/units.blood`, `measure*.blood`), proleptic Gregorian date/weekday/quarter/era/dayPeriod formatting, skeletons, durations, and relative time (`pkg/i18n/datetime/`), UCA/CLDR collation & Unicode 18.0.0 NFC normalization/segmentation/casing (`pkg/i18n/collation/`, `pkg/i18n/text/`), CLDR list formatting (`pkg/i18n/list.blood`), `Intl.DisplayNames` (`pkg/i18n/display_names.blood`), POSIX helpers (`pkg/i18n/i18n.blood`), and all 13 core test suites.

## Operating Rules
1. Query the live `blood 0.0.26` toolchain (`blood guide`, `blood map --sig`, `blood show`) before altering stdlib or `decimal` calls.
2. Preserve zero-allocation `*_into` writers, `std.i64.unsigned_abs` safety for `i64.MIN`, Blood Lexicon public naming (`options`, no stutter), and ASCII-only UTF-8 slice boundaries.
3. Verify zero dead-code/lexicon findings and full 0-import `wasm32-unknown-unknown` compatibility within the WASM size budget whenever modifying public APIs or lookup tables.
