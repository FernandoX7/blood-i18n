# Changelog

All notable changes to `blood-i18n` are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `scripts/test-sensors.py` (`sensor_tests_arch.py`, `sensor_tests_harness.py`, `sensor_tests_ci.py`) permanent stdlib-only adversarial regression suite wired into `scripts/gate.sh` (and CI) plus `.githooks/pre-commit`, covering Blood `0.0.25` lexing/purity, layering, fuzz/benchmark checks, staged `.blood` deletion hooks, YAML 1.2 frontmatter differential parity against `ruby -ryaml`, vendor bans, stale claims, Markdown root-escape/badge links, and pure-Python vs AST CI workflow parity (including `ruby` hidden from `PATH`).
- `scripts/check-arch.py` deterministic architecture sensor enforcing pure-Blood `caps: []`, zero FFI/`std.Unsafe`, core-to-message layering, `tests/bench_tests.blood` `--entry` lockstep, `@tag("fuzz")` tagging on VM tape fuzzers, DoS bounds constants, `html.Url.parse` validation, and `examples/` isolation.
- `docs/stale-claims.txt` retired-claim registry blocking regressions to vendor instruction files, deprecated CLIs, monolithic skills, and superseded pre-`0.0.25` Blood toolchain versions.

### Changed
- Modularized `scripts/check-harness.py` and `scripts/check-arch.py` into readable stdlib-only helper modules (`blood_lexer.py`, `yaml_frontmatter.py`, `yaml_flow.py`, `yaml_subset.py`, `ci_audit.py`, `markdown_links.py`) all comfortably under 400 lines, tightened the pure-Python CI workflow fallback for top-level flow `jobs: { ... }`, explicit `?` keys, multiline/block scalars, multi-doc rejection, and YAML anchor/alias/merge permission checks, and enforced zero Python bytecode artifacts (`sys.dont_write_bytecode = True`, `PYTHONDONTWRITEBYTECODE=1`, `python3 -B`, and `.gitignore`).
- Aligned remaining `unsafe` documentation references with live Blood `0.0.25` `std.Unsafe` across `README.md`, all 14 localized `docs/i18n/README.<lang>.md` files, `SECURITY.md` (including `MAX_VARIANT_COUNT`), `CONTRIBUTING.md`, and `.github/ISSUE_TEMPLATE/feature_request.yml`.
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
