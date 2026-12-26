# blood-i18n: AI-Native Engineering Guide

> **Live-Blood Ground-Truth Protocol:** Never guess Blood syntax, stdlib APIs, package names, or compiler flags. Always query the live compiler first (`blood --version`, `blood guide <topic>`, `blood map --sig 'std.<mod>.*'`, `blood show <symbol>`).

`blood-i18n` (`Package { name: "i18n", caps: [], toolchain: "0.0.23" }`) is a zero-FFI, zero-`unsafe`, 100% pure-Blood internationalization and localization library targeting native macOS/Linux, the Blood VM, and `wasm32-unknown-unknown`.

## Architecture & Module Map

| File | Responsibility |
|---|---|
| `i18n.blood` | Package constants, bounds limits, `Error` enum, POSIX locale parsing (`parse_posix_locale`, `detect_locale_from_vars`, `detect_env_locale(env: std.sys.EnvMap)`). |
| `locale.blood` | BCP 47 / RFC 5646 `Locale` type (`language`, `script`, `r#region`, `variants`), strict parser + canonicalizer, likely subtags, `to_bcp47`, `to_og_locale`, `to_url_slug`, `fallback_chain`. |
| `locale_tables.blood` | Grandfathered tag map, deprecated ISO 639 / ISO 3166 alias maps, Chinese implied script map, CLDR likely-subtag defaults. |
| `negotiate.blood` | Bounded RFC 9110 `Accept-Language` parser (`q` in exact `0..=1000` thousandths) and RFC 4647 `negotiate_lookup` / `negotiate_filter` with `;q=0` exclusions and script/region affinity. |
| `plural.blood` | Unicode CLDR cardinal and ordinal plural rules across 6 categories (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) on exact `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) for 23+ languages. |
| `locale_data.blood` | CLDR `NumberSymbols`, `GroupingSpec` (Western `3,3` and Indian `3,2`), `PercentPlacement`, and compact-scale tier tables. |
| `number.blood` | Overflow-safe integer, scaled fixed-point, exact `decimal.Decimal`, percent, and compact number formatters, including zero-allocation `*_into` buffer writers. |
| `currency.blood` | ISO 4217 `CurrencyCode` metadata (0, 2, and 3 minor-unit currencies), locale default currency lookup, exact money formatting (`decimal.Decimal` and minor units), `Standard` vs `Accounting` negative styles. |
| `units.blood` | Locale-aware byte sizes (`Decimal` SI and `Binary` IEC), `MP`, `px`, dimensions, `ms`, `dB`, `MP/s`, and generic unit formatting with `\u{00A0}` non-breaking space glue. |
| `datetime.blood`, `datetime_data.blood` | Proleptic Gregorian civil date/time formatting built directly on `std.time.{Date,TimeOfDay,DateTime,Weekday}`, plus CLDR-pluralized relative time formatting. |
| `list.blood` | CLDR `Conjunction`, `Disjunction`, and `Unit` list formatting. |
| `message.blood` | MF2-inspired named interpolation, cardinal/ordinal plural and select branching, strict validator, placeholder extractor, and XSS-safe `format_message_html` returning sealed `html.Html`. |
| `catalog.blood` | Multi-locale `Catalog` with fallback resolution and `CatalogAudit` verifying key completeness, extra keys, empty strings, template syntax, placeholder parity, and optional untranslated values. |
| `tests/*_tests.blood` | Unit suites, `pkg/verify` property/differential/mutation proofs, `@budget(max_heap_allocs: 0)` guards, `@tag("fuzz")` VM fuzz targets, and `blood bench` microbenchmarks (`tests/bench_tests.blood`). |

## Non-Negotiable Invariants

1. **Zero Capabilities (`caps: []`), Zero FFI, Zero `unsafe`:** Never add host capability needs (`needs { std.sys.Env }`, `.Fs`, `.Clock`, etc.) to the library root. Keep `i18n` directly consumable by `caps: []` external `.Git` packages and 0-import `wasm32-unknown-unknown` modules. Keep benchmarks inside `tests/bench_tests.blood` (`.Test` batch) so external consumers never pull in `std.perf.Bencher`.
2. **Overflow & DoS Safety:** All untrusted parsers (`Locale.parse`, `parse_accept_language`, `format_message`, `PluralOperands.parse`) must enforce explicit length/item/branch/depth caps, overflow-safe bounds checks (`a > limit || b > limit - a`), and ASCII-only UTF-8 boundary slicing so hostile inputs never trap.
3. **Exact Decimal & Money Arithmetic:** Build all decimal and currency formatting on `decimal.Decimal` and `std.i64.unsigned_abs` with zero floating-point drift and `std.i64.MIN` safety.
4. **Modularity & Hygiene:** Keep every `.blood` and `.sh` file `<= 500` lines soft target (`<= 650` lines hard limit), zero em dashes (`U+2014`), zero local home paths, and 0 `blood lint --dead` findings.

## Verification Commands

```sh
# Standard verification gate (line limits, hygiene, check, lint --dead, test, release --guard)
./scripts/gate.sh

# Coverage-guided VM fuzzing (10 seconds across all 4 fuzz targets)
blood test --fuzz 10s --tag fuzz

# Statistical microbenchmarks (-O3)
blood bench --samples 5
```
