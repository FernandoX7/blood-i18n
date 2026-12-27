# blood-i18n: AI-Native Engineering Guide

> **Live-Blood Ground-Truth Protocol:** Never guess Blood syntax, stdlib APIs, package names, or compiler flags. Always follow [.agents/skills/blood-i18n-contributor/SKILL.md](.agents/skills/blood-i18n-contributor/SKILL.md) and query the live compiler first (`blood --version`, `blood guide <topic>`, `blood map --sig 'std.<mod>.*'`, `blood show <symbol>`).

`blood-i18n` (`Package { name: "i18n", version: "0.2.1", caps: [], toolchain: "0.0.25" }`) is a zero-FFI, zero-`unsafe`, 100% pure-Blood internationalization and localization library targeting native macOS/Linux, the Blood VM, and 0-import `wasm32-unknown-unknown`.

## Architecture & Module Map

| File / Path | Responsibility |
|---|---|
| `i18n.blood` | Package constants (`VERSION = "0.2.1"`), bounds limits, `Error` enum, POSIX locale parsing (`parse_posix_locale`, `detect_locale_from_vars`, `detect_env_locale(env: std.sys.EnvMap)`). |
| `locale.blood` | BCP 47 / RFC 5646 `Locale` type (`language`, `script`, `r#region`, `variants`), `TextDirection` (`Ltr`/`Rtl`), `Locale.direction()`, `Locale.is_rtl()`, strict parser + canonicalizer, likely subtags, `to_bcp47`, `to_og_locale`, `to_url_slug`, `fallback_chain`. |
| `locale_tables.blood` | Grandfathered tag map, deprecated ISO 639 / ISO 3166 alias maps, Chinese implied script map, CLDR likely-subtag defaults, RTL script/language tables, and ASCII subtag validators. |
| `negotiate.blood` | Bounded RFC 9110 `Accept-Language` parser (`q` in exact `0..=1000` thousandths) and RFC 4647 `negotiate_lookup` / `negotiate_filter` with `;q=0` exclusions and script/region affinity. |
| `plural.blood`, `plural_operands.blood` | Unicode CLDR v48 cardinal and ordinal plural rules across all 6 categories (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) on exact `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) for 28+ languages (including Arabic, Hebrew, Welsh, Slovenian, Lithuanian) plus `required_plural_categories`. |
| `locale_data.blood` | CLDR `NumberSymbols`, `GroupingSpec` (Western `3,3` and Indian `3,2`), `PercentPlacement`, and compact-scale tier tables. |
| `number.blood`, `number_parse.blood` | Overflow-safe integer, scaled fixed-point, exact `decimal.Decimal`, percent, and compact formatters (`*_into` zero-alloc writers), plus zero-allocation locale-aware `parse_decimal`. |
| `currency.blood` | ISO 4217 `CurrencyCode` metadata (39 currencies across 0, 2, and 3 minor units), locale default currency lookup, exact money formatting (`decimal.Decimal` and minor units), `Standard` vs `Accounting` negative styles. |
| `units.blood` | Locale-aware byte sizes (`Decimal` SI and `Binary` IEC), `MP`, `px`, dimensions, `ms`, `dB`, `MP/s`, and generic unit formatting with `\u{00A0}` non-breaking space glue and zero-copy `std.text.into_bytes`. |
| `datetime.blood`, `datetime_data.blood`, `relative_time.blood` | Proleptic Gregorian civil date/time formatting built directly on `std.time.{Date,TimeOfDay,DateTime,Weekday}`, plus CLDR-pluralized relative time across `Second`, `Minute`, `Hour`, `Day`, `Week`, `Month`, `Year` with `RelativeStyle.Always` and `RelativeStyle.Auto` (`yesterday`/`today`/`tomorrow`/`last week`). |
| `list.blood` | CLDR `Conjunction`, `Disjunction`, and `Unit` list formatting (`ListType`). |
| `display_names.blood`, `display_names_data.blood` | `Intl.DisplayNames`-compatible `endonym`, `language_name`, `region_name`, and `currency_name`. |
| `message_parts.blood` | Framework-agnostic `MessagePart` (`Text`, `OpenTag`, `CloseTag`, `StandaloneTag`) and `TagAttr`, `parts_to_plain_text`, and XSS-safe allowlisted `parts_to_html` (validated via `html.Url.parse`). |
| `mf2.blood`, `mf2_eval.blood`, `mf2_builtins.blood` | Genuine Unicode MessageFormat 2.0 (LDML Part 9) parser, evaluator, `.input`/`.local`/`.match` multi-selector resolver, built-in formatters (`:number`, `:integer`, `:decimal`, `:percent`, `:currency`, `:bytes`, `:compact`, `:ordinal`, `:string`), and inline markup spans. |
| `message.blood` | Unified `format_message`, `format_message_parts`, `format_message_html`, `validate_template`, and `extract_placeholders` auto-dispatching MF2 while supporting upgraded ICU1 inline typed formatters (`{price, currency, USD}`, `{pct, number, percent}`, `{size, bytes}`). |
| `catalog.blood`, `catalog_audit.blood` | Multi-locale `Catalog` with script-safe fallback resolution and bounded nested-JSON loading (`Catalog.from_json`, `Catalog.merge_json` via `std.json.Cursor`), plus `CatalogAudit` verifying key completeness, extra keys, empty values, ICU1 & MF2 syntax, placeholder parity, untranslated values, and CLDR plural branch completeness (`AuditIssueKind.MissingPluralBranch`). |
| `translator.blood` | Ergonomic scoped `Translator` handle binding `Locale` + `Catalog` across messages, rich parts, HTML, numbers, currencies, bytes, dates, relative time, lists, display names, and decimal parsing. |
| `tests/*_tests.blood` | Unit suites, `pkg/verify` property/differential/mutation proofs, `@budget(max_heap_allocs: 0)` guards, 8 `@tag("fuzz")` VM fuzz targets, and 10 `blood bench` microbenchmarks (`tests/bench_tests.blood`). |
| `examples/` | Standalone `caps: [.Stdio]` package (`examples/package.blood`) with 5 runnable `blood 0.0.25` demonstrations (`01_quickstart.blood` .. `05_json_catalog_audit.blood`), verified in an isolated workspace by `scripts/verify-examples.sh`. |
| `.agents/`, `.githooks/` | Zero-overlap 3-role AI harness (`.agents/roles/`), contributor playbook (`.agents/skills/blood-i18n-contributor/SKILL.md`), and local pre-commit / commit-msg hooks (`git config core.hooksPath .githooks`). |
| `scripts/check-harness.py`, `scripts/verify-examples.sh`, `scripts/verify-wasm.sh`, `scripts/gate.sh` | Harness drift/ownership/hygiene/15-locale README parity gate, runnable examples check, mechanical 0-import `wasm32-unknown-unknown` verification, and the 8-stage release gate. |

## Non-Negotiable Invariants

1. **Zero Capabilities (`caps: []`), Zero FFI, Zero `unsafe`:** Never add host capability needs (`needs { std.sys.Env }`, `.Fs`, `.Clock`, etc.) or `ffi:` blocks to the library `package.blood`. Keep `i18n` directly consumable by `caps: []` external `.Git` packages and mechanically verified 0-import `wasm32-unknown-unknown` modules. Keep benchmarks inside `tests/bench_tests.blood` (`.Test` batch) and runnable stdio examples inside `examples/` (`examples/package.blood`) so external consumers never pull in `std.perf.Bencher` or host capabilities.
2. **Overflow & DoS Safety:** All untrusted parsers (`Locale.parse`, `parse_accept_language`, `parse_decimal`, `format_message`, `format_mf2`, `Catalog.from_json`, `PluralOperands.parse`) must enforce explicit length/item/branch/depth caps, overflow-safe bounds checks (`a > limit || b > limit - a`), and ASCII-only UTF-8 boundary slicing so hostile inputs never trap.
3. **Exact Decimal & Money Arithmetic:** Build all decimal formatting, parsing, and currency arithmetic on `decimal.Decimal` and `std.i64.unsigned_abs` with zero floating-point drift and `std.i64.MIN` safety.
4. **Modularity & Hygiene:** Keep every `.blood`, `.py`, `.sh`, and `.githooks/*` file `<= 500` lines soft target (`<= 650` lines hard limit), zero em dashes (`U+2014`), zero local home paths, zero private downstream repo links, and 0 `blood lint --dead` findings.

## Verification Commands

```sh
# Standard 8-stage verification gate (harness + hygiene, check, lint --dead, test, guard, manifest, examples, 0-import wasm32)
./scripts/gate.sh

# Harness drift, 3-role ownership, link/anchor & 15-locale README parity check
python3 scripts/check-harness.py

# Compile & run all 5 standalone examples in an isolated workspace
./scripts/verify-examples.sh

# Coverage-guided VM fuzzing (10 seconds across all 8 fuzz targets)
blood test --fuzz 10s --tag fuzz

# Native AddressSanitizer suite
blood test --asan --skip-tag fuzz

# Statistical microbenchmarks (-O3)
blood bench --samples 5
```
