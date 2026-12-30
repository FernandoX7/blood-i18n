# `blood-i18n` Architecture Reference (`v1.3.1`)

This document describes the internal design, capability/security boundaries, data representation, CLDR v48 data pipeline, pluggable `DataProvider`, and multi-package workspace architecture of `blood-i18n` on Blood `0.0.28`.

- For hands-on usage recipes, see [GUIDE.md](GUIDE.md).
- For mechanically verified standards conformance scorecards, see [CONFORMANCE.md](CONFORMANCE.md).
- For vulnerability reporting, DoS constants, and XSS/terminal hardening details, see [SECURITY.md](../SECURITY.md).

---

## 1. Multi-Package Workspace & Capability Isolation

`blood-i18n` uses a root Blood `workspace.blood` (`toolchain: "0.0.28"`, `members: ["pkg/*"]`) that splits the pure core internationalization library from four optional first-party ecosystem bridges. Every capability edge, dependency, and transitive `Grant` is mechanically enforced by `scripts/arch_workspace.py` and `scripts/check-arch.py` in CI:

```text
workspace.blood (toolchain: "0.0.28", members: ["pkg/*"])
├── pkg/i18n/        namespace i18n, i18n.gen   caps: []                                   (0 FFI, 0 Unsafe, 0-import WASM)
├── pkg/i18n_time/   namespace i18n.time        caps: [.Fs]                                (Fs confined solely to load_zone*)
├── pkg/i18n_http/   namespace i18n.http        caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler]  (0 std.sys.* in source)
├── pkg/i18n_ui/     namespace i18n.ui          caps: []                                   (0 C/FFI in pkg/i18n_ui)
└── pkg/i18n_tui/    namespace i18n.tui         caps: [.Env]                               (0 std.sys.* / FFI in pkg/i18n_tui)
```

### Pure Core Invariant (`pkg/i18n`, `caps: []`)

Core `pkg/i18n/package.blood` declares `caps: []`, zero `grants`, zero `ffi`, zero `allow_ffi`, and zero `allow_callbacks`, depending solely on two pure-Blood `.Blood` packages (`decimal` and `html`) plus test-only `verify`.

Library source files inside `pkg/i18n/` are mechanically checked to forbid:
- `std.Unsafe` / `unsafe`
- `extern service`, `ffi:`, `std.ffi.*`, `std.os.*`, `@export`, `@c_fn`, `@objc*`, `c"..."`
- Host services `std.sys.*` (only the pure in-memory data snapshot `std.sys.EnvMap` is permitted in `detect_env_locale`)
- Child `package.blood` manifests inside internal subfolders

### SemVer `1.0.0` `html` Dependency Boundary Decision

During the `v1.0.0` API freeze, we evaluated splitting HTML rendering into a separate `pkg/i18n_html/` package versus keeping `Dep { name: "html", source: .Blood }` in core `pkg/i18n/`. Core `pkg/i18n` retains `html` for three evidence-backed reasons:

1. **Zero Capability or FFI Expansion:** Official `pkg/html` itself declares `caps: []` with zero C/FFI and zero `std.Unsafe`.
2. **Mechanical Core Isolation & Zero-Byte LTO Tree-Shaking:** `scripts/check-arch.py` (`FORBIDDEN_CORE_RE`) forbids all 57 `CORE_MODULES` from referencing `html` or `std.json`. Under `--release --opt z --lto full`, a minimal core-only `wasm32-unknown-unknown` binary (`Locale`, plurals, `decimal`, currency, civil dates) compiles to **`73,188` B macOS / `75,669` B Ubuntu CI (`0` host imports, `<= 90,000` B budget)** while the full interactive probe stays comfortably under the `360,000` B budget (`333,313` B macOS / `342,277` B Ubuntu CI, `0` host imports) -- LLVM LTO completely eliminates `html` when callers do not invoke HTML formatters.
3. **Unified `service i18n.Localizer` & `i18n.gen` Contract:** Keeping `html` in core preserves `Localizer.html`, `Localizer.html_into`, `Translator.html`, `CompiledMessage.format_html`, `FormatResult.to_html`, `parts_to_html`, and `i18n.gen`'s `*_html` codegen under a single zero-capability `i18n` package.

---

## 2. Internal Module Layering Inside `pkg/i18n/`

Following Blood's `pkg/` convention, 3+ related modules are grouped into internal subfolders under flat `namespace i18n` (with `gen/` under `namespace i18n.gen`), enforcing strict downward dependencies:

```text
+-----------------------------------------------------------------------------+
|  Codegen Layer (namespace i18n.gen)                                         |
|    gen/{model, naming, analyze, lower, lower_icu, lower_mf2, emit,          |
|         api}.blood                                                          |
+-----------------------------------------------------------------------------+
                                      |
                                      v
+-----------------------------------------------------------------------------+
|  Message, MF2, Catalog & Pure Effects Layer (namespace i18n)                |
|    message.blood, message_parts.blood                                       |
|    mf2/{mf2*, compiled*}.blood            (LDML Part 9, IR, Mf2Functions)   |
|    catalog/{catalog*, audit_report, compiled_catalog, translator,           |
|             localizer*, pseudo}.blood     (JSON/ARB/XLIFF/PO, Localizer)    |
+-----------------------------------------------------------------------------+
                                      |  (strict one-way boundary; enforced
                                      v   by scripts/check-arch.py)
+-----------------------------------------------------------------------------+
|  Core Standards Layer (namespace i18n) -- ZERO html, ZERO std.json          |
|    i18n.blood, plural*.blood, units.blood, measure*.blood,                  |
|    display_names.blood, list.blood                                          |
|    locale/{subtag, extensions, locale, locale_tables, locale_data,          |
|            negotiate, bidi}.blood                                           |
|    number/{number, compact, number_parse, currency, number_range,           |
|            measure_range, number_parts}.blood                               |
|    datetime/{datetime*, date_symbols, relative_time, duration, skeleton,    |
|              ldml_pattern, date_range, date_parts}.blood                    |
|    text/{normalize, case_map, word_segmenter, sentence_segmenter}.blood     |
|    collation/{tailoring, uca_nfd, uca_eval, uca_keys,                       |
|               collator_simd, collator}.blood                                |
+-----------------------------------------------------------------------------+
                                      |
                                      v
+-----------------------------------------------------------------------------+
|  CLDR v48 & Unicode 18.0.0 Data Layer (namespace i18n)                      |
|    data/provider.blood          (pure service DataProvider: Baked | Blob)   |
|    data/blob*.blood             (zero-copy 16-section BDAT v1 reader)       |
|    data/cldr_*.blood            (10 generated tree-shakeable CLDR tables)   |
|    data/unicode_*.blood         (2 generated Unicode 18.0.0 tables:         |
|                                  casing, break; UAX #15 via std.text)       |
+-----------------------------------------------------------------------------+
```

---

## 3. Memory Layout, Inline Subtags & Zero-Allocation Design

### Inline `Copy` BCP 47 Subtags (`locale/subtag.blood`, `locale/extensions.blood`)

Rather than heap-allocating `str` fields for every locale tag, `Locale` stores core subtags in fixed-width `Copy` ASCII bit-packed structs (`TinyAsciiStr`-style):

- `Language`: packed inline ASCII (`u64` / `u32`, 2..8 lowercase ASCII letters).
- `Script`: 4-byte title-cased ISO 15924 code packed into a single `u32`.
- `Region`: 2-letter uppercase or 3-digit UN M.49 code packed into a single `u32`.
- `UnicodeExtensions`: fixed-width `Copy` struct storing canonical `-u-ca-*` (`TinyAscii16`), `-u-co-*`, `-u-ms-*`, `-u-nu-*` (`TinyAscii8`), `hour_cycle: Option<HourCycle>`, and packed collation flag bits (`-u-kb`, `-u-kf`, `-u-kn`).

Variant-free `Locale.parse("zh-Hans-CN-u-hc-h23-nu-latn")` performs **zero heap allocations** (verified by `@budget(max_heap_allocs: 0)`), and `Locale.fallback_chain()` returns a `std.NonEmptyVec<Locale>` with script-safe truncation (preserving distinct scripts such as `zh-Hant-HK -> zh-Hant` rather than collapsing to `zh` Simplified).

### Pre-Compiled Message & Catalog IR (`mf2/compiled*.blood`, `catalog/compiled_catalog.blood`)

Runtime interpretation of complex ICU1 and MessageFormat 2.0 templates is avoided on hot request paths by compiling templates once at load time into a compact flat IR:

1. **`CompiledMessage.compile(template)`** parses and validates ICU1 or MF2 syntax once, flattening literal segments, variable interpolations, pre-parsed formatter options, inline markup open/close/standalone ops, and selector variant tables into contiguous flat arrays.
2. **`Catalog.compile()`** validates every locale bundle, pre-resolves script-safe fallback pointers across `std.SecureMap` bundles (with SipHash keying and fail-closed `capacity_bytes` budgeting), and stores immutable compiled templates.
3. **`Translator.from_compiled(locale, catalog)`** and **`Localizer.Catalog(locale, catalog)`** borrow the compiled catalog with zero cloning and render directly into caller-owned `std.bytes.Bytes` buffers (`t_into`, `html_into`) at **0 heap allocations** (`@budget(max_heap_allocs: 0, max_buffer_copies: 0)`).

### SIMD-Accelerated Collation & Zero-Copy BiDi / Segmentation

- **`Collator` (`collation/collator_simd.blood`):** When both strings are ASCII and the active tailoring does not reorder ASCII weights, `Collator.compare` runs a `std.simd.u8x16` vectorized fast path before falling back to stack-allocated NFD decomposition (`[0u32; 256]`) and UCA 17.0.0 multi-level collation element evaluation (`[0u32; 384]`), keeping both ASCII and short Unicode comparisons allocation-free.
- **Unicode 18.0.0 BiDi (`locale/bidi.blood`):** `TextDirection.detect` and `detect_direction_bytes` scan UTF-8 bytes directly against compact `u64` bitsets (720 B exact `Bidi_Class=R|AL` across all 1,114,112 code points + 1,402 B BMP `L`), skipping balanced `FSI`/`LRI`/`RLI`..`PDI` spans per UAX #9 P2/P3 at 0 heap allocations.
- **Unicode 18.0.0 NFC (`text/normalize.blood`):** `is_nfc`, `normalize_nfc`, and `normalize_nfc_into` take a zero-allocation byte fast path for ASCII and `< U+0300` strings (`@budget(max_heap_allocs: 0)`), delegate UAX #15 combining classes, canonical decomposition (including algorithmic Hangul `U+AC00..U+D7A3`), canonical composition, and mark classification directly to Blood `0.0.28` `std.text.{combining_class, compose, decompose, mark_kind}` (zero duplicated UAX #15 tables; shared with `collation/uca_nfd.blood` and `text/case_map.blood`) with 64-scalar stack sorting + spill on non-NFC text, and are invoked inside MF2 variable/selector comparison only when `!is_nfc(s)`.
- **UAX #29 Segmenters (`text/*_segmenter.blood`):** `WordSegmenter` and `SentenceSegmenter` are `Copy` cursors over `view str` returning `(u64, u64)` UTF-8 byte spans with zero allocations and CLDR 48.2 abbreviation suppression tables.

---

## 4. Offline SHA-256 CLDR v48 Pipeline & Zero-Copy `BDAT` v1 Packs

All Unicode data is generated deterministically offline by pure-stdlib Python scripts in `tools/cldrgen/` and `tools/conformancegen/`, pinned by exact SHA-256 hashes in `cldr-lock.json` and `conformance-lock.json`:

```text
Upstream Unicode Archives (SHA-256 pinned, fetched only during upgrades)
  ├── CLDR 48.2.3 JSON (cldr-48.2.3-json-full.zip)
  ├── CLDR release-48-2 (likelySubtags, localeCanonicalization, allkeys_CLDR, CollationTest)
  ├── Unicode 18.0.0 UCD (DerivedBidiClass, UnicodeData, DerivedNormalizationProps, NormalizationTest, SpecialCasing, WordBreakTest, SentenceBreakTest)
  └── Unicode MF2 WG LDML48.2 (16 JSON test files, 461 cases, 0 exclusions)
        │
        ▼ (compact offline IR snapshots in tools/*/data/*.json.gz)
  tools/cldrgen/cldrgen.py --check          tools/conformancegen/conformancegen.py --check
        │                                             │
        ├──► 12 tree-shakeable .blood tables          └──► 3 embedded conformance suites
        │    (pkg/i18n/data/{cldr,unicode}_*.blood)        (pkg/i18n/tests/conformance_*.blood)
        └──► 16-section zero-copy .bdat v1 binary packs
             (cldr48-core.bdat, cldr48-full.bdat, or custom --locales packs;
              published deterministically with SHA256SUMS.txt on v* tags via release.yml)
```

### Pure `service i18n.DataProvider` & 16-Section `BDAT` v1 Format

`service DataProvider` (`pkg/i18n/data/provider.blood`) decouples formatting algorithms from data storage using Blood algebraic effects (`caps: []`, zero host I/O):

- **`DataProvider.Baked`:** Serves the lean `--profile core` tables compiled directly into `pkg/i18n/data/cldr_*.blood`. Mechanically generated O(1) fast paths (top cardinal/ordinal rules, core `number_symbols`/`default_ns`, O(1) `std.u64.popcount`-indexed 18-bit date and 48-bit unit tables) keep hot paths at native speed while binary-searched deduplicated byte pools handle the full global matrix (all 224 cardinal plurals, 108 ordinal plurals, 91 plural ranges, 166 ISO 4217 currencies, 255 territories, and 37 core locales' symbols/dates/units/display names).
- **`DataProvider.Blob(provider)`:** Wraps `BlobProvider.from_bytes(move bytes)` over a 16-section `BDAT` v1 binary pack (`MAX_DATA_BLOB_BYTES` = 32 MiB):
  - Header validation checks magic `"BDAT"`, version `1`, endian-safe section directory (12, 15, or 16 sections for backward compatibility), FNV-1a payload checksum, overflow-safe section offsets, and `std.bytes.validate_utf8` on the Section 0 string pool -- verified at **0 heap allocations** (`@budget(max_heap_allocs: 0)`).
  - Sections 0..15 cover: string pool, plural rules & ranges, currencies & territories, likely subtags & aliases, number symbols & compact tiers, calendar months/weekdays/quarters/eras/dayPeriods, display names, measure units & per-patterns, range patterns, date skeletons & interval patterns, and Section 15 `COLLATION_TAILORINGS`.

---

## 5. Pure Algebraic Effect Composition

Core `pkg/i18n` defines three pure `caps: []` services (`Localizer`, `DataProvider`, `Mf2Functions`), mechanically audited by `scripts/arch_localizer.py` to guarantee zero host service leaks:

```blood
provide {
    i18n.DataProvider.Blob(full_pack),                  // supplies CLDR v48 data
    i18n.Mf2Functions.Registry(custom_fn_registry),     // supplies :ns:func handlers
    i18n.Localizer.CatalogWithProviders(loc, compiled), // composes both into Localizer
    i18n.Localizer.Pseudo(.EnXa),                       // optional QA wrapping layer
} {
    // Application code depends only on `needs { i18n.Localizer }`
}
```

Companion layers compose cleanly without contaminating core `i18n`:
- `i18n.time.ZonedFunctions(tz, zone_id)` implements `i18n.Mf2Functions` purely (`needs {}`) for `:time:zoned`.
- `i18n.http.LocalizedHeadersApp(options)` wraps `http.App` to attach `Content-Language` and `Vary: Accept-Language`.

---

## 6. Compile-Time Codegen Architecture (`i18n.gen`)

`pkg/i18n/gen/` (`namespace i18n.gen`, `caps: []`, zero file I/O) mirrors Blood's `proto.gen` architecture in four deterministic stages:

1. **Ingest & Seal (`gen/api.blood`):** Sorts `SourceFile` inputs by path, parses JSON / ARB / XXE-immune XLIFF 2.0 / Gettext `.po` into a unified `Catalog` with `KeyMetadata`, and computes a canonical SHA-256 manifest digest.
2. **Fail-Fast Audit & Type Analysis (`gen/analyze.blood`, `gen/naming.blood`):** Runs `strict_audit_options()` (`CatalogAudit`), infers/verifies placeholder types (`str`, `i64`, `u64`, `decimal.Decimal`, `std.time.Date`, `std.time.TimeOfDay`, `std.time.DateTime`, `[str]`, `UnitValue`), detects identifier collisions, and escapes Blood reserved keywords.
3. **Direct Lowering (`gen/lower.blood`, `gen/lower_icu.blood`, `gen/lower_mf2.blood`):** Lowers literal strings, ICU1, and MF2 plural/markup templates directly into branch-dispatched, zero-boxing Blood expressions (`resolve_static_locale`, `html.escape_text_into`, `html.Html.raw_trusted`).
4. **Deterministic Emission (`gen/emit.blood`):** Emits `blood-lint.json` (`{"lexicon": true}`) clean Blood source with `///` docstrings on every generated function so `blood check` enforces argument types and `blood lint --dead` catches unused message keys mechanically.

---

## 7. Security & Verification Architecture

Every parser and formatter obeys four uniform engineering laws enforced by tests, fuzzers, and deterministic sensors:

1. **Overflow-Safe Arithmetic:** Default `@overflow(trap)` is preserved everywhere; bounds checks use `a > limit || b > limit - a`, and signed integer formatting uses `std.i64.unsigned_abs` (safe for `i64.MIN`).
2. **Explicit DoS Caps:** All 20 `MAX_*` constants in `pkg/i18n/i18n.blood` plus companion bounds (`MAX_ZONE_ID_LEN`, `MIN/MAX_TIMESTAMP_SECS`, `MAX_URL_PATH_LEN`, `MAX_HREFLANG_URL_LEN`) reject hostile inputs atomically with typed `Error` variants.
3. **Context-Appropriate Output Escaping:** `html.escape_text_into` + `html.Url.parse` + 17-tag allowlist in HTML (`i18n`, `i18n.http`, `i18n.ui`); `std.text.escape_term_hazards` + strict control/BiDi URL rejection in terminals (`i18n.tui`, `CatalogAudit`).
4. **8-Stage Mechanical Release Gate (`./scripts/gate.sh`):** Harness & 4-role ownership -> arch/workspace/service purity -> 34 adversarial sensor self-tests -> offline `cldrgen`/`conformancegen --check` -> `blood check` -> `blood lint --dead` + `lexicon: true` + `arch_docs.py` (`752/752` pub items + `708/708` fields/variants/ops) -> dev (`229/229`) & `--release --guard` (`194/194`, incl. `29` `@budget(max_heap_allocs: 0)` guards) -> 12 isolated examples + `GUIDE.md` + `core`/`full`/`subset` `.bdat` E2E + `i18n.gen` golden E2E -> dual 0-import `wasm32-unknown-unknown` size-budget & Node.js runtime proof, paired with CI `35/35` 10s VM fuzzing and parallel `--asan`/`--ubsan` jobs. Tag pushes (`v*`) run `.github/workflows/release.yml` to verify `cldrgen.py --check`, smoke-test `cldr48-core.bdat`/`cldr48-full.bdat`, and attach deterministic `.bdat` + `SHA256SUMS.txt` assets to the GitHub Release.
