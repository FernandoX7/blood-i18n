# Changelog

All notable changes to `blood-i18n` are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [1.3.1] - 2026-12-30

Strictly **100% SemVer patch release** with zero API additions and zero breaking changes across all 5 workspace members (`i18n`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) on **Blood `0.0.28`**.

### Security
- **CodeQL URL-Host Sanitization Hardening (`scripts/markdown_links.py`, `scripts/sensor_tests_harness.py`):**
  - Resolved GitHub CodeQL code-scanning alert #2 (`py/incomplete-url-substring-sanitization`, CWE-20) in `scripts/markdown_links.py` by replacing raw domain substring matching (`"img.shields.io" in block` and `"https://tinyblood.com/" not in text`) with strict `urllib.parse.urlparse` scheme/hostname/path validation (`_parsed_http_url`, `_has_shields_badge`, `_has_doc_guide_href`, `_has_tinyblood_link`) and linear-time HTML attribute regexes.
  - Added adversarial URL-host spoofing regression tests (`test_url_host_sanitization_rejects_spoofed_substrings` covering spoofed paths, prefix/suffix domains, userinfo `@` host tricks, non-HTTP(S) schemes, malformed IPv6 URLs, and `data-*` attribute collisions), expanding `scripts/test-sensors.py` to `35/35` passing tests.

### Changed
- **Patch Release `v1.3.1`, AI Harness & 15-Language Documentation Parity:** Synchronized `version: "1.3.1"` across all 5 workspace `pkg/*/package.blood` manifests, `examples/package.blood`, `VERSION` constants, version assertions in tests, `scripts/verify-{codegen,wasm}.sh`, `scripts/AGENTS.md`, AI harness (`AGENTS.md`, `.agents/`), `.github/ISSUE_TEMPLATE/bug_report.yml`, `SECURITY.md`, `docs/{GUIDE,ARCHITECTURE,CONFORMANCE,ROADMAP}.md`, `README.md`, and all 14 `docs/i18n/README.<lang>.md` translations.

## [1.3.0] - 2026-12-30

Strictly **100% SemVer backward-compatible with `v1.0.0`--`v1.2.1`** on **Blood `0.0.28`**: zero breaking changes to any exported API or `service` required operation across all 5 workspace members (`i18n`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`).

### Added
- **Blood `0.0.28` `service` Operation Trailing Defaults & Mirror Ergonomics (`pkg/i18n/{catalog,data}/`, `pkg/i18n_{ui,tui,time}/`):**
  - Added closed trailing default parameter values to `service i18n.Localizer` (12 ops: `t`, `t_or_key`, `html`, `parts`, `number`, `currency`, `currency_minor`, `date`, `time`, `datetime`, `relative`, `list`), 5 `needs { Localizer }` helpers (`localizer_measure`, `localizer_duration`, `localizer_number_range`, `localizer_currency_range`, `localizer_collator`), 17 mirror `Translator` methods, and `service i18n.DataProvider` (7 ops: `likely_subtags`, `month_name`, `weekday_name`, `quarter_name`, `era_name`, `unit_pattern`, `unit_per_pattern`), covered by unit tests across all 7 `Localizer` layers and both `DataProvider.{Baked,Blob}`.
  - Added default `args: [i18n.ArgEntry] = []` on `i18n.ui.render_message`, `i18n.tui.localizer_ansi`, `i18n.tui.render_localizer`, and `i18n.time.format_mf2_zoned`, and showcased shorthand defaults in `examples/06_localizer_service_pseudo.blood`.
- **Hardened Localized `ui.Alert` Builders (`pkg/i18n_ui/layout.blood`, `examples/12_ui_tui_rich_text.blood`):**
  - Added pure `caps: []` `i18n.ui.localized_alert` and `i18n.ui.localizer_alert` builders constructing native `ui.Alert` dialogs guaranteed to satisfy every `ui.Window.show_alert` invariant via a total byte-scan `ensures` contract (`alert_text_valid`): optional `args: [i18n.ArgEntry] = []` interpolation, NUL byte stripping, UTF-8 scalar-boundary truncation (`<= 4096` B for `title`/`message`, `<= 256` B for `confirm`/`cancel`), non-empty `"Alert"` / `"OK"` fallbacks, empty `message_key` short-circuiting, `.None` on empty `cancel`, full unit tests, and a 35th `@tag("fuzz")` VM tape fuzzer.

### Performance & WASM Size Efficiency
- **Full `std.text` Unicode 18.0.0 UAX #15 Consolidation (`pkg/i18n/{text,collation,data}/`, `tools/cldrgen/`):**
  - Consolidated collation NFD (`collation/uca_nfd.blood`), collation/casing combining classes (`collation/uca_eval.blood`, `text/case_map.blood`), and NFC normalization (`text/normalize.blood`) directly onto Blood `0.0.28` `std.text.{combining_class, compose, decompose, mark_kind}` and `std.bytes.Bytes.push_scalar`, eliminating **`30,069` B** of duplicated UAX #15 tables (`UNICODE_NFD_KEYS`/`UNICODE_NFD_VALS` `22,836` B, `UNICODE_CCC_TBL` `1,123` B, and deleting `pkg/i18n/data/unicode_nfc.blood` `6,110` B + `tools/cldrgen/emit_blood_nfc.py`; `12` generated Blood modules in `cldr-lock.json`, `57` `CORE_MODULES`).
  - Sped up **`bench_normalize_nfc_into`** from `3,008.3 ns` to **`900.3 ns` (`3.34x` faster)** alongside Blood `0.0.28` `-O3` gains (`bench_parse_decimal_de` `39.45 -> 27.56 ns` [`1.43x`], `bench_parse_decimal_arab` `46.53 -> 36.58 ns` [`1.27x`], `bench_locale_parse` `127.5 -> 111.5 ns`, `bench_collator_ascii_simd` `10.97 ns`, `bench_plural_arabic_slovenian` `12.65 ns`, `bench_plural_cardinal` `14.44 ns`; peak RSS `2.5-3.1 MiB` across all 31 benchmarks).
  - Shrunk 0-import `wasm32-unknown-unknown` binaries to **`73,188` B** macOS (`-3,073` B vs `v1.2.1`) / **`75,669` B** Ubuntu CI (`14,331` B headroom vs `90,000` B) minimal core, and **`333,313` B** macOS (`-4,877` B vs `v1.2.1`, `26,687` B headroom) / **`342,277` B** Ubuntu CI (`-5,590` B vs `v1.2.1`, **`17,723` B headroom** vs `360,000` B) full interactive probe (`0` host imports).
  - Preserved `100.0%` conformance across all `20,171/20,171` full upstream + `1,452/1,452` embedded Unicode 18.0.0 `NormalizationTest.txt` rows, all `1,112,064` Unicode 18.0.0 scalars, `461/461` MF2 WG `LDML48.2`, `120/120` `SpecialCasing.txt`, and `3,000+3,000` (`434,107` full) UCA `CollationTest`.

### Changed
- **Blood `0.0.28` Toolchain Bootstrap, `Grant.source` & Hardened Sensors (`workspace.blood`, `examples/package.blood`, `scripts/`):**
  - Upgraded toolchain pins and verified Linux `x86_64` SHA-256 (`6722f48e...`) to Blood `0.0.28` across `workspace.blood`, `examples/package.blood`, `package.lock`, `scripts/verify-*.sh`, and `.github/workflows/{ci,release}.yml`; migrated all root `Grant` entries to required `source: .Blood`.
  - Renamed private `priv struct Mf2ParseErr` -> `priv struct Mf2ParseError` in `pkg/i18n/mf2/` for Blood `0.0.28` `#12433` `banned_knob_name` (`blood lint --json` `count: 0`).
  - Hardened `scripts/arch_workspace.py` (`Grant.source` validation), `scripts/check-arch.py` (`blood-lint.json` forbids `allow`/`affine`/`blood_repo`), `docs/stale-claims.txt` (pre-`0.0.28` pins, retired symbols, and deleted `unicode_nfc.blood`/`emit_blood_nfc.py`), and `scripts/test-sensors.py` (`34/34` adversarial sensor tests).
- **Marathon Verification, Documentation & 15-Language README Parity (`v1.3.0`):**
  - Verified `8/8` `./scripts/gate.sh`, `229/229` dev tests, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)` guards, `35/35` 10s VM fuzz targets (`837,930` cases, `0` traps), `752/752` `pub` items + `708/708` `pub` fields/variants/ops (`scripts/arch_docs.py`), `0` `lexicon: true` & `--dead` findings, `12/12` examples + `core`/`full`/`subset` `.bdat` E2E, golden codegen E2E, and `31` live Blood `0.0.28` `-O3` benchmarks.
  - Updated `docs/GUIDE.md` (`Grant.source`, shorthand defaults, `localized_alert`/`localizer_alert`, `--wasm-stack-size`, `wasm32` trap retirement, `http` `tls.Tls`/`tls.awslc` & `DotfilePolicy.WellKnown`), `docs/{ARCHITECTURE,CONFORMANCE,ROADMAP}.md`, `SECURITY.md`, `CONTRIBUTING.md`, AI harness (`AGENTS.md` + `.agents/`), and all 15 language READMEs (`README.md` + 14 `docs/i18n/README.<lang>.md`).

## [1.2.1] - 2026-12-30

Strictly **100% SemVer patch release** with zero API additions and zero breaking changes across all 5 workspace members (`i18n`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`).

### Changed
- **README & 15-Language Documentation Parity (`README.md`, `docs/i18n/README.<lang>.md`):** Added a scannable "Why `blood-i18n`?" differentiator table, synced all 14 localized READMEs in idiomatic native prose (fixing broken nested-parenthesis WASM wording, missing Unicode 18.0.0 NFC coverage, stale `v1.0.0` roadmap prose, and benchmark workload labels), documented both macOS (`76,261` B core / `338,190` B full) and Ubuntu CI (`78,699` B core / `347,867` B full) 0-import WASM sizes, and refreshed all 31 live `-O3` benchmark measurements (`blood bench --samples 10`).
- **Technical Docs Clarity & Accuracy (`docs/{GUIDE,ARCHITECTURE,CONFORMANCE,ROADMAP}.md`, `SECURITY.md`, `CONTRIBUTING.md`):** Added copy-pasteable `curl` + `sha256sum -c` instructions for prebuilt GitHub Release `.bdat` packs (`cldr48-core.bdat`, `cldr48-full.bdat`, `SHA256SUMS.txt`), synchronized Section 6 heading with TOC in `docs/GUIDE.md`, updated `docs/ARCHITECTURE.md` module diagrams to list all split `number/`/`datetime/`/`gen/` files, aligned `allowlisted_html_tag` aliases (`u`/`underline`, `del`/`s`/`strike`) and internal `MAX_XLIFF_ATTRS = 32` wording in `SECURITY.md`, and polished example/benchmark comments.
- **AI Harness Zero-Drift & CI Release-Sync Sensor (`AGENTS.md`, `.agents/`, `scripts/ci_audit.py`, `scripts/sensor_tests_ci.py`):** Synced all 13 `AGENTS.md` files, 4 `.agents/roles/` specs (13 core test suites, 8 message test suites, `verify_fuzz_phase11_tests.blood`), and 4 `.agents/skills/` playbooks to exact `v1.2.1` counts and workflows, and extended `scripts/ci_audit.py` + `scripts/sensor_tests_ci.py` to mechanically verify `.github/workflows/release.yml` `BLOOD_VERSION`, `BLOOD_LINUX_X86_64_SHA256`, `sha256sum -c -`, and `cldrgen.py --check` sync against `ci.yml` and `workspace.blood`.

## [1.2.0] - 2026-12-29

Strictly **100% SemVer backward-compatible with `v1.0.0` and `v1.1.0`**: zero breaking changes to any exported API or `service` required operation across all 5 workspace members (`i18n`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`).

### Added
- **Pure-Blood Unicode 18.0.0 NFC Normalization (`pkg/i18n/text/normalize.blood`, `pkg/i18n/data/unicode_nfc.blood`):**
  - Added tree-shakeable, SHA-256-pinned Unicode 18.0.0 NFC tables (`6,110` B total data with algorithmic Hangul `U+AC00..=U+D7A3`, verified byte-for-byte via `tools/cldrgen/cldrgen.py --check`) and additive `caps: []` APIs: `is_nfc`, `normalize_nfc`, and `normalize_nfc_into` with zero-allocation ASCII / `< U+0300` fast paths (`@budget(max_heap_allocs: 0, max_buffer_copies: 0)`), 64-scalar stack sort + spill, `ensures` contracts, and 100% `///` docs (`750/750` pub items + `708/708` pub fields/variants/ops).
  - Embedded stratified official Unicode 18.0.0 `NormalizationTest.txt` NFC vectors in `pkg/i18n/tests/conformance_text_tests.blood` (`1,452/1,452` rows / `7,260` strings in `blood test`, `20,171/20,171` full upstream verified), added a 34th `@tag("fuzz")` VM tape fuzzer proving NFC idempotence & combining-flood safety, and added `bench_normalize_nfc_into` (31 total `-O3` microbenchmarks).
- **100.0% (`461/461`) Official Unicode MessageFormat 2.0 WG Conformance (`pkg/i18n/mf2/`, `tools/conformancegen/`):**
  - Wired NFC canonicalization into MF2 variable identifiers, duplicate declaration/variant detection, and `:string` selector keys/operands guarded by `!is_nfc(s)` (zero overhead on ASCII and already-NFC templates), enabling all 11 previously excluded NFC WG cases (`syntax.json` `[108..113]` and `functions/string.json` `[4..8]`, `MF2_WG_NFC_EXCLUDED = 0` -> **`461/461` = `100.0%`** official MF2 WG `LDML48.2` conformance, `0` exclusions).
- **Deterministic `.bdat` Release Automation & Full-World Pack Verification (`.github/workflows/release.yml`, `scripts/verify-examples.sh`):**
  - Added tag-triggered `.github/workflows/release.yml` (strictly `on.push.tags: ["v*"]`, scoped `permissions: contents: write`, 40-char SHA pins, `persist-credentials: false`, audited by `scripts/ci_audit.py` + `scripts/sensor_tests_ci.py`) that verifies `cldrgen.py --check`, builds deterministic `cldr48-core.bdat`, `cldr48-full.bdat`, and `SHA256SUMS.txt` verified against `tools/cldrgen/cldr-lock.json`, smoke-tests both packs via `BlobProvider.from_bytes`, and uploads them to the GitHub Release.
  - Extended `scripts/verify-examples.sh` with full-world 12-locale `cldr48-full.bdat` verification (`sw`, `am`, `is`, `eu`, `ga`, `af`, `ka`, `km`, `lo`, `mn`, `ne`, `si`) and 6-locale `--locales en,es,fr,de,ja,ar` custom subset pack verification alongside the existing 12 examples, `docs/GUIDE.md` CLI/cookbook check, and 37-locale `cldr48-core.bdat` differential check.

### Performance & WASM Size Efficiency
- **2x-6.7x Hot-Path Speed Recovery With Zero Regressions (`tools/cldrgen/`, `pkg/i18n/`):**
  - Added mechanically generated O(1) fast paths for the hottest cardinal/ordinal plural rules and top core `number_symbols` / `default_ns` locales while preserving `cldr_plural_eval_vm` for all 224 cardinal + 108 ordinal locales.
  - Upgraded `CLDR_MW_RECS` (months/weekdays) to O(1) `std.u64.popcount`-indexed 18-bit packed records, `CLDR_DP_TBL` to 7-byte direct AM/PM rows, `CLDR_UNIT_{S,N,L}_RECS` to O(1) 48-bit `popcount` bitmask lookup, and eliminated intermediate `str` allocations in `measure.blood` / `duration.blood` via stack-buffer BPE decoding.
  - Measured on Blood `0.0.26` (`blood bench --samples 10`, `-O3`, `0` regressions via `blood bench --compare`): `bench_collator_ascii_simd` `10.22 ns`, `bench_plural_arabic_slovenian` `11.65 ns` (6.7x faster vs `v1.1.0`), `bench_plural_cardinal` `14.17 ns` (6.5x faster), `bench_data_provider_baked` `29.24 ns` (2.1x faster), `bench_format_number_indian` `33.12 ns` (2.2x faster), `bench_format_currency_decimal` `37.85 ns` (2.3x faster), `bench_parse_decimal_de` `39.46 ns` (2.0x faster), `bench_parse_decimal_arab` `47.39 ns` (1.7x faster), `bench_compiled_message_plural_html` `83.08 ns` (1.5x faster), `bench_format_duration_into` `125.9 ns` (3.5x faster), `bench_format_date_skeleton_into` `135.9 ns`, `bench_format_measure_into` `151.6 ns` (2.1x faster), and `bench_compiled_mf2_match_markup` `165.2 ns` (1.6x faster).
- **WASM Compaction Absorbing Full Unicode 18.0.0 NFC (`./scripts/verify-wasm.sh`):**
  - Replaced heavy stdlib pulls (`std.text.Builder`, `std.text.ascii_lower_str`, `std.json.Bad.format()`), consolidated `locale.blood` error paths, packed `CLDR_DISP_REGIONS`/`CLDR_GF_RECS` to 4-byte records, and packed date/unit tables -- shrinking minimal core-only 0-import `wasm32-unknown-unknown` to **`76,261` B** (`-4,445` B smaller than `v1.1.0` `80,706` B) while keeping the full interactive 0-import probe (including full Unicode 18.0.0 NFC!) at **`338,190` B** macOS (`<= 360,000` B budget).

### Changed
- **Verification & Documentation Parity (`v1.2.0`):** Verified `225/225` dev tests, `191/191` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)` guards, `34/34` 10s VM fuzz targets (`853,303` cases, `0` traps), `0` `lexicon: true` & `--dead` findings, `750/750` `pub` items + `708/708` `pub` fields/variants/ops (`scripts/arch_docs.py`), and `32/32` batched sensor tests; synced all 5 workspace packages, manifests, `VERSION` constants, harness, `docs/{ARCHITECTURE,CONFORMANCE,GUIDE,ROADMAP}.md`, `SECURITY.md`, `README.md`, and all 14 `docs/i18n/README.<lang>.md` files to `v1.2.0`.

## [1.1.0] - 2026-12-29

Strictly **100% SemVer backward-compatible with `v1.0.0`**: zero breaking changes to any `v1.0.0` public API or `service` required operation across all 5 workspace members (`i18n`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`).

### Security
- **`i18n.gen` HTML XSS & Swiss Numeric Escaping (`pkg/i18n/gen/lower*.blood`, `analyze.blood`):**
  - Fixed `.List` HTML lowering emitting unescaped list items and Swiss (`de-CH`/`it-CH`) `'` apostrophe group separators emitting unescaped in generated `*_html` functions; all interpolated values now pass through `html.escape_text_into`.
  - Fixed derived helper name collisions and Blood keyword/reserved symbol collisions in `gen/analyze.blood` & `gen/naming.blood`.
- **`CompiledMessage.format_html_into` BiDi-Before-HTML-Escape (`pkg/i18n/mf2/compiled_eval.blood`):**
  - Fixed BiDi direction detection running after HTML entity escaping (which turned `&#x27;`/`&lt;` into false LTR ASCII strong characters); direction is now detected on raw text before escaping via shared `escape_html_bdi_into` / `escape_html_tail_into`.
- **TMS DoS Budget Hardening (`pkg/i18n/catalog/{catalog,catalog_xliff,catalog_po_lex}.blood`):**
  - Enforced combined entry+metadata memory budget in `Catalog.from_xliff`/`merge_xliff` (with overflow-safe `total > limit` / `x > limit || total > limit - x` guards), enforced `metadata_store` budgeting in `Catalog`, and capped Gettext `.po` `#` comment key lengths in `catalog_po_lex.blood`.
- **Companion Security Controls (`pkg/i18n_http/`, `pkg/i18n_tui/`, `pkg/i18n_ui/`):**
  - `i18n.http`: Blocked backslash open-redirect paths (`/de/\evil.com`, `/\de/docs`, `/de\evil.com`) in `detect_locale_from_parts`, and restricted `hreflang` URLs strictly to `http://`, `https://`, or safe path-relative `/` URLs (rejecting `mailto:`, `tel:`, `//`, `/\`, `javascript:`, `data:`).
  - `i18n.tui`: Downgraded blocked `{#link}` spans to `.Other` so rejected URLs emit zero hyperlink SGR styling and zero `theme.link` underlines, and delegated URL validation to `i18n.sanitize_href` after `std.text.term_hazard_at` checks.
  - `i18n.ui`: Delegated `safe_link_href` directly to core `i18n.sanitize_href`.

### Fixed
- **Compiled-vs-Interpreted MF2 Parity (`pkg/i18n/mf2/compiled*.blood`):** Closed parity gaps between `CompiledMessage` and interpreted MF2 across `:unit` width options, `:currency` `fractionDigits`, chained `.local` options & `:offset` (`add`/`subtract`), `{|literal|}` fallbacks, and dynamic `u:dir`.
- **Gettext `.po` & ARB Fidelity (`pkg/i18n/catalog/{catalog_po,catalog_types}.blood`):** Fixed non-plural `.match` templates corrupting PO export (`msgid_plural`), emitted full CLDR v48 `Plural-Forms` headers (including 4-form Slavic `ru`/`uk`/`cs`/`sk`/`sl`/`lt` and 3-form Romance `fr`/`es`/`it`/`pt`), and inferred placeholder types when ARB `@key` entries omit `"type"`.
- **Core Correctness Fixes (`pkg/i18n/`):**
  - Replaced fixed 384-CE stack buffer in `uca_cmp_level2_backwards` (`collation/uca_keys.blood`) with O(1)-stack chunked backwards comparison so `fr-CA` / `-u-kb` never truncates >384-CE strings.
  - Eliminated 16-locale `format_time` vs `format_time_with_provider` divergence and wired CLDR `time_separator` (`fi` `15.05`).
  - Sorted `Locale.variants` alphabetically per BCP 47 canonicalization (`locale/locale.blood`).
  - Upgraded `DateRangeSkeleton.MMMd` cross-year intervals to `.YMMMd` so year boundaries never collapse (`datetime/date_range.blood`).
  - Rejected mixed-script digit sequences in `parse_decimal` (`number/number_parse.blood`).
  - Aligned `BlobProvider` compact plural/rounding behavior with `BakedProvider` (`data/blob_lookup.blood`).
  - Fixed RTL `currency_layout` placement for `ar`/`he`/`fa`/`ur` (`number/currency.blood`), mixed-sign `.Digital` duration signs (`datetime/duration.blood`), and O(N^2) segmenter worst cases.
  - Fixed `i18n.tui` `rtl_text_options` alignment symmetry (`.End -> .Start` alongside `.Start -> .End`).
- **Documentation & Localized README Parity:** Fixed all 5 broken Blood/CLI snippets in `docs/GUIDE.md` and fixed the badge-row link injection bug (`GUIDE.md`/`ARCHITECTURE.md` misplaced inside the shields badge `<p>`) across all 14 `docs/i18n/README.<lang>.md` translations.

### Performance & WASM Headroom Recovery
- **Recovered +16 KB Full WASM & +5 KB Minimal Core WASM Headroom (`tools/cldrgen/`, `pkg/i18n/`):**
  - Implemented longest-first substring/overlap `StringPool`, per-string BPE+phrase `CompressedStringPool`, bytecode plural VM (`cldr_plural_eval_vm`), and stripped zero-padded keys, English-identical rows, and dead ASCII DUCET entries in `tools/cldrgen/`.
  - Deduplicated compiled HTML tag emission (`emit_compiled_open_tag_html`) and reduced `SecureMap` monomorphization bloat in `CompiledCatalog`.
  - Reduced macOS 0-import `wasm32-unknown-unknown` binary sizes to **`330,901` B** full (`-16,016` B vs `v1.0.0` `346,917` B / `360,000` B budget) and **`80,706` B** minimal core-only (`-5,282` B vs `v1.0.0` `85,988` B / `90,000` B budget), keeping Ubuntu `x86_64` CI comfortably below `345,000` B.
  - Eliminated 2x-3x redundant `Decimal` formatting in `number_range.blood` and 4x `Vec` cloning in `Locale.minimize`.

### Added
- **Additive `v1.1.0` Core Ergonomics & Deduplication (`pkg/i18n/`):**
  - Added core `negotiate_lookup_opt` / `negotiate_lookup_ranges_opt` (deleting ~114 lines of duplicated negotiation logic from `i18n.http`), `Locale.with_hour_cycle` (fixing `-u-` extension loss in `i18n.time`), and unified HTML helpers (`allowlisted_html_tag`, `sanitize_href`, `escape_html_bdi_into`, `escape_html_tail_into`).
  - Added 13 `Translator.*` convenience methods and 13 matching `needs { Localizer }` helpers (`localizer_*`) exposing `v0.5`/`v0.6` formatters (measures, durations, ranges, skeletons, parts, collation, casing, segmentation).
  - Added missing zero-alloc `*_into` writers (`format_fixed_into`, `format_percent_i64_into`, `format_compact_into`, `format_currency_minor_into`, `endonym_into`, `format_datetime_to_parts_with_provider`).
  - Added `i18n.gen` `DispatchMode.Localizer` codegen mode and broader direct lowering (`:compact`, `:bytes`, `:currency`, `:unit`, `:percent`, `:date`, `:time`, `:datetime`, `:list`).
  - Added `i18n.ui.StylePalette.dark()` plus backward-compatible defaulted `underline` / `strike` fields on `StylePalette`.
  - Expanded `requires`/`ensures` mathematical contracts across `catalog`, `gen`, `i18n.http`, `i18n.time`, and `i18n.ui`.
- **Expanded Fuzzing, Differential Verification, Sensors & CI (`scripts/`, `.github/`):**
  - Expanded `@tag("fuzz")` coverage to **33** targets across core + all 4 companion packages + `i18n.gen` + 16-section BDAT + >400-CE `Collator` (**712,400** cases in 10s VM fuzzing, `0` traps), **28** `@budget(max_heap_allocs: 0)` guards, **188/188** `--release --guard` / `--asan` / `--ubsan` passes, and **221/221** dev tests.
  - Added 37-locale `Baked`-vs-`Provider` & `Baked`-vs-`Blob(cldr48-core.bdat)` differential verification and `docs/GUIDE.md` CLI/cookbook compile-and-run checks in `scripts/verify-examples.sh`, plus hardened `scripts/verify-codegen.sh` (`emit_into: true`, `.List` XSS, Swiss HTML, `DispatchMode.Localizer`, collisions).
  - Added `scripts/arch_docs.py` mechanical 100% `///` docstring gate (`747/747` `pub` items + `708/708` `pub` fields/variants/ops) in Stage 3 of `scripts/gate.sh`, dual full+minimal WASM verification with strict CI Node.js execution and `$GITHUB_STEP_SUMMARY` reporting in `scripts/verify-wasm.sh`, 15-README structural/badge-row/`--ubsan` parity checks in `scripts/markdown_links.py`, 16x-faster batched Ruby YAML in `scripts/test-sensors.py` (`32/32` PASS in ~2s), and a parallel native `--asan` + `--ubsan` job in `.github/workflows/ci.yml`.

### Changed
- **Senior-Engineer Componentization:** Split all 11 library `.blood` files hugging 475-500 lines (`skeleton`, `number_range`, `number`, `datetime`, `blob`, `mf2_datetime_unit`, `localizer`, `catalog_po`, `lower`, `compiled_select`, `compiled_eval`) into focused modules `<= 420` lines, table-drove `relative_unit_word`, and drove `i18n.ui.parts_to_rich_doc` directly from `flatten_parts` (-88 lines).
- **Release `v1.1.0` Parity:** Bumped all 5 workspace packages, manifests, `VERSION` constants, `docs/ROADMAP.md`, `docs/CONFORMANCE.md`, `docs/ARCHITECTURE.md`, `SECURITY.md`, `README.md`, and all 14 `docs/i18n/README.<lang>.md` files to `v1.1.0` with fresh live `blood bench --samples 10` measurements.

## [1.0.0] - 2026-12-29

### Added
- **SemVer `1.0.0` Stable API Freeze & Contracts Across All 5 Workspace Members:**
  - Froze the public API across core `i18n` (`pkg/i18n`, `caps: []`), `i18n.gen`, `i18n.time` (`[.Fs]`), `i18n.http` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`), `i18n.ui` (`caps: []`), and `i18n.tui` (`[.Env]`) with zero `blood-lint.json` (`{"lexicon": true}`) findings and zero `blood lint --dead` findings.
  - Added mathematical `ensures` postconditions across `WordSegmenter.next`, `WordSegmenter.next_word_like`, `SentenceSegmenter.next`, `NumberOptions.fixed`, `currency_meta`, `GroupingSpec.western`, `GroupingSpec.indian`, `PluralOperands.from_i64`, `PluralOperands.from_u64`, `CollatorOptions.search`, `CollatorOptions.numeric`, `ZonedDateTime.utc`, and `i18n.ui.mirror_insets`.
  - Achieved **100% `///` docstring coverage** on every `pub` struct, enum, enum variant, struct field, constant, service, service operation, layer, and function across all 103 library `.blood` files (`705/705` `blood map --sig 'i18n.*' --docs`, `0` undocumented `pub` fields/variants/ops) with inline `blood` doc examples on primary entry points.
  - Locked the `html` dependency boundary decision: retained pure `caps: []` `Dep { name: "html", source: .Blood }` in core `pkg/i18n` (preserving unified `Localizer.html`/`html_into`, `Translator.html`, `parts_to_html`, and `i18n.gen` `*_html`), mechanically backed by zero-`html` core layering (`scripts/check-arch.py`) and verified zero-overhead LLVM LTO tree-shaking (`85,988` B minimal core-only 0-import `wasm32-unknown-unknown` binary vs `346,917` B full default probe).
- **Comprehensive Developer & Architecture Documentation Suite:**
  - Authored [docs/GUIDE.md](docs/GUIDE.md) (end-to-end cookbook covering installation, `service Localizer`, pseudolocalization, MF2 custom functions, numbers/currencies/units/dates/ranges, collation/casing/segmentation, `i18n.gen` + TMS, `i18n.http`/`i18n.time`/`i18n.ui`/`i18n.tui`, custom `.bdat` `DataProvider`, WASM tuning, and CI `CatalogAudit` SARIF).
  - Authored [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) (multi-package workspace capability isolation, `html` boundary rationale, downward module layering, `Copy` inline subtags & compiled flat IR, offline SHA-256 CLDR v48 / 16-section `BDAT` v1 pipeline, algebraic effect composition, and security architecture).
  - Finalized [docs/CONFORMANCE.md](docs/CONFORMANCE.md) (covering Unicode MF2 WG `LDML48.2`, CLDR `48.2.3`, Unicode 18.0.0 BiDi/Casing/UAX #29, UCA 17.0.0 Collation, BCP 47, RFC 9110/4647, TMS formats, and IANA TZif).
- **Hardening Marathon & Statistical Verification:**
  - Executed a 26-minute (`60s` per target) coverage-guided VM fuzz marathon (`blood test --fuzz 60s --tag fuzz`) across all **26** parser/formatter fuzz targets (**2,958,054** cases, `26/26` pass, `0` traps/failures).
  - Passed **167/167** tests across `--release --guard`, `--asan`, and `--ubsan` (including all **24** `@budget(max_heap_allocs: 0)` zero-allocation guards), **193/193** dev tests, **12/12** isolated runnable examples, `verify-codegen.sh` golden E2E, and `31/31` adversarial sensor tests.
  - Verified statistical `-O3` microbenchmarks (`blood bench --samples 10`) across all **30** benchmarks (peak RSS `2.4-3.1 MiB`).

### Changed
- **Stable `v1.0.0` Version & Documentation Parity:** Bumped all 5 workspace packages, `examples/package.blood`, `VERSION` constants, verification scripts, `docs/ROADMAP.md` (marking `v1.0.0` shipped and establishing the SemVer `1.0` stability commitment), `SECURITY.md`, `README.md`, and all 14 `docs/i18n/README.<lang>.md` translations to `v1.0.0`.
- **Internal Catalog Audit Organization:** Moved `AuditIssueKind`, `AuditIssue`, `AuditOptions`, and `AuditReport` declarations into `pkg/i18n/catalog/audit_report.blood` (same `namespace i18n`, zero API change) so every `.blood` file stays within the `500`-line soft limit with full field/variant docstrings.

## [0.6.0] - 2026-12-29

### Added
- **Compile-Time Type-Safe Message Codegen (`i18n.gen`, `pkg/i18n/gen/`):**
  - Added pure-Blood (`caps: []`, zero file I/O) `i18n.gen` code generator (`generate_from_catalog`, `generate_from_sources`, `CodegenOptions`, `SourceFile`, `CatalogFormat`, `EmitMode`, `GenerateResult`, `GeneratedFile`, `Diagnostic`, `DiagnosticCode`, `render_diagnostics`, `strict_audit_options`) emitting deterministic, `blood-lint.json` (`{"lexicon": true}`) clean, infallible Blood message modules with compile-time checked keys, parameter names/types (`str`, `i64`, `u64`, `decimal.Decimal`, `std.time.Date`, `std.time.TimeOfDay`, `std.time.DateTime`, `[str]`, `UnitValue`), and mechanical dead-key detection via `blood lint --dead`.
  - Added `scripts/verify-codegen.sh` golden proof verifying generated ARB/JSON/XLIFF 2.0/PO Blood modules compile with 0 lint findings, execute end-to-end, flag unused keys via `blood lint --dead`, and reject wrong argument types via `blood check`.
- **TMS File Format Interop & Typed Placeholder Contracts (`pkg/i18n/catalog/catalog_{arb,xliff*,po*,meta,types}.blood`):**
  - Added bounded loaders and exporters (`MAX_TMS_CATALOG_LEN` = 4 MiB) for Application Resource Bundle (ARB: `Catalog.from_arb`, `from_arb_with_sip_key`, `merge_arb`, `parse_arb_locale`, `to_arb`, `to_arb_into`), XXE-immune XLIFF 2.0 (`Catalog.from_xliff`, `from_xliff_with_sip_key`, `merge_xliff`, `to_xliff`, `to_xliff_into`, `Error.InvalidXliff`, `MAX_XLIFF_DEPTH` = 32), and Gettext `.po` (`Catalog.from_po`, `from_po_with_sip_key`, `merge_po`, `merge_po_with`, `to_po`, `to_po_into`, `PoOptions`, `Error.InvalidPo`, `MAX_PO_LINE_CONTINUATIONS` = 1,024).
  - Added `KeyMetadata`, `PlaceholderType`, `PlaceholderSpec`, `Catalog.metadata`, `Catalog.metadata_for`, `Catalog.set_metadata`, `Catalog.set_metadata_for`, `infer_placeholder_types`, `template_has_markup`, `resolve_static_locale`, and `AuditIssueKind.PlaceholderTypeMismatch` in `CatalogAudit` (`AuditOptions.check_placeholder_types`).
- **Four First-Party Companion Packages (`workspace.blood`, `pkg/i18n_{time,http,ui,tui}/`):**
  - **`i18n.time` (`pkg/i18n_time/`, `caps: [.Fs]`):** Added `ZonedDateTime` (`utc`, `fixed`, `from_timestamp`, `from_civil` with `Disambiguation` `Compatible`/`Earlier`/`Later`/`Reject`), typed `i18n.time.Error` (`InvalidZoneId`, `ZoneLoad`, `AmbiguousWallTime`, `NonExistentWallTime`, `TimestampOutOfRange`), `ZoneNameStyle` (`Short`, `Long`, `ShortGeneric`, `LongGeneric`, `ShortOffset`, `LongOffset`, `ExemplarCity`), `ZonedDateTimeOptions`, `load_zone` / `load_zone_from_dir` (`std.sys.Fs` confined to `time.blood`), `format_gmt_offset[_into]`, `exemplar_city`, `format_zone_name[_into]`, `format_zoned[_into]`, `format_timestamp_in_zone`, and `layer ZonedFunctions: i18n.Mf2Functions` + `format_mf2_zoned` for `:time:zoned`.
  - **`i18n.http` (`pkg/i18n_http/`, `caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`):** Added `NegotiateOptions`, `RequestLocale`, `LocaleSource` (`UrlPrefix`, `Cookie`, `AcceptLanguage`, `Default`), `HreflangLink`, `detect_locale_from_parts`, `detect_request_locale`, `detect_wire_locale`, `apply_locale_headers`, `with_locale_headers`, `with_typed_locale_headers`, `format_locale_cookie`, `html_lang_attrs`, `build_hreflang_links`, `render_hreflang_tags`, `with_request_translator`, `with_static_translator`, `handle_localized(req, options, catalog, handler: (RequestLocale, i18n.Translator) -> http.Response)`, and `layer LocalizedHeadersApp(options): http.App needs { http.App }` (plus `provide { i18n.Localizer.Catalog(detected.locale, catalog) }` directly in route handlers).
  - **`i18n.ui` (`pkg/i18n_ui/`, `caps: []`, zero C/FFI in `pkg/i18n_ui`):** Added `RichStylePalette` (`default`, `dark`), `StylePalette` (`default`), `RichDocOutput`, `ui_direction`, `tokens_direction`, `detect_ui_direction`, `ui_text_align`, `mirror_insets`, `mirror_justify`, `locale_style`, `apply_locale_a11y`, `safe_link_href`, `parts_to_rich_doc`, `render_parts`, `render_parts_interactive`, and `render_message`.
  - **`i18n.tui` (`pkg/i18n_tui/`, `caps: [.Env]`):** Added `sanitize_terminal_text` (`std.text.escape_term_hazards`), `sanitize_link_url`, `AnsiRenderOptions` (`default`, `plain`), `parts_to_ansi[_into]`, `format_mf2_ansi`, `localizer_ansi`, `RichTheme` (`default`), `rtl_text_options`, `rtl_box`, `render_parts`, and `render_localizer` for `tui.View`.
- **Examples, Fuzzers, Benchmarks & Verification:**
  - Added 4 new runnable examples (`examples/09_http_middleware.blood`, `examples/10_zoned_datetime.blood`, `examples/11_i18n_gen_tms.blood`, `examples/12_ui_tui_rich_text.blood`; 12 total verified by `./scripts/verify-examples.sh`), expanded `@tag("fuzz")` targets to 26 (`25` in `pkg/i18n` + `1` in `pkg/i18n_time`, `701,976` cases in 10s), and added `bench_catalog_from_arb`, `bench_catalog_from_xliff_po`, and `bench_i18n_gen_codegen` (30 total `-O3` microbenchmarks).
  - Expanded architecture sensors with `scripts/arch_workspace.py` and `scripts/sensor_tests_workspace.py` enforcing workspace grants, per-member `caps` isolation, companion source purity, and 4-role `.agents/roles/` ownership (`ecosystem-bridges-engineer`).

### Changed
- **Blood `workspace.blood` Multi-Package Layout:** Relocated core `i18n` into `pkg/i18n/` under root `workspace.blood` (`members: ["pkg/*"]`, `toolchain: "0.0.26"`) alongside `pkg/i18n_time/`, `pkg/i18n_http/`, `pkg/i18n_ui/`, and `pkg/i18n_tui/`. Core `pkg/i18n` remains strictly `caps: []` with zero FFI, zero `std.Unsafe`, and a `346,887` B (`0` host imports / `360,000` B budget) `wasm32-unknown-unknown` probe.
- **Documentation & Conformance:** Updated `README.md`, all 14 `docs/i18n/README.<lang>.md` translations, `docs/CONFORMANCE.md`, `docs/ROADMAP.md`, and `SECURITY.md` for `v0.6.0` with fresh live `blood bench --samples 5` measurements.

### Breaking Changes & Migration Guide (from `0.5.0` to `0.6.0`)
1. **`.Git` Consumers Must Specify `path: "pkg/i18n"`:** Because `blood-i18n` now uses a Blood `workspace.blood` multi-package layout under `pkg/*`, downstream `.Git` dependencies must add `path: "pkg/i18n"` (and opt into companion packages via their `pkg/i18n_*` paths):
   ```blood
   Dep { name: "i18n", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.6.0", path: "pkg/i18n" } }
   Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.6.0", path: "pkg/i18n_time" }, caps: [.Fs] }
   Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.6.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
   Dep { name: "i18n.ui", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.6.0", path: "pkg/i18n_ui" } }
   Dep { name: "i18n.tui", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.6.0", path: "pkg/i18n_tui" }, caps: [.Env] }
   ```
   Downstream `.Git` consumers importing `i18n.time`, `i18n.http`, `i18n.ui`, or `i18n.tui` must authorize companion and transitive capability & FFI edges in their root `grants:` (e.g., `i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), whereas core `i18n` requires zero `caps` and zero `grants`.

## [0.5.0] - 2026-12-29

### Added
- **Pure-Blood UCA 17.0.0 / CLDR 48.2 `Collator` (`collation/`, `data/cldr_collation*.blood`):**
  - Added `Collator` (`new`, `new_with_provider`, `options`, `compare`, `equal`, `sort_key_into`, `sort_key`, `sort_strings`, `contains`), `CollatorOptions` (`default`, `numeric`, `search`), `CollationStrength` (`Primary`, `Secondary`, `Tertiary`, `Quaternary`), `CollationUsage` (`Sort`, `Search`), `CollationTailoring`, and `CaseFirst` (`Off`, `Upper`, `Lower`).
  - Added compact, independently tree-shakeable CLDR root DUCET (`allkeys_CLDR.txt`, 38,787 single-CP mappings + contractions + expansions + NFD + implicit CJK/unassigned weights) and CLDR 48.2 language tailorings (`de` standard/`phonebk`/`search`, `sv`, `es` standard/`trad`, `fr`/`fr-CA`/`-u-kb`, `pl`, `cs`, `tr`/`az`, `da`/`nb`/`nn`/`no`, `fi`, `sk`, `lt`, `ro`, `ru`, `el`, `he`, `ja`, `zh` `pinyin`/`stroke`), honoring BCP 47 `-u-co-*`, `-u-kf-*`, `-u-kn-*`, and `-u-kb-*` extensions (`locale/extensions.blood`).
  - Added tuned `std.simd.u8x16` ASCII fast path (`collation/collator_simd.blood`, `11.95 ns/iter` median at `-O3`) verified against the scalar reference and extended `service DataProvider` + zero-copy `.bdat` v1 with Section 15 (`COLLATION_TAILORINGS`, 16-section pack).
- **Locale-Aware Unicode 18.0.0 Case Mapping (`text/case_map.blood`, `data/unicode_casing.blood`):**
  - Added `to_upper`, `to_upper_into`, `to_lower`, `to_lower_into`, `to_title`, and `to_title_into` implementing all **120/120** official Unicode 18.0.0 `SpecialCasing.txt` rules including Turkish/Azerbaijani (`tr`/`az`) dotted/dotless `i`/`İ`/`ı`/`I`, German `ß` -> `SS`, Greek final sigma `ς`, Dutch `IJ` titlecasing, and Lithuanian (`lt`) soft-dotted/`More_Above` rules.
- **Zero-Copy UAX #29 Word & Sentence Segmentation (`text/word_segmenter.blood`, `text/sentence_segmenter.blood`, `data/unicode_break.blood`):**
  - Added `WordSegmenter` (`new`, `next`, `next_word_like`, `is_word_like`) + free `is_word_like` and `SentenceSegmenter` (`new`, `for_locale`, `with_options`, `next`) + `SentenceOptions` returning zero-copy `(u64, u64)` byte spans built directly on Blood `0.0.26` `std.text` with CLDR 48.2 sentence-break suppression tables (`de`, `en`, `es`, `fr`, `it`, `pt`, `ru`).
- **Universal CLDR v48 `MeasureUnit`, `DurationFormat`, Ranges, `DateSkeleton` & `format_to_parts` (`measure*.blood`, `number/number_{range,parts}.blood`, `datetime/{duration,skeleton,date_range,date_parts}.blood`, `data/cldr_{units,ranges_skeletons}.blood`):**
  - Added universal `MeasureUnit` across all 8 CLDR domains (`Length`, `Mass`, `Temperature`, `Duration`, `Digital`, `Speed`, `Volume`, `Area`, 48 simple units + compound `MeasureUnit.per`, `UnitWidth` `Short`/`Narrow`/`Long`, `MeasureOptions`, `MeasureUnit.parse`, `format_measure[_into]`, `format_measure_i64[_into]`, `format_measure_with_provider[_into]`).
  - Added `Intl.DurationFormat`-compatible `DurationFields` / `DurationStyle` (`Long`, `Short`, `Narrow`, `Digital` with locale `timeSeparator`) and `format_duration[_into]` / `*_with_provider[_into]`.
  - Added localized ranges (`format_number_range`, `format_currency_range`, `format_measure_range`, `format_percent_range`, `format_date_range`, `format_time_range` with CLDR plural ranges and endpoint collapse), 10 CLDR `DateSkeleton` presets (`yMd`, `yMMMd`, `MMMd`, `MMMEd`, `yMMM`, `yMMMM`, `yQQQ`, `jm`, `jms`, `yMMMdjm`) with an authentic LDML pattern interpreter, and structured `format_*_to_parts` (`NumberPart`, `DatePart`, `ListPart`).
- **Offline SHA-256 Official Text Conformance Suites, Fuzzers, Benchmarks & Example 08:**
  - Extended `tools/conformancegen/` with SHA-256-pinned Unicode 18.0.0 `SpecialCasing.txt` (**120/120**), `WordBreakTest.txt` (**1,944/1,944**), `SentenceBreakTest.txt` (**512/512**), and CLDR 48.2 / UCA 17.0.0 `CollationTest` (**3,000/3,000** Non-Ignorable + **3,000/3,000** Shifted stratified in `blood test`; **434,107/434,107** full upstream verified).
  - Added runnable `examples/08_units_collation_casing_segments.blood` (8 isolated verified examples), 6 new `@tag("fuzz")` targets (22 total, **515,368** cases across 10s VM fuzzing with 0 failures), `@budget(max_heap_allocs: 0)` guards across Phase 6 & 7 hot paths, and 8 new `-O3` microbenchmarks (27 total).

### Changed
- **Release `v0.5.0`, Tree-Shakeable Tables & Lean WASM Budget:** Kept all new CLDR/Unicode tables independently tree-shakeable and compacted `locale/extensions.blood` and `data/blob.blood`, bringing the 0-import `wasm32-unknown-unknown` probe to **`346,851` B** / `360,000` B budget (`-245` B vs `347,096` B baseline); bumped version to `0.5.0` across manifests, `i18n.VERSION`, `docs/CONFORMANCE.md`, `docs/ROADMAP.md`, `SECURITY.md`, and all 15 language READMEs with fresh live `-O3` benchmark measurements.
- **BCP 47 `-u-` Extension Retention:** `Locale.parse` and `Locale.to_bcp47` now also preserve canonical `-u-kf-*` (`upper`/`lower`/`false`), `-u-kn-*` (including valueless `-u-kn`), and `-u-kb-*` (including valueless `-u-kb`) collation subtags alongside `ca`, `co`, `hc`, `ms`, and `nu`.

## [0.4.1] - 2026-12-29

### Added
- **End-to-End `service DataProvider` & `service Mf2Functions` Composition (`catalog/`, `mf2/`, `number/`, `datetime/`, `units.blood`):**
  - Added pure effect-composing `Localizer` layers: `Localizer.CatalogWithProviders(locale, catalog)` (`needs { DataProvider, Mf2Functions }`), `Localizer.CatalogWithFunctions(locale, catalog)` (`needs { Mf2Functions }`), and `Localizer.StaticWithData(locale)` (`needs { DataProvider }`), keeping `Localizer.Catalog` and all existing zero-effect APIs 100% backward-compatible.
  - Added `DataProvider`/`Mf2Functions`-aware entry points across `CompiledCatalog` (`format*_with_providers`), `CompiledMessage` (`format*_with_providers`, `format_parts_with_service`), interpreted MF2 (`format_mf2*_with_providers`), and core formatters (`format_u64_with_provider[_into]`, `format_i64_with_provider[_into]`, `format_decimal_with_provider[_into]`, `format_percent_i64_with_provider`, `format_percent_decimal_with_provider_into`, `format_compact_with_provider`, `parse_decimal_with_provider`, `format_currency_with_provider[_into]`, `format_currency_minor_with_provider`, `format_bytes_with_provider[_into]`, `format_date_with_provider[_into]`, `format_time_with_provider[_into]`, `format_datetime_with_provider[_into]`).
  - Updated Example 07 (`examples/07_dataprovider_mf2_bidi.blood`), `scripts/arch_localizer.py`, `scripts/sensor_tests_localizer.py`, `scripts/verify-wasm.sh`, and `tests/mf2_phase5_tests.blood` to verify full `DataProvider.Blob` + `Mf2Functions.Registry` + `Localizer.CatalogWithProviders` composition end-to-end.

### Fixed
- **Zero-Copy `BlobProvider.from_bytes` Validation (`data/blob.blood`, `tests/verify_fuzz_phase5_tests.blood`):** Replaced temporary string-copying `std.bytes.to_str(...)` checks on Section 0 string pool and `cldr_version` with `std.bytes.validate_utf8(...)`, making `.bdat` loading genuinely zero-copy and guarded by `@budget(max_heap_allocs: 0)` (`budget_blob_from_bytes_zero_copy`).
- **Hot-Path Performance Regression Recovery (`tools/cldrgen/`, `data/cldr_*.blood`, `locale/bidi.blood`, `mf2/compiled_eval.blood`, `number/currency.blood`):**
  - Replaced repeated per-call binary searches and string-pool decodes with mechanically generated O(1) core fast paths in `tools/cldrgen/` (`plurals_compile.py`, `emit_blood_numbers.py`, `emit_blood_core.py`, plus `escape_blood_str` `$$` fix), eliminated duplicate `currency_meta` lookup in `format_currency_into`, and replaced `out.to_str_range` copying in compiled MF2 BiDi checks with zero-copy `detect_direction_bytes(out.view_range(...))`.
  - Delivered 1.2x to 4.0x speedups across `-O3` microbenchmarks: `bench_plural_cardinal` `29.74 -> 11.39 ns` (2.6x), `bench_plural_arabic_slovenian` `44.31 -> 11.23 ns` (3.9x), `bench_data_provider_baked` `83.54 -> 28.54 ns` (2.9x), `bench_format_number_indian` `91.91 -> 32.32 ns` (2.8x), `bench_format_currency_decimal` `148.7 -> 37.15 ns` (4.0x), `bench_parse_decimal_de` `79.86 -> 38.43 ns` (2.1x), `bench_compiled_message_plural_html` `164.9 -> 67.24 ns` (2.5x), and `bench_compiled_mf2_match_markup` `403.3 -> 146.7 ns` (2.7x), while splitting `CLDR_DP` day periods out of `CLDR_QED` to keep the 0-import WASM binary lean at `341,523` B / `360,000` B.

### Changed
- **Documentation & Quick Start Polish:** Marked `v0.3.0` and `v0.4.0` / `v0.4.1` as `(Shipped)` in `docs/ROADMAP.md` (advancing the pre-1.0 notice to `v0.5.0`), documented `DataProvider.Blob` + `Localizer.CatalogWithProviders` composition in `docs/CONFORMANCE.md`, added `entry: "my_app.main"` to the Quick Start `package.blood` snippet, and refreshed `v0.4.1` version tags, WASM byte size, and live `-O3` benchmarks across `README.md` and all 14 `docs/i18n/README.<lang>.md` translations.

## [0.4.0] - 2026-12-29

### Added
- **Deterministic Offline CLDR v48 Data Pipeline (`tools/cldrgen/`, `data/`):**
  - Added stdlib-only SHA-256-pinned generator `tools/cldrgen/cldrgen.py` (`--check` enforced in `scripts/gate.sh`) compiling official Unicode CLDR `48.2.3` JSON into 6 deduplicated pure-Blood tables (`data/cldr_plurals.blood`, `data/cldr_currencies.blood`, `data/cldr_locale.blood`, `data/cldr_numbers.blood`, `data/cldr_dates.blood`, `data/cldr_display.blood`) plus zero-copy `BDAT` v1 binary packs (`core`, `full`, and custom `--locales` subsets).
  - Expanded global CLDR v48 coverage to all **224** cardinal plural locales, **108** ordinal plural locales, **91** CLDR plural-range locales (`plural_range`), all **166** active ISO 4217 currencies + **255** region defaults, 5 localized numbering systems (`latn`, `arab`, `arabext`, `deva`, `beng`) with `-u-nu-*` integration and localized `parse_decimal`, format/standalone calendar symbols (`CalendarForm`, `quarter_name`, `era_name`, `day_period_name`), and expanded `DisplayNames` (`script_name`, `language_name`, `region_name`, `currency_name`).
- **ICU4X-Style Pluggable `service i18n.DataProvider` (`data/provider.blood`, `data/blob.blood`):**
  - Added pure `caps: []` algebraic effect `service DataProvider` with `DataProvider.Baked` (lean `--profile core` keeping WASM well below `360,000` B) and zero-copy `DataProvider.Blob` (`BlobProvider.from_bytes` with `MAX_DATA_BLOB_BYTES` 32 MiB cap, FNV-1a checksum verification, and overflow-safe offset bounds).
- **Complete Unicode MessageFormat 2.0 (LDML Part 9, `mf2/`):**
  - Extended `MessageArg` with `Date(std.time.Date)`, `Time(std.time.TimeOfDay)`, `DateTime(std.time.DateTime)`, `List(Vec<str>)`, and `Unit { value: decimal.Decimal, unit: str }` plus helpers `arg_date`, `arg_time`, `arg_datetime`, `arg_list`, and `arg_unit`.
  - Implemented MF2 standard functions `:datetime`, `:date`, `:time` (`dateStyle`, `timeStyle`, `fields`, `length`, `precision`, `hourCycle`), `:unit`, `:list`, and `:offset` (`add` / `subtract`) across both interpreted MF2 and pre-compiled `CompiledMessage`.
  - Added custom namespaced MF2 functions (`:ns:func`) via pure `caps: []` `FunctionRegistry` and algebraic effect `service i18n.Mf2Functions` (`Mf2Functions.Empty`, `Mf2Functions.Registry`), plus expression attributes (`@attr`, `@u:dir`, `@u:id`) and LDML Part 9 diagnostic fallback evaluation (`FormatResult { output, parts, errors }`, `FormatError`, `FormatErrorKind`, `Mf2Options`, `format_mf2_result*`).
- **Automatic Unicode 18.0.0 BiDi Detection & Isolation (`locale/bidi.blood`, `message_parts.blood`):**
  - Added zero-allocation `TextDirection.detect(text: str) -> Option<TextDirection>` (UAX #9 P2/P3 first-strong heuristic with compact Unicode 18.0.0 `DerivedBidiClass.txt` `R`/`AL` bitsets across all 1,114,112 code points, `BIDI_LRI`/`BIDI_RLI`/`BIDI_FSI`/`BIDI_PDI`, and `bidi_rtl_bmp_bitset` via `std.BitSet.from_words`).
  - Added automatic `FSI`..`PDI` / `LRI` / `RLI` isolation in plain-text MF2 interpolation (honoring `u:dir=ltr|rtl|auto|inherit` and `@u:dir`), semantic `<bdi>` / `<bdi dir="...">` emission in `parts_to_html` and `CompiledMessage.format_html_into` (allowlisting `bdi` as the 17th safe HTML tag while preserving `CatalogAudit` `TerminalHazard` detection on raw BiDi controls in catalog templates).
- **Offline SHA-256-Pinned Official Conformance Suites & Scorecard (`tools/conformancegen/`, `docs/CONFORMANCE.md`):**
  - Pinned and embedded all **461** official Unicode MF2 WG `LDML48.2` JSON tests (**450/450** non-NFC passing, 100.0%; 11 NFC cases explicitly documented) and official CLDR `48.2.3` / `release-48-2` vectors (**6,153/6,153** cardinal plurals, **1,174/1,174** ordinal plurals, **441/441** plural ranges, **166/166** ISO 4217 currencies, **37/37** core number/percent symbols, **452/452** core `likelySubtags.txt` rows) executed directly in `blood test` with `caps: []`.
- **Example 07, Fuzzers & Benchmarks:** Added `examples/07_dataprovider_mf2_bidi.blood` (7 verified examples), 2 Phase 5 `@tag("fuzz")` fuzz targets (16 total fuzz targets), `@budget(max_heap_allocs: 0)` BiDi/compiled guards, and `bench_text_direction_detect` + `bench_compiled_mf2_datetime_bidi` (19 total benchmarks).

### Changed
- **Release `v0.4.0` & Lean LTO WASM:** Bumped version to `0.4.0` across manifests, `i18n.VERSION`, examples, WASM probe, and all 15 READMEs (`README.md` + 14 `docs/i18n/README.<lang>.md` updated with `data/`, Example 07, `docs/CONFORMANCE.md`, and live `-O3` benchmark results); enabled `--lto full` in `scripts/verify-wasm.sh`, reducing 0-import `wasm32-unknown-unknown` probe size to **`333,344` B** (`<= 360,000` B budget, `-18,381` B vs Phase 4 baseline `351,725` B).
- **Pure-Service Sensor Parity:** Extended `scripts/arch_localizer.py` and `scripts/sensor_tests_localizer.py` (28 sensor tests) to enforce `caps: []` purity across all 3 pure services (`Localizer`, `DataProvider`, `Mf2Functions`).

## [0.3.0] - 2026-12-29

### Added
- **Pure Algebraic Effect `service i18n.Localizer` (`catalog/localizer.blood`):** Added `caps: []` effect `service Localizer` (33 scoped operations across locale metadata, direction/RTL, compiled catalog lookup/formatting `t`/`t_into`/`t_or_key`/`html`/`html_into`/`parts`, numbers, currencies, bytes, dates, times, datetimes, relative times, lists, display names, and decimal parsing) with 4 built-in layers:
  - `Localizer.Catalog(locale, catalog)` borrowing `CompiledCatalog` with zero cloning and pre-resolved bundle lookup for zero-alloc `t_into`/`html_into`.
  - `Localizer.Static(locale)` for locale-only formatting with empty catalog.
  - `Localizer.Keys(locale)` diagnostic layer emitting HTML-escaped `"[key]"`.
  - `Localizer.Pseudo(mode)` wrapping layer over any `Localizer` (`EnXa` accented ASCII + ~35% bracketed length expansion, `ArXb` mirrored RTL preserving placeholders and markup tags).
- **Pseudolocalization (`catalog/pseudo.blood`):** Added `PseudoMode` (`EnXa`, `ArXb`), `pseudolocalize`, and `pseudolocalize_parts` preserving `\{`/`\}`/`\\` escapes, `{...}` placeholders, and inline markup tags while emitting zero terminal hazards.
- **`CatalogAudit` v2 & JSON/SARIF (`catalog/catalog_audit.blood`, `catalog/audit_report.blood`):** Added `AuditIssueKind` variants `MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard` (via `std.text.term_hazard_at` / `is_term_hazard`), and opt-in `ExcessiveExpansion` (`AuditOptions.max_expansion_permille`), plus `AuditReport.to_json()` and `AuditReport.to_sarif()` (SARIF `2.1.0` via `std.json.Writer`).
- **Pre-Compiled Message & Catalog IR (`mf2/compiled*.blood`, `catalog/compiled_catalog.blood`):** Added `CompiledMessage.compile`, `Catalog.compile`, `Catalog.compile_with_sip_key`, and `Translator.from_compiled` for fail-fast load-time template validation, pre-resolved script-safe fallback chains, and zero-alloc `*_into` evaluation.
- **HashDoS-Hardened `std.SecureMap` & Budget Enforcement (`catalog/catalog.blood`):** Backed `Catalog` and `CompiledCatalog` with `std.SecureMap`, adding `MAX_CATALOG_MAP_BYTES` (16 MiB), `Catalog.with_sip_key`, `Catalog.with_budget`, `Catalog.from_json_with_sip_key`, `Catalog.map_capacity_bytes`, fail-closed `capacity_bytes` staging budgets, and nested JSON key-amplification bounds.
- **Inline `Copy` Subtags & BCP 47 `-u-` Extensions (`locale/subtag.blood`, `locale/extensions.blood`):** Added inline `Copy` `Language`, `Script`, `Region` subtag types and canonical `-u-` extension parsing/formatting (`ca`, `co`, `hc`, `ms`, `nu`) with `Locale.without_extensions()` and `Locale.to_bcp47_into`.
- **Zero-Alloc `*_into` Writers & `@budget` Guards (`tests/verify_fuzz_phase2_tests.blood`):** Added buffer-reusing `*_into` writers across locales, numbers, currencies, bytes, dates, times, datetimes, relative times, lists, `CompiledMessage`, `CompiledCatalog`, `Translator`, and `Localizer`, verified with `@budget(max_heap_allocs: 0)` and `@tag("fuzz")` VM tape fuzzers.
- **CLDR v48 `MonthForm` & Arabic/Hebrew/Persian/Urdu Number Data:** Added `MonthForm` (`Format`, `Standalone`) and `month_name_with` (`datetime/datetime*.blood`), plus explicit `number_symbols` and `compact_tiers` for `ar` (including Maghreb/Lebanon `,`/`.` and `ar-SA`/`ar-SO` `٪`), `he`, `fa`, and `ur` (`locale/locale_data.blood`).
- **Runnable Example 06 & Harness/Sensor Suite:** Added `examples/06_localizer_service_pseudo.blood` (`scripts/verify-examples.sh` now checks 6 examples), `blood-lint.json` (`{"lexicon": true}`), `scripts/arch_localizer.py`, `scripts/sensor_tests_localizer.py`, `scripts/check-arch.py`, `scripts/test-sensors.py`, and `docs/stale-claims.txt`, plus mechanical `WASM_MAX_BYTES` (`360,000` B) enforcement (`339,186` B with `Localizer.Catalog`, 0 host imports).

### Changed
- **Blood `0.0.26` Toolchain & Subfolder Layout:** Upgraded manifests, lockfile, CI, examples, and WASM probe to Blood `0.0.26` and version `0.3.0`; organized internal modules into subfolders (`locale/`, `number/`, `datetime/`, `mf2/`, `catalog/`) under flat `namespace i18n`; added `///` doc comment on `i18n.VERSION` for 100% `blood map --docs` coverage; updated `bench_tests.blood` with `bench_localizer_catalog_html_into` and refreshed live `-O3` benchmark measurements across all 15 READMEs.
- **AI Harness Overhaul:** Migrated to universal `AGENTS.md` + 3-role ownership + 3 progressive `.agents/skills/` with zero vendor files and pure-Python YAML/CI fallback parity.

### Breaking Changes & Migration Guide (from `0.2.2` to `0.3.0`)
1. **`Locale` inline `Copy` subtags (`Locale.language`, `Locale.script`, `Locale.r#region`):** Changed from `str` / `Option<str>` to inline `Copy` `Language`, `Option<Script>`, and `Option<Region>`.
   - *Migration:* Call `.language_code()`, `.script_code()`, `.region_code()`, or `.to_str()` when string slices are needed (or construct subtags via `Language.parse` / `Locale.parse`).
2. **`Locale.fallback_chain()` return type:** Changed from `Vec<Locale>` to `std.NonEmptyVec<Locale>`.
   - *Migration:* Use `.as_slice()`, `.first()`, or `.len()` on the returned `NonEmptyVec<Locale>`.
3. **BCP 47 `-u-` Unicode extensions preserved in `Locale.parse()` and `Locale.to_bcp47()`:** Canonical `-u-` extensions (`ca`, `co`, `hc`, `ms`, `nu`) are now retained across parse/format roundtrips (e.g. `en-US-u-hc-h23`).
   - *Migration:* Call `loc.without_extensions()` when stripping Unicode extensions before comparison or formatting.
4. **Zero-clone borrowed `Translator.new(locale, catalog)`:** `Translator` now borrows `catalog` (`Translator from { catalog }`) instead of cloning it, so `catalog` must outlive `Translator`.
   - *Migration:* Keep the `Catalog` in scope while `Translator` is used, or compile once via `let compiled = cat.compile()?` and pass `Translator.from_compiled(locale, compiled)` (or `provide { i18n.Localizer.Catalog(locale, compiled) }`) for zero-allocation formatting.
5. **`Catalog` / `CompiledCatalog` `std.SecureMap` & budget APIs:** `Catalog` and `CompiledCatalog` are backed by `std.SecureMap` with `MAX_CATALOG_MAP_BYTES` (16 MiB) and SipHash key support.
   - *Migration:* Use `Catalog.with_sip_key`, `Catalog.from_json_with_sip_key`, `Catalog.with_budget`, `Catalog.compile`, and `Catalog.compile_with_sip_key` for custom SipHash keys or tighter byte budgets.
6. **`month_name` defaults to `MonthForm.Standalone`:** `month_name(locale, month, short)` now returns nominative/standalone month names (for calendar headers/pickers) rather than date-format genitive/partitive forms.
   - *Migration:* Pass `.Format` to `month_name_with(locale, month, short, .Format)` when requesting date-inflected month names directly (`format_date` continues using `.Format`).
7. **Lexicon parameter rename (`opts` -> `options`):** Renamed `opts` to `options` on `Translator.number`, `Translator.currency`, and `Translator.currency_minor` (`blood-lint.json` `{"lexicon": true}`).
   - *Migration:* Update any named-argument call sites passing `opts:` to `options:`.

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
