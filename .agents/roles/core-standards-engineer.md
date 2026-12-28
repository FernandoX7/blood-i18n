---
name: core-standards-engineer
owns:
  - i18n.blood
  - locale/
  - plural.blood
  - plural_operands.blood
  - number/
  - units.blood
  - datetime/
  - display_names.blood
  - display_names_data.blood
  - list.blood
  - tests/locale_tests.blood
  - tests/negotiate_tests.blood
  - tests/plural_tests.blood
  - tests/number_tests.blood
  - tests/currency_tests.blood
  - tests/units_datetime_list_tests.blood
  - tests/display_parse_tests.blood
reads:
  - package.blood
  - package.lock
  - blood-lint.json
  - message_parts.blood
  - tests/AGENTS.md
  - tests/bench_tests.blood
  - tests/verify_fuzz_tests.blood
  - tests/verify_fuzz_v2_tests.blood
forbidden:
  - message.blood
  - message_parts.blood
  - mf2/
  - catalog/
  - tests/message_catalog_tests.blood
  - tests/mf2_translator_tests.blood
  - README.md
  - docs/
  - scripts/
  - examples/
required_skills:
  - blood-ground-truth
  - cldr-mf2-standards
gate_commands:
  - python3 -B scripts/check-arch.py
  - blood check
  - blood lint --json
  - blood test
  - blood test --release --guard --skip-tag fuzz
  - ./scripts/gate.sh
handoff_contract:
  - 'Keep `i18n` strictly `caps: []` with zero FFI, zero `std.Unsafe`, flat `namespace i18n` across internal subfolders (`locale/`, `number/`, `datetime/`), and zero `blood-lint.json` (`lexicon: true`) findings.'
  - 'Keep `i18n.VERSION` synchronized with `package.blood` (`0.2.2`).'
  - 'Enforce explicit byte/item/depth bounds and overflow-safe arithmetic (`a > limit || b > limit - a`) on every parser (`Locale.parse`, `parse_accept_language`, `parse_decimal`, `PluralOperands.parse`).'
  - 'Keep every owned `.blood` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.'
---

# Role: Core Standards Engineer

## Mission
Own `blood-i18n`'s pure-Blood Unicode CLDR, RFC, and ISO localization primitives under flat `namespace i18n`: BCP 47 / RFC 5646 locale parsing and RTL directionality (`locale/`), RFC 9110 / RFC 4647 language negotiation (`locale/negotiate.blood`), 6-category CLDR v48 cardinal and ordinal pluralization (`plural*.blood`), exact `decimal.Decimal` number formatting, zero-allocation parsing, and ISO 4217 currencies (`number/`), SI/IEC units (`units.blood`), proleptic Gregorian date/time with `MonthForm` (`Format` vs `Standalone`) and relative time (`datetime/`), CLDR list formatting (`list.blood`), `Intl.DisplayNames` lookups (`display_names*.blood`), POSIX helpers (`i18n.blood`), and their 7 dedicated test suites.

## Operating Rules
1. Query the live `blood 0.0.26` toolchain (`blood guide`, `blood map --sig`, `blood show`) before altering stdlib or `decimal` calls.
2. Preserve zero-allocation `*_into` writers, `std.i64.unsigned_abs` safety for `i64.MIN`, Blood Lexicon public naming (`options`, no stutter), and ASCII-only UTF-8 slice boundaries.
3. Verify zero dead-code/lexicon findings and full 0-import `wasm32-unknown-unknown` compatibility within the WASM size budget whenever modifying public APIs or lookup tables.
