# Standards Conformance Scorecard (`blood-i18n` `v1.3.0`)

Every figure on this page is mechanically verified offline inside `blood test` and `./scripts/gate.sh` with `caps: []` in core `pkg/i18n` (zero host filesystem, network, or FFI access). Upstream test suites are SHA-256-pinned in [tools/conformancegen/conformance-lock.json](../tools/conformancegen/conformance-lock.json) and [tools/cldrgen/cldr-lock.json](../tools/cldrgen/cldr-lock.json), and byte-for-byte regeneration is enforced by `python3 -B tools/conformancegen/conformancegen.py --check`. See [GUIDE.md](GUIDE.md) for usage examples and [ARCHITECTURE.md](ARCHITECTURE.md) for data-pipeline and capability architecture details.

---

## Executive Summary

| Standard / Upstream Suite | Upstream Tag / Commit | Scope | Passed | Total | Pass Rate | Test Runner |
|---|---|---|---:|---:|---:|---|
| **Unicode MessageFormat 2.0 WG** (`LDML Part 9`) | `LDML48.2` (`7f142fb4`) | Complete official WG suite (all 16 JSON files, incl. NFC, `0` exclusions) | **461** | **461** | **100.0%** | [conformance_mf2_tests.blood](../pkg/i18n/tests/conformance_mf2_tests.blood) |
| **CLDR v48 Cardinal Plurals** (`@integer`/`@decimal`) | `48.2.3` (`91c26740`) | All 224 CLDR cardinal locales | **6,153** | **6,153** | **100.0%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 Ordinal Plurals** (`@integer`/`@decimal`) | `48.2.3` (`91c26740`) | All 108 CLDR ordinal locales | **1,174** | **1,174** | **100.0%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 Plural Ranges** (`pluralRanges.json`) | `48.2.3` (`91c26740`) | All 91 CLDR plural-range locales | **441** | **441** | **100.0%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 / ISO 4217 Currencies** | `48.2.3` (`91c26740`) | All 166 active ISO 4217 currencies | **166** | **166** | **100.0%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 Number & Percent Symbols** | `48.2.3` (`91c26740`) | All 37 core baked locales (`dec`/`grp`/`min`/`pct`) | **37** | **37** | **100.0%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 `likelySubtags.txt`** (core languages) | `release-48-2` (`11299982`) | All 36 core baked languages (`BakedProvider`) | **452** | **452** | **100.0%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 `likelySubtags.txt`** (global all-languages) | `release-48-2` (`11299982`) | Full global table under lean `--profile core` | **894** | **1,802** | **49.6%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **CLDR v48 `localeCanonicalization.txt`** | `release-48-2` (`11299982`) | Full CLDR alias & variant matrix | **963** | **1,773** | **54.3%** | [conformance_cldr_tests.blood](../pkg/i18n/tests/conformance_cldr_tests.blood) |
| **Unicode 18.0.0 BiDi (`DerivedBidiClass.txt`)** | `Unicode 18.0.0` | All 1,114,112 code points (`R` \| `AL`, UAX #9 P2/P3) | **100%** | **100%** | **100.0%** | [locale/bidi.blood](../pkg/i18n/locale/bidi.blood), [mf2_phase5_tests.blood](../pkg/i18n/tests/mf2_phase5_tests.blood) |
| **Unicode 18.0.0 `NormalizationTest.txt` (NFC)** | `Unicode 18.0.0` | Stratified `blood test` sample (`1,452` rows / `7,260` strings; `20,171/20,171` full upstream verified) | **1,452** | **1,452** | **100.0%** | [conformance_text_tests.blood](../pkg/i18n/tests/conformance_text_tests.blood) |
| **Unicode 18.0.0 `SpecialCasing.txt`** | `Unicode 18.0.0` | All unconditional + locale/context-sensitive rules (`tr`/`az`, `de`, `el`, `lt`, `nl`) | **120** | **120** | **100.0%** | [conformance_text_tests.blood](../pkg/i18n/tests/conformance_text_tests.blood) |
| **Unicode 18.0.0 UAX #29 `WordBreakTest.txt`** | `Unicode 18.0.0` | Full official UCD word boundary test suite | **1,944** | **1,944** | **100.0%** | [conformance_text_tests.blood](../pkg/i18n/tests/conformance_text_tests.blood) |
| **Unicode 18.0.0 UAX #29 `SentenceBreakTest.txt`** | `Unicode 18.0.0` | Full official UCD sentence boundary test suite | **512** | **512** | **100.0%** | [conformance_text_tests.blood](../pkg/i18n/tests/conformance_text_tests.blood) |
| **CLDR v48 / UCA 17.0.0 `CollationTest` (Non-Ignorable)** | `release-48-2` (`11299982`) | Stratified `blood test` sample (`206,298/206,298` full upstream verified) | **3,000** | **3,000** | **100.0%** | [conformance_text_tests.blood](../pkg/i18n/tests/conformance_text_tests.blood) |
| **CLDR v48 / UCA 17.0.0 `CollationTest` (Shifted)** | `release-48-2` (`11299982`) | Stratified `blood test` sample (`227,809/227,809` full upstream verified) | **3,000** | **3,000** | **100.0%** | [conformance_text_tests.blood](../pkg/i18n/tests/conformance_text_tests.blood) |

---

## 1. Unicode MessageFormat 2.0 WG Suite (`LDML48.2`)

- **Upstream source:** `unicode-org/message-format-wg`, tag `LDML48.2`, commit `7f142fb4f1f5ea6ab1eb34ce2b87e918ca9fd331`
- **Pinned offline snapshot:** `tools/conformancegen/data/mf2-wg-ldml48.2.json.gz` (SHA-256 `a967abc2fdb52081828ed3be566d7148eaea93ed0824dafec2275aff6eeca24a`)
- **Test-only registry layer:** Pure `layer WgTestMf2Functions: Mf2Functions` implementing `:test:function`, `:test:select`, and `:test:format` directly per the official WG specification.

| WG JSON Test Suite | Evaluated | Passed | Excluded (NFC) | Notes |
|---|---:|---:|---:|---|
| `bidi.json` | 27 | 27 | 0 | BiDi isolate controls (`FSI`/`LRI`/`RLI`..`PDI`), `s`/`o` whitespace & bidi characters |
| `data-model-errors.json` | 23 | 23 | 0 | Duplicate declarations/variants/options, missing fallback, missing selector annotation, key mismatch |
| `fallback.json` | 8 | 8 | 0 | Diagnostic fallback output (`{$var}`, `{|lit|}`, `{:func}`, `U+FFFD`) and accumulated `FormatError`s |
| `pattern-selection.json` | 22 | 22 | 0 | Multi-selector priority ranking, `BetterThan`, `:test:select`, `:test:format`, `bad-selector` |
| `syntax-errors.json` | 133 | 133 | 0 | Full LDML 48.2 ABNF rejection (quotes, escapes, attributes, markup, whitespace, bad identifiers) |
| `syntax.json` | 114 | 114 | 0 | Valid MF2 syntax, declarations, markup, `@attr`, plus all 6 NFC variable equivalence cases |
| `u-options.json` | 10 | 10 | 0 | `u:dir=ltr\|rtl\|auto\|inherit`, `u:id`, markup `u:dir` rejection, Arabic/English BiDi isolation |
| `functions/currency.json` | 12 | 12 | 0 | Draft `:currency` (`currency=` required under `ldml_default()`, non-selectable `bad-selector`) |
| `functions/date.json` | 7 | 7 | 0 | `:date` (`fields`, `length`, `dateStyle`, ISO 8601 parsing, `bad-operand`/`bad-option`) |
| `functions/datetime.json` | 7 | 7 | 0 | `:datetime` (`dateStyle`, `timeStyle`, `fields`, `hourCycle`, ISO 8601 parsing) |
| `functions/integer.json` | 13 | 13 | 0 | `:integer` (`select`, `signDisplay`, strict `number-literal`, scientific notation) |
| `functions/number.json` | 41 | 41 | 0 | `:number` (`minimumFractionDigits`, `maximumFractionDigits`, `select`, `signDisplay`, chaining) |
| `functions/offset.json` | 16 | 16 | 0 | `:offset` (`add` XOR `subtract`, chained options, exact/plural selection) |
| `functions/percent.json` | 13 | 13 | 0 | Draft `:percent` (ratio default under `ldml_default()`, plural selection on scaled value) |
| `functions/string.json` | 9 | 9 | 0 | `:string` exact matching, including all 5 NFC key/operand equivalence cases (`Ḍ̇` vs `Ḍ̇`) |
| `functions/time.json` | 6 | 6 | 0 | `:time` (`precision`, `timeStyle`, `hourCycle`, ISO 8601 parsing) |
| **Total** | **461** | **461** | **0** | **100.0% pass rate on the entire official MF2 WG suite (461/461, 0 exclusions)** |

### Unicode NFC Normalization & Strict LDML Mode

- **Zero MF2 Spec Exclusions (461 of 461):** Pure-Blood Unicode 18.0.0 NFC (`text/normalize.blood` backed by Blood `0.0.28` `std.text` UAX #15 tables, `caps: []`) is wired into MF2 variable identifiers, declaration/variant duplicate detection, and `:string` selector keys/operands via a zero-overhead `!is_nfc(s)` fast path (`MF2_WG_NFC_EXCLUDED = 0`), passing all 11 NFC cases (`syntax.json` `[108..113]` and `functions/string.json` `[4..8]`) with zero overhead on ASCII and already-NFC templates.
- **Backward-Compatible Default Mode vs Strict LDML Draft Mode:**
  - `format_mf2` / `Mf2Options.default()` (`strict_ldml_drafts: false`, `bidi_isolation: .Auto`) preserves backward compatibility with existing `blood-i18n` callers (e.g. `:percent` percent-scale default unless `input=ratio`, `:currency` defaulting to `default_currency(locale)`, and `Auto` BiDi isolation emitting `FSI`..`PDI` only on mixed-direction operands or explicit `u:dir`/`@u:dir`).
  - `Mf2Options.ldml_default()` (`bidi_isolation: .Default`, `strict_ldml_drafts: true`) and `Mf2Options.ldml_no_bidi()` (`bidi_isolation: .None`, `strict_ldml_drafts: true`) enforce exact LDML 48.2 semantics tested above.

---

## 2. Unicode CLDR v48 Conformance (`48.2.3` / `release-48-2`)

- **Upstream sources:**
  - `unicode-org/cldr-json` tag `48.2.3` (`91c267402229a59e3ef2774544f001bf959e8809`): `plurals.json` (SHA-256 `6c0a48e9...`), `ordinals.json` (SHA-256 `8a945afc...`), `pluralRanges.json` (SHA-256 `fb562143...`), plus IR snapshot `cldr-48.2.3-ir.json.gz` (SHA-256 `f60aefc1...`).
  - `unicode-org/cldr` tag `release-48-2` (`11299982335beb974c1c63c45265184e759c0f41`): `likelySubtags.txt` (SHA-256 `0a610d65...`), `localeCanonicalization.txt` (SHA-256 `b34b34d9...`).
- **Pinned offline snapshot:** `tools/conformancegen/data/cldr-48.2-vectors.json.gz` (SHA-256 `fb9a624526ca0075a26d36d5fa4b0174c807f86d117e455de42647ed86b8b275`).

### Scope Notes for Lean `--profile core` vs Full `BlobProvider`

- **100% Global Plural & Currency Coverage:** All **224** cardinal plural locales (`6,153/6,153`), **108** ordinal plural locales (`1,174/1,174`), **91** plural-range locales (`441/441`), and **166** active ISO 4217 currencies (`166/166`) are baked into the default core profile and verified at 100.0%.
- **37 Core Locales (`BakedProvider`):** All **37** core locales (`ar`, `bn`, `cs`, `cy`, `da`, `de`, `el`, `en`, `es`, `fa`, `fi`, `fr`, `he`, `hi`, `hu`, `id`, `it`, `ja`, `ko`, `lt`, `mr`, `nb`, `nl`, `pl`, `pt`, `ro`, `ru`, `sk`, `sl`, `sv`, `th`, `tr`, `uk`, `ur`, `vi`, `zh`, `zh-Hant`) pass **37/37 (100.0%)** on CLDR 48.2.3 decimal/group/minus/percent symbols (including `minimumGroupingDigits=2` for `es`, `hu`, `it`, `pl`, `sl`) and **452/452 (100.0%)** on `likelySubtags.txt`.
- **Global `likelySubtags.txt` (`894/1,802` on `--profile core`):** The remaining 908 rows cover non-core regional/minority languages (`ak`, `ast`, `ba`, etc.) excluded from baked `--profile core` to stay well inside the `360,000` B WASM budget. Applications needing all 7,788 CLDR likely subtags and 459 number locales can download prebuilt, SHA-256-verified `cldr48-core.bdat` / `cldr48-full.bdat` (+ `SHA256SUMS.txt`) from GitHub Releases (or generate them offline with `tools/cldrgen/cldrgen.py --profile full --out-bdat ...`) and load them with zero payload copying via `BlobProvider.from_bytes` (verified at `0` heap allocations by `@budget(max_heap_allocs: 0)`), then compose `provide { DataProvider.Blob(full_pack), Mf2Functions.Registry(reg), Localizer.CatalogWithProviders(locale, compiled) }` (or `Localizer.StaticWithData(locale)`, `CompiledCatalog.*_with_providers`, `CompiledMessage.*_with_providers`, `format_mf2*_with_providers`, and core `*_with_provider[_into]` formatters) so every number, currency, date/time, byte-unit, MF2, and catalog call resolves against `full.bdat` and custom `:ns:func` functions end-to-end. (Existing zero-effect APIs and `Localizer.Catalog` continue using baked core tables with zero breaking changes; `Localizer.CatalogWithFunctions` forwards `Mf2Functions` without requiring `DataProvider`.)
- **Global `localeCanonicalization.txt` (`963/1,773`):** `Locale.parse` covers all standard BCP 47 case/separator normalization, legacy language/script/region aliases (`iw` -> `he`, `in` -> `id`, `mo` -> `ro`, `tl` -> `fil`, `YU` -> `RS`, etc.), grandfathered tags, and Chinese implied script rules (`zh-CN` -> `zh-Hans-CN`). The remaining 810 rows test complex multi-subtag CLDR replacement rules (deprecated variant substitutions like `heploc` -> `alalc97`, `polytoni` -> `polyton`, and compound language-variant-region rewrites like `en_aaland` -> `en-AX` or `zh_guoyu_hakka_xiang` -> `hak`) intentionally omitted from the lean core alias table.

---

## 3. Unicode 18.0.0 BiDi Detection & HTML `<bdi>` Safety

- **Source:** Unicode 18.0.0 `DerivedBidiClass.txt` (SHA-256 `d9e23222522551348ea1ccfbb4f62efbf98982afb95840f8959c08ed992c5607`).
- **Coverage:** `TextDirection.detect` implements the UAX #9 P2/P3 first-strong directional heuristic (skipping balanced `FSI`/`LRI`/`RLI`..`PDI` isolate spans) with 100% exact `Bidi_Class=R|AL` bitsets across all 1,114,112 Unicode 18.0.0 code points (90 `u64` words = 720 B) and BMP `L` coverage (1,402 B), verified at **0 heap allocations** via `@budget(max_heap_allocs: 0)`.
- **HTML & Audit Parity:** `parts_to_html` and `CompiledMessage.format_html_into` lower `FSI`/`LRI`/`RLI`..`PDI` runs into semantic `<bdi>` / `<bdi dir="ltr">` / `<bdi dir="rtl">` elements while HTML-escaping text and auto-closing unbalanced spans. Explicit `{#bdi}...{/bdi}` is allowlisted (17 safe HTML tags), while raw BiDi control code points (`U+2066..U+2069`, `U+202A..U+202E`) embedded directly in catalog templates remain flagged by `CatalogAudit` as `TerminalHazard`.

---

## 4. Unicode 18.0.0 NFC, Casing, UAX #29 Segmentation & CLDR 48.2 / UCA 17.0.0 Collation

- **Upstream sources:**
  - Unicode `18.0.0` UCD: `NormalizationTest.txt` (SHA-256 `25a50d81...`), `SpecialCasing.txt` (SHA-256 `8538dea5...`), `WordBreakTest.txt` (SHA-256 `3dd70c07...`), `SentenceBreakTest.txt` (SHA-256 `84ca7516...`).
  - `unicode-org/cldr` tag `release-48-2` (`11299982335beb974c1c63c45265184e759c0f41`, UCA `17.0.0` `allkeys_CLDR.txt`): `CollationTest_CLDR_NON_IGNORABLE_SHORT.txt` (SHA-256 `7063c05a...`) and `CollationTest_CLDR_SHIFTED_SHORT.txt` (SHA-256 `51a2f9d9...`).
- **Pinned offline snapshots:**
  - Data IR: `tools/cldrgen/data/unicode18-cldr48-text-ir.json.gz` (SHA-256 `3f7844c47f172e2f9fb8fb1de248c1163b2da6487b7d67d4721f43658d46a1c2`).
  - Conformance vectors: `tools/conformancegen/data/unicode18-text-vectors.json.gz` (SHA-256 `b2c268ce9979d959b03e9acbb8e54f3aaf2b42c2aaf8e467bd4b47786d3247d1`).
- **Scope & Coverage:**
  - **Unicode 18.0.0 NFC Normalization (`text/normalize.blood`, backed by `std.text` UAX #15):** Complete canonical decomposition + CCC canonical ordering + canonical composition via `std.text.{combining_class, compose, decompose, mark_kind}` (including algorithmic Hangul `U+AC00..U+D7A3`) and zero-alloc ASCII / `< U+0300` fast paths (`@budget(max_heap_allocs: 0)`). The stratified `blood test` conformance suite evaluates **1,452/1,452** rows (`7,260` strings across `c1..c5`) directly in `caps: []` tests, and all **20,171/20,171** upstream `NormalizationTest.txt` rows (plus all `1,112,064` Unicode 18.0.0 scalars) pass `100.0%` (`normalize_nfc`, `normalize_nfc_into`, and `is_nfc`).
  - **Locale-Aware Case Mapping (`text/case_map.blood`):** All **120/120** official Unicode 18.0.0 `SpecialCasing.txt` rules (unconditional multi-code-point expansions such as `ß` -> `SS`, `ﬁ` -> `FI`, `ΐ` -> `Ϊ́`, plus Greek `Final_Sigma`, Lithuanian `After_Soft_Dotted` / `More_Above` / `After_I`, Turkish & Azerbaijani dotted/dotless `i`/`İ`/`ı`/`I`, and Dutch `IJ` titlecasing).
  - **UAX #29 Word & Sentence Segmentation (`text/word_segmenter.blood`, `text/sentence_segmenter.blood`):** **1,944/1,944** (`100.0%`) official `WordBreakTest.txt` vectors and **512/512** (`100.0%`) official `SentenceBreakTest.txt` vectors, returning zero-copy `(u64, u64)` byte spans, plus CLDR 48.2 sentence-break suppression tables (`de`, `en`, `es`, `fr`, `it`, `pt`, `ru`).
  - **UCA 17.0.0 / CLDR 48.2 Collation (`collation/`):** Complete CLDR root DUCET (`allkeys_CLDR.txt`, 38,787 single-CP mappings + contractions + expansions + NFD + implicit CJK/unassigned weights) plus CLDR language tailorings (`de` standard/`phonebk`/`search`, `sv`, `es` standard/`trad`, `fr`/`fr-CA`/`-u-kb`, `pl`, `cs`, `tr`/`az`, `da`/`nb`/`nn`/`no`, `fi`, `sk`, `lt`, `ro`, `ru`, `el`, `he`, `ja`, `zh` `pinyin`/`stroke`) and Section 15 `COLLATION_TAILORINGS` in zero-copy `.bdat` v1 packs. The stratified `blood test` conformance suite evaluates **3,000/3,000** Non-Ignorable and **3,000/3,000** Shifted pairs directly in `caps: []` tests, and the full upstream suites (**206,298/206,298** Non-Ignorable + **227,809/227,809** Shifted = **434,107/434,107**, `100.0%`) pass with zero failures.

---

## 5. Additional Standards Covered by Core & Companion Suites

| Standard / Specification | Scope | Verification |
|---|---|---|
| **BCP 47 / RFC 5646 & UTS #35 `-u-`** | Canonical subtag parsing (`Copy` inline `Language`/`Script`/`Region`), `-u-ca`/`co`/`hc`/`kb`/`kf`/`kn`/`ms`/`nu` extensions, `NonEmptyVec` script-safe fallback chains | [locale_tests.blood](../pkg/i18n/tests/locale_tests.blood), [verify_fuzz_phase2_tests.blood](../pkg/i18n/tests/verify_fuzz_phase2_tests.blood) |
| **RFC 9110 `Accept-Language` & RFC 4647** | Bounded header parsing (`q` in exact thousandths, `;q=0` exclusions), Lookup & Filtering negotiation, `i18n.http` `Vary` merging & open-redirect rejection | [negotiate_tests.blood](../pkg/i18n/tests/negotiate_tests.blood), [http_tests.blood](../pkg/i18n_http/tests/http_tests.blood) |
| **TMS & Interop Formats** | ARB (`@key` + typed `PlaceholderSpec`), XXE-immune OASIS XLIFF 2.0, GNU Gettext `.po`, SARIF `2.1.0` audit export, and `i18n.gen` compile-time codegen | [tms_formats_tests.blood](../pkg/i18n/tests/tms_formats_tests.blood), [i18n_gen_tests.blood](../pkg/i18n/tests/i18n_gen_tests.blood), [verify-codegen.sh](../scripts/verify-codegen.sh) |
| **IANA TZif & DST Disambiguation** | `ZonedDateTime` `Compatible`/`Earlier`/`Later`/`Reject` gap & fold resolution, overflow-safe `Timestamp` bounds, MF2 `:time:zoned` | [time_tests.blood](../pkg/i18n_time/tests/time_tests.blood), [mf2_zoned_tests.blood](../pkg/i18n_time/tests/mf2_zoned_tests.blood) |

---

## Reproducing Locally

```sh
python3 -B tools/conformancegen/conformancegen.py --check
python3 -B tools/cldrgen/cldrgen.py --check
blood test
./scripts/gate.sh
```
