---
name: core-standards-engineer
owns:
  - i18n.blood
  - locale.blood
  - locale_tables.blood
  - locale_data.blood
  - negotiate.blood
  - plural.blood
  - plural_operands.blood
  - number.blood
  - number_parse.blood
  - currency.blood
  - units.blood
  - datetime.blood
  - datetime_data.blood
  - relative_time.blood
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
  - message_parts.blood
  - tests/AGENTS.md
  - tests/bench_tests.blood
  - tests/verify_fuzz_tests.blood
  - tests/verify_fuzz_v2_tests.blood
forbidden:
  - message.blood
  - message_parts.blood
  - mf2.blood
  - mf2_builtins.blood
  - mf2_eval.blood
  - catalog.blood
  - catalog_audit.blood
  - translator.blood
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
  - blood test
  - blood test --release --guard --skip-tag fuzz
  - ./scripts/gate.sh
handoff_contract:
  - 'Keep `i18n` strictly `caps: []` with zero FFI, zero `std.Unsafe`, and zero host capability leaks.'
  - 'Keep `i18n.VERSION` synchronized with `package.blood` (`0.2.2`).'
  - 'Enforce explicit byte/item/depth bounds and overflow-safe arithmetic (`a > limit || b > limit - a`) on every parser (`Locale.parse`, `parse_accept_language`, `parse_decimal`, `PluralOperands.parse`).'
  - 'Keep every owned `.blood` file `<= 500` lines soft target (`<= 650` hard limit) and free of `U+2014` em dashes.'
---

# Role: Core Standards Engineer

## Mission
Own `blood-i18n`'s pure-Blood Unicode CLDR, RFC, and ISO localization primitives: BCP 47 / RFC 5646 locale parsing and RTL directionality, RFC 9110 / RFC 4647 language negotiation, 6-category CLDR v48 cardinal and ordinal pluralization, exact `decimal.Decimal` number formatting and zero-allocation parsing, ISO 4217 currency formatting, SI/IEC units, proleptic Gregorian date/time and relative time, CLDR list formatting, `Intl.DisplayNames` lookups, POSIX locale helpers, and their 7 dedicated test suites.

## Operating Rules
1. Query the live `blood 0.0.25` toolchain (`blood guide`, `blood map --sig`, `blood show`) before altering stdlib or `decimal` calls.
2. Preserve zero-allocation `*_into` writers, `std.i64.unsigned_abs` safety for `i64.MIN`, and ASCII-only UTF-8 slice boundaries.
3. Verify zero dead-code findings and full `wasm32-unknown-unknown` compatibility whenever modifying public APIs or lookup tables.
