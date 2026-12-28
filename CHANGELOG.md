# Changelog

All notable changes to `blood-i18n` are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- **Official Blood Lexicon opt-in (`blood-lint.json`):** Added root `blood-lint.json` with `{"lexicon": true}`, enforced in `scripts/check-arch.py`, `scripts/gate.sh` (`blood lint --json` zero-findings check), and `.githooks/pre-commit`.
- **CLDR v48 `MonthForm` (`Format` vs `Standalone`):** Added `MonthForm` (`Format`, `Standalone`) and `month_name_with(locale, month, short, form)` (`datetime/datetime.blood`, `datetime/datetime_data.blood`), providing nominative/standalone month names for Polish (`styczeń`), Russian (`январь`, plus short standalone `март`/`май`/`июнь`/`июль`), Ukrainian (`січень`), Czech (`leden`), Finnish (`tammikuu`), Vietnamese (`Tháng 1`..`Tháng 12`), and German short standalone forms while keeping `format_date` on `MonthForm.Format` forms.
- **CLDR v48 Arabic, Hebrew, Persian, and Urdu Number Data (`locale/locale_data.blood`):** Added explicit `number_symbols` and `compact_tiers` for `ar` (including Maghreb/Lebanon `,`/`.` in `ar-MA`/`DZ`/`TN`/`LY`/`LB`/`MR` and `ar-SA`/`ar-SO` `٪`), `he`, `fa`, and `ur` (South Asian `ہزار` / `لاکھ` / `کروڑ` / `ارب` / `کھرب` scales).
- **Mechanical WASM Byte-Size Budget (`scripts/verify-wasm.sh`):** Added `WASM_MAX_BYTES` (`360,000` B) ceiling enforcement and baseline delta reporting alongside 0-import verification (`320,176` B on Blood `0.0.26`, `-2,649` B vs `0.0.25` baseline).
- `scripts/test-sensors.py` (`sensor_tests_arch.py`, `sensor_tests_harness.py`, `sensor_tests_ci.py`) permanent stdlib-only adversarial regression suite wired into `scripts/gate.sh` (and CI) plus `.githooks/pre-commit`, covering Blood `0.0.26` lexing/purity, subfolder layering, `blood-lint.json` lexicon opt-in, `WASM_MAX_BYTES`, fuzz/benchmark checks, staged `.blood`/`blood-lint.json` hooks, YAML 1.2 frontmatter differential parity against `ruby -ryaml`, vendor bans, stale claims (`0.0.20..25`, `blood daemon`, `std.bytes.Writer`), Markdown root-escape/badge links, and pure-Python vs AST CI workflow parity (including `ruby` hidden from `PATH`).
- `scripts/check-arch.py` deterministic architecture sensor enforcing pure-Blood `caps: []`, zero FFI/`std.Unsafe`, `blood-lint.json` (`lexicon: true`), recursive subfolder core-to-message layering, `WASM_MAX_BYTES`, `tests/bench_tests.blood` `--entry` lockstep, `@tag("fuzz")` tagging on VM tape fuzzers, DoS bounds constants, `html.Url.parse` validation, and `examples/` isolation.
- `docs/stale-claims.txt` retired-claim registry blocking regressions to vendor instruction files, deprecated CLIs, monolithic skills, superseded pre-`0.0.26` Blood toolchain versions, and removed Blood `0.0.26` items (`blood daemon`, `std.bytes.Writer`).

### Changed
- **Blood `0.0.26` Toolchain Upgrade:** Upgraded `package.blood`, `examples/package.blood`, `package.lock` (`decimal`, `html`, `verify` at `v0.0.26`), `scripts/verify-examples.sh`, `scripts/verify-wasm.sh`, `.github/workflows/ci.yml` (verified SHA-256), `CONTRIBUTING.md`, `SECURITY.md`, issue templates, and all 15 READMEs (`README.md` + `docs/i18n/README.<lang>.md`) with refreshed live Blood `0.0.26` `-O3` microbenchmark measurements (`8.80 ns` cardinal plurals, `9.05 ns` 6-form plurals); adopted `std.Option.cloned` in `locale/locale.blood`.
- **Blood `pkg/` Internal Subfolder Layout:** Folded 3+ related modules into internal subfolders (`locale/`, `number/`, `datetime/`, `mf2/`, `catalog/`) while keeping `namespace i18n` flat for callers (`blood guide style`).
- **Breaking / Semantic Adjustments (Pre-1.0):**
  - `month_name(locale, month, short)` now returns `MonthForm.Standalone` nominative month names (for calendar headers/pickers) instead of date-format genitive/partitive forms; use `month_name_with(locale, month, short, .Format)` when requesting date-inflected month names directly (`format_date` continues emitting `.Format` forms).
  - Renamed public parameter `opts` to `options` on `Translator.number`, `Translator.currency`, and `Translator.currency_minor` (`catalog/translator.blood`) for full Blood Lexicon compliance (`banned_knob_name`).
- **Complete AI Architecture Overhaul for Blood `0.0.26`:** Refreshed root `AGENTS.md`, all 6 nested `AGENTS.md` files, all 3 `.agents/roles/*.md` definitions (updated to subfolder ownership + `blood-lint.json`), and all 3 `.agents/skills/*/SKILL.md` playbooks for Blood `0.0.26` idioms, `lexicon: true`, and WASM size budgets.
- Modularized `scripts/check-harness.py` and `scripts/check-arch.py` into readable stdlib-only helper modules (`blood_lexer.py`, `yaml_frontmatter.py`, `yaml_flow.py`, `yaml_subset.py`, `ci_audit.py`, `markdown_links.py`) all comfortably under 400 lines, tightened the pure-Python CI workflow fallback for top-level flow `jobs: { ... }`, explicit `?` keys, multiline/block scalars, multi-doc rejection, and YAML anchor/alias/merge permission checks, and enforced zero Python bytecode artifacts (`sys.dont_write_bytecode = True`, `PYTHONDONTWRITEBYTECODE=1`, `python3 -B`, and `.gitignore`).
- Aligned remaining `unsafe` documentation references with live Blood `std.Unsafe` across `README.md`, all 14 localized `docs/i18n/README.<lang>.md` files, `SECURITY.md` (including `MAX_VARIANT_COUNT`), `CONTRIBUTING.md`, and `.github/ISSUE_TEMPLATE/feature_request.yml`.
- Migrated the AI harness to a 100% agent-agnostic structure: replaced vendor-specific `CLAUDE.md` and `GEMINI.md` with an ultra-lean root `AGENTS.md` (`<= 100` lines), 6 path-scoped nested `AGENTS.md` files (`.agents/`, `tests/`, `examples/`, `docs/`, `scripts/`, `.github/`), and 3 progressive `.agents/skills/` (`blood-ground-truth`, `cldr-mf2-standards`, `release-docs-verification`).
- Upgraded `scripts/check-harness.py`, `scripts/gate.sh`, `.githooks/pre-commit`, and `.agents/roles/` to mechanically enforce agent-agnostic paths, `AGENTS.md` line caps, YAML frontmatter (including multi-line block scalars), retired claims, and hardened CI workflow checks (job-level `timeout-minutes` scoping and block/flow/anchored write-permission bans).

## [0.2.2] - 2026-12-27

### Added
- `Translator.time`, `Translator.datetime`, and `Translator.endonym` convenience pass-throughs (`translator.blood`).
- Targeted MF2 and ICU1 regression tests for strict lowercase plural keys, `:compact` / `style=compact` tier-promoted compact plural operands, `:percent input=ratio` scaling before operand extraction, numeric selector audit parity, and ICU1 branch-body backslash brace escapes (`tests/mf2_translator_tests.blood`, `tests/message_catalog_tests.blood`).

### Fixed
- **Strict lowercase MF2 plural keys & audit parity (`mf2_eval.blood`):** Enforced exact-lowercase matching (`zero`, `one`, `two`, `few`, `many`, `other`) in `score_selector_key` and `extract_mf2_plural_specs` per LDML Part 9, aligned numeric selector function classification across runtime evaluation and `CatalogAudit`, and fixed unannotated `.input {$n}` plural selectors to fall through to `CatalogAudit` `MissingPluralBranch` detection.
- **MF2 `:compact`, `:percent input=ratio`, `:currency`, and `:bytes` plural operands (`number.blood`, `units.blood`, `mf2_builtins.blood`):** Shared exact single-pass compact tier-promotion logic for `PluralOperands.from_decimal_compact(scaled, exp_c)` (so French/Spanish/Italian/Portuguese `1,2 M` selects `many`), scaled `:percent input=ratio` by `100` before operand extraction (`0.01 -> 1% -> one`), and aligned `:currency` (ISO 4217 minor units + fraction-digit options) and `:bytes` (magnitude, tier promotion, and decimals) selector operands with formatted output.
- **Docs, SVG & CI hardening:** Clarified ICU1 branch-body `\{`/`\}` escape rules (`message.blood`), aligned `SECURITY.md` with `html.Url.parse` allowed schemes, polished all 15 READMEs (`Speichere`, `let cta = tr.html(...)`, decimal separator consistency, Dutch/German copy), renamed SVG gradient IDs to `bi-crimson` / `bi-surface`, made `scripts/check-harness.py` derive expected README tags dynamically from `package.blood`, and SHA-pinned GitHub Actions (`actions/checkout`, `actions/cache`) with `persist-credentials: false`, `timeout-minutes: 15`, and `curl` retries.

## [0.2.1] - 2026-12-27

### Added
- 5 runnable Blood `0.0.25` examples in `examples/` (`01_quickstart.blood`, `02_http_negotiation.blood`, `03_mf2_rich_text.blood`, `04_numbers_currency_dates.blood`, `05_json_catalog_audit.blood`) plus `scripts/verify-examples.sh` wired into `scripts/gate.sh` and CI.
- Showcase `README.md` and 14 native translations in `docs/i18n/` covering 15 languages (`en`, `es`, `zh-Hans`, `hi`, `fr`, `de`, `ja`, `pt-BR`, `nl`, `ko`, `pl`, `it`, `ru`, `tr`, `id`), highlighting production use in [Tiny Blood](https://tinyblood.com/).
- Geometric SVG emblem at `assets/blood-i18n-mark.svg`.
- Open-source community standards (`CONTRIBUTING.md`, `CHANGELOG.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`).
- Zero-overlap 3-role AI harness (`.agents/`), `CLAUDE.md`, `GEMINI.md`, `.githooks/`, and `scripts/check-harness.py`.

### Changed
- Aligned package version to `0.2.1` across `package.blood`, `i18n.blood`, `tests/locale_tests.blood`, `scripts/verify-wasm.sh`, and documentation.

## [0.2.0] - 2026-12-27

### Added
- **Unicode MessageFormat 2.0 (LDML Part 9):** Full `.input`, `.local`, and multi-selector `.match` engine (`mf2.blood`, `mf2_eval.blood`, `mf2_builtins.blood`) with `:number`, `:integer`, `:decimal`, `:percent`, `:currency`, `:bytes`, `:compact`, `:ordinal`, and `:string`.
- **Rich Markup & XSS-Safe HTML:** Framework-agnostic `MessagePart` (`Text`, `OpenTag`, `CloseTag`, `StandaloneTag`) and allowlisted `parts_to_html` with `html.Url.parse` URL hardening and `target="_blank"` `rel="noopener noreferrer"` enforcement.
- **Scoped `Translator` Handle:** Ergonomic `Translator` (`translator.blood`) binding `Locale` + `Catalog` across messages, rich parts, HTML, numbers, currencies, bytes, dates, relative times, lists, and display names.
- **RTL & CLDR v48 Parity:** `TextDirection` (`Ltr`/`Rtl`), `Locale.direction()`, `Locale.is_rtl()`, 6-category CLDR plurals (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) across 28+ languages, CLDR list patterns (`Conjunction`, `Disjunction`, `Unit`), and `RelativeStyle.Auto` (`yesterday`, `today`, `tomorrow`, `last week`, `next year`).
- **Locale-Aware Parsing & DisplayNames:** Zero-allocation `parse_decimal` (`number_parse.blood`) and `Intl.DisplayNames`-compatible `endonym`, `language_name`, `region_name`, and `currency_name`.
- **JSON Catalog & Completeness Auditing:** Bounded `std.json.Cursor` nested catalog loader (`Catalog.from_json`, `Catalog.merge_json`) and `CatalogAudit` with CLDR plural branch checking (`AuditIssueKind.MissingPluralBranch`).
- **Verification & WASM Gate:** 8 VM fuzz targets, `pkg/verify` property/differential/mutation proofs, `@budget(max_heap_allocs: 0)` guards, `blood bench` microbenchmarks, and mechanical 0-import `wasm32-unknown-unknown` verification.

## [0.1.0] - 2026-12-26

### Added
- Initial pure-Blood `caps: []` internationalization release with BCP 47 locale parsing, RFC 4647 `Accept-Language` negotiation, CLDR cardinal/ordinal plural rules, exact `decimal.Decimal` number and ISO 4217 currency formatting, unit formatting, civil dates, and ICU1 message formatting.
