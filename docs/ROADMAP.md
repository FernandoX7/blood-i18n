# blood-i18n Roadmap (`v1.2.1` Stable)

`blood-i18n` delivers **first-class, official Blood standard-package quality** (`Dep { name: "i18n", source: .Blood }`): ICU4X-grade zero-allocation performance, full Unicode CLDR v48 and MessageFormat 2.0 conformance, Blood-native algebraic effects (`service` / `provide`), compile-time type-safe message code generation (`i18n.gen`), and turnkey ecosystem bridges, while keeping the core `i18n` package strictly pure (`caps: []`, zero FFI, zero `std.Unsafe`, 0-import `wasm32-unknown-unknown`).

> [!NOTE]
> **SemVer `1.0.0` Stability Commitment:** `blood-i18n` `v1.0.0` freezes the public `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui`, and `i18n.tui` APIs under [Semantic Versioning](https://semver.org/). Patch and minor `1.x` releases remain backward-compatible; toolchain pins track Blood `0.0.x` releases as documented in [CHANGELOG.md](../CHANGELOG.md).

---

## Core Design Principles

1. **Zero Host Capabilities (`caps: []`) & 0-Import WASM Core:** The core `i18n` package remains pure Blood with zero FFI, zero `std.Unsafe`, deterministic bounds on all untrusted inputs, and strict WebAssembly size budgets.
2. **Blood-Idiomatic First-Party Standards:** Full compliance with Blood's official Lexicon (`blood-lint.json` `{"lexicon": true}`), `pkg/` module structure, `requires`/`ensures` contracts, trailing named struct options, and algebraic effects (`needs` / `provide`).
3. **Data-Driven Unicode Conformance:** Mechanically generated Unicode CLDR v48 tables and automated conformance test suites (CLDR plurals & likely subtags, Unicode MessageFormat 2.0 WG test suite, and UCA collation test vectors).
4. **Zero-Allocation Hot Paths:** Buffer-reusing `*_into` APIs, pre-compiled message IR, compact inline BCP 47 subtags, and `@budget(max_heap_allocs: 0)` regression guards.

---

## Milestones

### `v0.3.0` (Shipped) -- Official `pkg/` Architecture, Zero-Copy Runtime & Blood Effects

- **Latest Blood Toolchain Alignment:** Track the latest Blood `0.0.x` compiler release, adopt new stdlib primitives (`std.NonEmptyVec`, `std.Option.cloned`, `std.bytes.Bytes.with_vec`, `std.SecureMap.capacity_bytes`, `std.text.is_term_hazard`), and enable Blood's official Lexicon lint (`{"lexicon": true}`).
- **Blood `pkg/` Module Structure:** Fold flat root modules into Blood-idiomatic internal subfolders (`locale/`, `number/`, `datetime/`, `mf2/`, `catalog/`) while keeping `namespace i18n` flat for callers, plus CI-enforced WASM byte-size budgets.
- **Zero-Alloc Inline `Locale` & BCP 47 `-u-` Extensions:** Pack BCP 47 subtags into `Copy` inline ASCII values (`TinyAsciiStr`-style) and preserve Unicode `-u-` locale extensions (`nu`, `hc`, `ca`, `co`, `ms`).
- **Pre-Compiled Catalogs & Zero-Clone `Translator`:** Compile message templates once into a compact IR at load time (fail-fast syntax checks, pre-resolved fallback chains, zero-alloc `*_into` writers), remove full-catalog cloning from `Translator.new`, and harden catalogs against HashDoS via `std.SecureMap`.
- **Algebraic Effect `service i18n.Localizer` & Pseudolocalization:** Pure effect-driven localization (`needs { i18n.Localizer }`) with `Localizer.Static`, `Localizer.Catalog`, `Localizer.Keys`, and `Localizer.Pseudo` (`en-XA` accented/expanded + `ar-XB` mirrored RTL).
- **Immediate Locale & Audit Fixes:** Number symbols and compact scales for Arabic (`ar`), Hebrew (`he`), Persian (`fa`), and Urdu (`ur`); `MonthForm.Format` vs `MonthForm.Standalone` (fixing Slavic/Finnish nominative headers); `CatalogAudit` v2 with inline markup parity, disallowed-tag checks, terminal-hazard checks, and JSON/SARIF output.

### `v0.4.0` / `v0.4.1` (Shipped) -- Data-Driven CLDR v48 Compiler, Pluggable `DataProvider` & Full MF2 Conformance

- **Deterministic CLDR v48 Data Pipeline:** Reproducible offline generator producing compact, deduplicated Blood tables directly from pinned Unicode CLDR v48 JSON: all 224 cardinal and 108 ordinal plural rules plus 91 CLDR plural ranges, all 166 active ISO 4217 currencies, full likely subtags and aliases, localized numbering systems (`latn`, `arab`, `arabext`, `deva`, `beng`), format/standalone date symbols, and full `DisplayNames`.
- **ICU4X-Style Pluggable `DataProvider` (Wired End-to-End in `v0.4.1`):** Compact baked default profile keeping core WASM binaries small, paired with genuinely zero-copy binary `.bdat` data packs (`BlobProvider.from_bytes` verified at 0 heap allocations) wired directly through `Localizer.CatalogWithProviders`, `Localizer.StaticWithData`, `CompiledCatalog.*_with_providers`, `CompiledMessage.*_with_providers`, `format_mf2*_with_providers`, and core `*_with_provider[_into]` formatters, alongside `Localizer.CatalogWithFunctions` for `service Mf2Functions`.
- **Complete Unicode MessageFormat 2.0 (LDML Part 9):** Extend `MessageArg` with `Date`, `Time`, `DateTime`, `List`, and `Unit`; add `:datetime`, `:date`, `:time`, `:unit`, `:list`, custom namespaced `:ns:func` function registry, `@attr` attributes, and diagnostic `FormatResult` mode alongside strict `fails { Error }`.
- **Automatic BiDi Isolation:** Unicode `FSI`/`PDI` isolation in plain text, `<bdi>` emission in `parts_to_html`, and `TextDirection.detect`.
- **Automated Conformance Scorecards:** Official Unicode MF2 WG JSON conformance suite and CLDR v48 plural/locale test vectors integrated directly into `blood test`, publishing a verified conformance scorecard.

### `v0.5.0` (Shipped) -- Universal Formatting, Ranges, Collation, Case Mapping & Segmentation

- **General CLDR `MeasureUnit` Formatting:** Universal measurement units across all 8 domains (`Length`, `Mass`, `Temperature`, `Duration`, `Digital`, `Speed`, `Volume`, `Area`, compound `Per` units, pluralized `Short`/`Narrow`/`Long` widths) alongside backward-compatible media helpers.
- **Durations, Ranges, Skeletons & Parts:** `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), `format_number_range`, `format_currency_range`, `format_measure_range`, `format_percent_range`, `format_date_range`, `format_time_range` (with CLDR plural ranges), CLDR date/time skeletons (`yMd`, `yMMMd`, `MMMd`, `MMMEd`, `yMMM`, `yMMMM`, `yQQQ`, `jm`, `jms`, `yMMMdjm`), and `format_to_parts` (`NumberPart`, `DatePart`, `ListPart`).
- **Unicode Collation (`Collator`):** Pure-Blood UCA 17.0.0 / CLDR 48.2 locale-aware sorting and search (`Primary`/`Secondary`/`Tertiary`/`Quaternary` strength, CLDR language tailorings + `-u-co-*`/`-u-kf-*`/`-u-kn-*`/`-u-kb-*`, numeric natural sort, zero-alloc `sort_key_into`, `sort_strings`, locale-aware `contains`, tuned `std.simd.u8x16` ASCII fast path, and 16-section `.bdat` v1 `DataProvider` support) verified 100% against official UCA `CollationTest` vectors.
- **Locale-Aware Case Mapping & Segmentation:** Context-sensitive `to_upper` / `to_lower` / `to_title` (Turkish/Azerbaijani `i`/`İ`/`ı`/`I`, German `ß`, Greek final `ς`, Dutch `IJ`, Lithuanian soft-dotted rules; 120/120 `SpecialCasing.txt`) and zero-copy UAX #29 `WordSegmenter` (`1,944/1,944` `WordBreakTest.txt`) + CLDR-suppressed `SentenceSegmenter` (`512/512` `SentenceBreakTest.txt`) built cleanly on `std.text`.

### `v0.6.0` (Shipped) -- Compile-Time Type-Safe Codegen (`i18n.gen`), TMS Formats & Blood Ecosystem Bridges

- **`i18n.gen` Type-Safe Message Codegen:** Following Blood's `proto` / `proto.gen` pattern, compile locale catalogs into infallible, zero-overhead Blood functions with compile-time checked keys, argument names, argument types, and dead-key detection via `blood lint --dead`.
- **TMS File Format Interop:** Pure-Blood, bounded parsers/exporters for ARB (`@key` translator descriptions and placeholder types), XLIFF 2.0, and Gettext `.po` for Crowdin, Weblate, and Lokalise workflows.
- **Companion Blood Ecosystem Packages (Workspace Split):** Keep core `i18n` strictly `caps: []` and 0-import WASM while shipping turnkey bridges for Blood's official stack:
  - `i18n.time`: IANA timezone-aware `ZonedDateTime` formatting and localized timezone names on `pkg/time`.
  - `i18n.http`: `pkg/http` middleware (`Accept-Language` + cookie + URL prefix negotiation, `Content-Language`, `Vary`, `hreflang`, per-request `provide { i18n.Localizer }`).
  - `i18n.ui` & `i18n.tui`: Direct `MessagePart` rich-text, RTL layout, and terminal-hazard-safe ANSI renderers for `pkg/ui` and `pkg/tui`.

### `v1.0.0` (Shipped) -- SemVer `1.0.0` Stable API Freeze & Official `pkg/i18n` Readiness

- **SemVer 1.0 API & Dependency Freeze:** Final stability audit of all exported types, functions, `ensures` contracts, dependency boundaries (retaining pure `caps: []` `html` in core `pkg/i18n` with mechanically enforced zero-`html` core layering and `85,988` B minimal LTO WASM), `0` `blood-lint.json` (`{"lexicon": true}`) & `--dead` findings, and `100%` `///` docstring coverage across all `pub` items, fields, enum variants, and service operations in all 5 workspace members.
- **Marathon Verification & Hardening:** 60-second-per-target coverage-guided VM fuzzing across all 26 parser/formatter fuzz targets, native AddressSanitizer (`--asan`), UndefinedBehaviorSanitizer (`--ubsan`), and `--release --guard` sweeps, 24 `@budget(max_heap_allocs: 0)` zero-allocation guards, statistical `-O3` benchmarks (`--samples 10`), and 0-import `wasm32-unknown-unknown` size verification (minimal vs full default profile).
- **Complete Documentation Suite:** Shipped [docs/GUIDE.md](GUIDE.md), [docs/ARCHITECTURE.md](ARCHITECTURE.md), finalized [docs/CONFORMANCE.md](CONFORMANCE.md), `SECURITY.md`, 12 isolated runnable examples, `i18n.gen` golden E2E proof, and 15-language README parity.

### `v1.1.0` (Shipped) -- Deep Security Hardening, WASM Compaction, Componentization & Sensor/CI Bulletproofing

- **100% SemVer Backward-Compatible Hardening:** Fixed `i18n.gen` `.List` HTML XSS & Swiss numeric escaping, `CompiledMessage.format_html_into` BiDi-after-HTML-escape & compiled-vs-interpreted MF2 parity, TMS combined/metadata/PO DoS budgets & PO non-plural `.match`/`Plural-Forms` fidelity, `>384`-CE `fr-CA`/`-u-kb` backwards collation truncation, 16-locale `format_time` vs `format_time_with_provider` divergence, `Locale.variants` sorting, cross-year `MMMd` range collapse, mixed-script `parse_decimal` rejection, RTL currency layouts (`ar`/`he`/`fa`/`ur`), `i18n.http` `/de/\` open redirects & strict `hreflang` schemes, and `i18n.tui` blocked-link styling & `rtl_text_options` symmetry.
- **WASM Compaction (+16 KB Headroom Recovered):** Added overlap + per-string BPE/phrase string pooling (`CompressedStringPool`) and bytecode plural VM (`cldr_plural_eval_vm`) in `tools/cldrgen/`, plus deduplicated `SecureMap` monomorphization in `Catalog` / `CompiledCatalog` (`330,901` B macOS full / `80,706` B minimal core-only, `0` host imports).
- **Componentization & Additive `1.1.0` Ergonomics:** Split 11 large library modules below `420` L, deduplicated cross-package negotiation (`negotiate_lookup_ranges_opt`), hour-cycle extension preservation (`Locale.with_hour_cycle`), HTML allowlist/URL sanitization (`allowlisted_html_tag`/`sanitize_href`), and added 13 `Translator.*` methods, 13 `needs { Localizer }` helpers, `i18n.gen` `DispatchMode.Localizer` & broader direct lowering, `*_into` writers, `i18n.ui` `StylePalette.dark()`/`underline`/`strike`, and expanded `ensures` contracts.
- **Expanded Fuzzing, Sensors & CI:** Added `@tag("fuzz")`, `verify.property`, and `@budget(max_heap_allocs: 0)` coverage across all 4 companion packages + `i18n.gen` + 16-section BDAT + >500-char `Collator` (`33/33` fuzz targets), 37-locale Baked-vs-Provider & Baked-vs-Blob(`cldr48-core.bdat`) differential checks, `scripts/arch_docs.py` mechanical 100% `///` docstring gate, dual full+minimal WASM verification, `GUIDE.md` snippet/CLI check, 16x-faster batched `test-sensors.py`, and parallel `--asan`/`--ubsan` CI job.

### `v1.2.0` / `v1.2.1` (Shipped) -- Hot-Path Speed Recovery, Pure-Blood Unicode 18.0.0 NFC (`461/461` MF2 WG 100%), Automated `.bdat` Releases & Documentation Polish

- **Best-of-Both-Worlds Hot-Path Performance & WASM Efficiency:** Added mechanically generated O(1) fast dispatch for top cardinal/ordinal plural rules and core `number_symbols`/`default_ns` locales, O(1) `std.u64.popcount`-indexed 18-bit date and 48-bit unit tables, and zero-alloc stack-buffer/ASCII fast paths across `measure.blood` and `duration.blood` -- recovering 2x-6.7x speed across all hot paths (`11.65 ns` Arabic/Slovenian plurals, `14.17 ns` cardinal plurals, `29.24 ns` `DataProvider.Baked`, `33.12 ns` Indian numbers, `37.85 ns` currency, `125.9 ns` durations, `151.6 ns` measures) with `0` benchmark regressions vs `v1.0.0`/`v1.1.0` while shrinking minimal core WASM to `76,261` B (`-4,445` B vs `v1.1.0`) and keeping full WASM at `338,190` B (`0` imports).
- **Pure-Blood Unicode 18.0.0 NFC & `461/461` (`100.0%`) Official MF2 WG Conformance:** Added tree-shakeable Unicode 18.0.0 NFC (`pkg/i18n/data/unicode_nfc.blood` 6.1 KB tables + algorithmic Hangul, `pkg/i18n/text/normalize.blood` `is_nfc`/`normalize_nfc`/`normalize_nfc_into` with zero-alloc ASCII/`< U+0300` fast path, `@budget(max_heap_allocs: 0)`, `@tag("fuzz")` idempotence fuzzer, `bench_normalize_nfc_into`), wired NFC canonicalization into MF2 variable names and `:string` selectors only when `!is_nfc(s)` (`0` exclusions, `461/461` MF2 WG `LDML48.2`), and embedded stratified Unicode 18.0.0 `NormalizationTest.txt` NFC vectors (`1,452/1,452` rows in `blood test`, `20,171/20,171` full upstream verified).
- **Deterministic `.bdat` Release Automation & Global Pack Verification:** Added tag-triggered `.github/workflows/release.yml` (strictly `on.push.tags: ['v*']`, 40-char SHA pins, `persist-credentials: false`, toolchain & SHA-256 sync enforced by `scripts/ci_audit.py`) building, smoke-testing, and uploading deterministic `cldr48-core.bdat`, `cldr48-full.bdat`, and `SHA256SUMS.txt` GitHub Release assets, plus full-world 12-locale `cldr48-full.bdat` (`sw`, `am`, `is`, `eu`, `ga`, `af`, `ka`, `km`, `lo`, `mn`, `ne`, `si`) and 6-locale `--locales` subset E2E verification in `scripts/verify-examples.sh`.
- **Documentation, AI Harness & 15-Language README Polish (`v1.2.1`):** Zero-drift audit across root and all 12 nested `AGENTS.md`, 4 `.agents/roles/` specs, 4 progressive skills, `docs/{GUIDE,ARCHITECTURE,CONFORMANCE,ROADMAP}.md`, `SECURITY.md`, `CONTRIBUTING.md`, and complete developer-marketing & factual parity across `README.md` and all 14 `docs/i18n/README.<lang>.md` translations.

---

## Post-`1.0` Direction & Feedback

Future `1.x` releases will track upcoming Unicode CLDR / MessageFormat 2.0 updates, delegate to Blood `std.text` NFC when upstream stdlib support lands, expand optional `.bdat` tooling, and support official `pkg/i18n` upstreaming. Feedback, API proposals, and standards edge cases are welcome via GitHub Issues; see [CONTRIBUTING.md](../CONTRIBUTING.md).
