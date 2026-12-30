<p align="center">
  <img src="assets/blood-i18n-mark.svg" alt="blood-i18n emblem" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Pure-Blood internationalization &amp; Unicode MessageFormat 2.0 for native and 0-import WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Exact 96-bit Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · 10.54 ns SIMD Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 Imports"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT License"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood scan"></a>
  <br>
  <a href="docs/CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Exact 96-bit Decimal"></a>
  <a href="docs/CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Production · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Why blood-i18n?</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#features">Features</a> ·
  <a href="docs/GUIDE.md">Guide</a> ·
  <a href="docs/ARCHITECTURE.md">Architecture</a> ·
  <a href="#examples">Examples</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="docs/CONFORMANCE.md">Conformance</a> ·
  <a href="#used-in-production">Production</a> ·
  <a href="#compatibility">Compatibility</a> ·
  <a href="#roadmap">Stability</a> ·
  <a href="#license">License</a>
</p>

<p align="center">
  <b>English</b> ·
  <a href="docs/i18n/README.es.md">Español</a> ·
  <a href="docs/i18n/README.zh-hans.md">简体中文</a> ·
  <a href="docs/i18n/README.hi.md">हिन्दी</a> ·
  <a href="docs/i18n/README.fr.md">Français</a> ·
  <a href="docs/i18n/README.de.md">Deutsch</a> ·
  <a href="docs/i18n/README.ja.md">日本語</a> ·
  <a href="docs/i18n/README.pt-br.md">Português (Brasil)</a> ·
  <a href="docs/i18n/README.nl.md">Nederlands</a> ·
  <a href="docs/i18n/README.ko.md">한국어</a> ·
  <a href="docs/i18n/README.pl.md">Polski</a> ·
  <a href="docs/i18n/README.it.md">Italiano</a> ·
  <a href="docs/i18n/README.ru.md">Русский</a> ·
  <a href="docs/i18n/README.tr.md">Türkçe</a> ·
  <a href="docs/i18n/README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Pure Blood 0.0.26 · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM Imports</b><br><sub><code>76 KB</code> core (<code>76,261</code> B) · <code>338 KB</code> full</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurals · 166 currencies · 48 units</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>A self-contained, production-proven internationalization workspace for Blood <code>0.0.26</code>: pure <code>caps: []</code> core <code>pkg/i18n</code> (BCP 47, CLDR v48, exact <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/Casing/UAX #29, full MF2, algebraic effects, XSS-safe HTML, TMS interop, and <code>i18n.gen</code> type-safe codegen) paired with 4 isolated companion bridges (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Why `blood-i18n`?

| Differentiator | Verified Engineering Proof |
|---|---|
| **Pure Blood `caps: []` &amp; 0-Import WASM** | Zero C++ ICU4C bindings, zero FFI, and zero `std.Unsafe`. Compiles with LTO tree-shaking to **`76,261` B** macOS / **`78,699` B** Ubuntu CI minimal core (`<= 90 KB`) and **`338,190` B** macOS / **`347,867` B** Ubuntu CI full interactive probe (`<= 360 KB`) with **`0` host imports**. |
| **Exact 96-bit `Decimal` Arithmetic** | Every number, percentage, measurement unit, and ISO 4217 currency (all **166** active currencies, 0/2/3/4 minor units) runs on exact `decimal.Decimal` and `std.i64.unsigned_abs` with zero IEEE-754 floating-point drift. |
| **Blood-Native Algebraic Effects** | Decouple business logic (`needs { i18n.Localizer }`) from data (`DataProvider.Baked` / zero-copy `DataProvider.Blob`), custom `:ns:func` formatters (`service Mf2Functions`), and QA pseudolocalization (`Localizer.Pseudo(.EnXa \| .ArXb)`) with zero catalog cloning. |
| **Compile-Time Type Safety (`i18n.gen`)** | Compile JSON, ARB, XXE-immune XLIFF 2.0, and Gettext `.po` catalogs into infallible Blood functions so `blood check` rejects missing keys or wrong placeholder types and `blood lint --dead` prunes unused keys automatically. |
| **100.0% Official Unicode Conformance** | **461/461 (100.0%, `0` exclusions)** on the official Unicode MF2 WG `LDML48.2` suite, **100.0%** Unicode 18.0.0 NFC (`1,452/1,452` in `blood test`, `20,171/20,171` full upstream), **100.0%** CLDR v48 plurals/currencies, `SpecialCasing`, UAX #29 Word/Sentence Break, and UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Sub-15 ns Hot Paths &amp; Zero-Alloc Writers** | **`10.54 ns`** SIMD ASCII `Collator`, **`12.06-14.10 ns`** 6-form/cardinal plurals, **`31.39 ns`** `DataProvider.Baked`, and **`33.09-39.24 ns`** Indian numbers &amp; ISO 4217 currencies (`-O3`), guarded by **`29`** `@budget(max_heap_allocs: 0)` tests. |
| **Prebuilt GitHub Release `.bdat` Packs** | Ship lean baked core tables by default or download deterministic, SHA-256-verified `cldr48-core.bdat` (`3.9 MiB`) and `cldr48-full.bdat` (`5.9 MiB`, 459 number locales &amp; 7,788 likely subtags) + `SHA256SUMS.txt` from [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) and mount zero-copy via `BlobProvider.from_bytes`. |
| **Production-Proven at Scale** | Powers [**Tiny Blood**](https://tinyblood.com/) across **15 languages** and **180 localized server-rendered routes** from a single pure-Blood codebase. |

---

<a id="quick-start"></a>
## 30-Second Quick Start

Add `blood-i18n` in `package.blood` and lock dependencies with `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n" }
        }
    ]
}
```

Optional first-party companion packages live in `pkg/i18n_*` in the same workspace. Downstream `.Git` consumers importing `i18n.time`, `i18n.http`, `i18n.ui`, or `i18n.tui` authorize companion and transitive capability &amp; FFI edges in their root `grants:` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), whereas core `i18n` requires zero `caps` and zero `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compile a `Catalog` once and scope `service i18n.Localizer` with `Localizer.Catalog` (or borrow via `Translator.from_compiled`) to format MF2 rich HTML with automatic BiDi `<bdi>` isolation, exact currencies, byte units, and RTL checks with zero catalog cloning:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR, i18n.CurrencyOptions.default())
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false for de-DE, true for ar-SA / he
}
```

Need all 459 CLDR number locales and 7,788 likely subtags? Download prebuilt `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` from GitHub Releases and mount them zero-copy with `BlobProvider.from_bytes` -- see [docs/GUIDE.md](docs/GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## What It Does

| Area | Capabilities | Modules |
|---|---|---|
| **CLDR v48 Data &amp; `DataProvider`** | Offline SHA-256-pinned CLDR `48.2.3` tables (`BakedProvider` lean core + zero-copy 16-section `BlobProvider.from_bytes` `.bdat` v1 packs published on GitHub Releases) and pure `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | Inline `Copy` subtags (`Language`, `Script`, `Region`), canonical `-u-` extensions (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` fallback chains, CLDR likely subtags &amp; aliases, 37-script RTL, zero-alloc Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP &amp; POSIX Negotiation** | Bounded RFC 9110 `Accept-Language` parser (`q` in exact thousandths, `;q=0` exclusions), RFC 4647 Lookup &amp; Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` detection. | `locale/negotiate.blood`, `i18n.blood` |
| **6-Form CLDR Plurals &amp; Ranges** | Exact cardinal (224 locales), ordinal (108 locales), and plural-range (91 locales) rules across `Zero`, `One`, `Two`, `Few`, `Many`, `Other` on `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Full MF2, Compiled IR &amp; `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, custom `:ns:func` (`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, diagnostic `FormatResult`, automatic `FSI`..`PDI` &amp; `<bdi>` isolation, pre-compiled `CompiledMessage`, XSS-safe `html.Html` (17 allowlisted tags). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Exact Numbers, 166 Currencies &amp; Ranges** | 96-bit `decimal.Decimal` formatting (Western `3,3` &amp; Indian `3,2`), 5 numbering systems (`latn`, `arab`, `arabext`, `deva`, `beng`), zero-alloc `*_into` &amp; `parse_decimal`, all 166 active ISO 4217 currencies + 255 region defaults, `Standard`/`Accounting` styles, localized number/currency/percent/unit ranges, and `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Units, Durations, Dates, Skeletons &amp; Names** | 8-domain CLDR `MeasureUnit` (48 units + compound `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC bytes, `std.time` dates with `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, etc.), date/time ranges, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR lists, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Collation, NFC, Case Mapping &amp; Segmentation** | Pure-Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 strengths, tailorings, numeric, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII fast path), Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, zero-alloc ASCII/`< U+0300` fast path, 100% `NormalizationTest.txt`), locale-aware `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), and zero-copy UAX #29 `WordSegmenter` (`is_word_like`) + CLDR-suppressed `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | Pure `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` budgeting, `CompiledCatalog`, zero-clone `Translator`, ARB / XXE-immune XLIFF 2.0 / Gettext `.po` loaders &amp; exporters (`KeyMetadata`, `PlaceholderType`), and `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Compile-Time `i18n.gen` Codegen** | Pure-Blood (`caps: []`) type-safe Blood message code generator (`generate_from_catalog`, `generate_from_sources`) emitting infallible, `lexicon: true`-clean functions with compile-time checked keys/types and dead-key detection via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Companion Packages (`pkg/i18n_*`)

| Package | Path &amp; `caps` | Capabilities |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` with `Disambiguation` gap/fold rules), `load_zone` / `load_zone_from_dir` TZif loading, localized zone display names (`ZoneNameStyle`), and MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (URL prefix with `//` &amp; `/\` open-redirect guard, cookie, `Accept-Language`), `Content-Language` &amp; `Vary` header merging, `HreflangLink` tags, `with_request_translator` / `with_static_translator` / `handle_localized` (passing `RequestLocale` + `i18n.Translator`), and `layer LocalizedHeadersApp` (plus `provide { i18n.Localizer.Catalog(...) }` directly in route handlers). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | `MessagePart` to `ui.tokens.RichDoc` (`RichStylePalette`), `ui.View` RTL layout mirroring (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href`, and `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Hardened ANSI SGR + OSC 8 rendering (`parts_to_ansi`), `std.text.escape_term_hazards` scrubbing (`sanitize_terminal_text`), strict `sanitize_link_url`, and `tui.View` RTL helpers (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Runnable Examples

Every example is standalone Blood `0.0.26` code verified in an isolated workspace by `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Example | Demonstrates |
|---|---|
| [`examples/01_quickstart.blood`](examples/01_quickstart.blood) | Scoped `Translator`, JSON catalog loading, localized messages, `.EUR` minor units, byte sizes, RTL check. |
| [`examples/02_http_negotiation.blood`](examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](examples/03_mf2_rich_text.blood) | MF2 `.input` + multi-selector `.match`, `{#bold}` / `{#link}` `MessagePart` spans, XSS `javascript:` URL scrubbing. |
| [`examples/04_numbers_currency_dates.blood`](examples/04_numbers_currency_dates.blood) | Indian `3,2` grouping, `parse_decimal` (`de-DE`), `.Accounting` `USD`, relative `yesterday`, civil date, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](examples/05_json_catalog_audit.blood) | Nested `Catalog.from_json` + `CatalogAudit` catching Polish `MissingPluralBranch` vs clean 4-form catalog. |
| [`examples/06_localizer_service_pseudo.blood`](examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` with `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`, and `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, custom `:acme:badge` via `FunctionRegistry`, and automatic BiDi `<bdi>` isolation. |
| [`examples/08_units_collation_casing_segments.blood`](examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` + plural widths), `DurationFormat`, currency/date ranges, `DateSkeleton`, `Collator` (`sv`, numeric, `contains`), `tr`/`el`/`nl`/`de` casing, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](examples/09_http_middleware.blood) | `i18n.http` request negotiation (URL prefix + cookie + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML tags, and per-request `Localizer` in `http.Router`. |
| [`examples/10_zoned_datetime.blood`](examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` TZif loading via `MemFs`, DST gap civil resolution, localized zone names, exemplar cities, and MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](examples/11_i18n_gen_tms.blood) | End-to-end `i18n.gen` compile-time codegen + ARB / XLIFF 2.0 / Gettext `.po` TMS workflow with `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View` RTL mirroring + interactive links) and `i18n.tui` (hardened ANSI SGR/OSC 8 + `tui.TestApp` + terminal hazard scrubbing). |

---

<a id="benchmarks"></a>
## Measured Performance

Measured on Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`, peak RSS `2.4-3.1 MiB`):

| Benchmark | Workload | Median (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII fast path (0 allocs) | `10.54` | `10.71` |
| `i18n.bench_plural_arabic_slovenian` | 6-form Arabic + Slovenian + Lithuanian plurals (0 allocs) | `12.06` | `12.79` |
| `i18n.bench_plural_cardinal` | Polish + Russian + French cardinal plurals (0 allocs) | `14.10` | `14.83` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 allocs) | `25.45` | `31.63` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + range + currency + month | `31.39` | `32.08` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Indian `3,2` grouping (0 allocs) | `33.09` | `34.28` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 allocs) | `39.24` | `41.03` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` on `"1.234.567,89"` in `de-DE` (0 allocs) | `39.45` | `40.78` |
| `i18n.bench_parse_decimal_arab` | Eastern Arabic (`ar-SA`) digit normalization + `parse_decimal` | `46.53` | `47.77` |
| `i18n.bench_compiled_message_plural_html` | Pre-compiled ICU1 plural + XSS-safe HTML `*_into` (0 allocs) | `80.21` | `83.23` |
| `i18n.bench_translator_from_compiled` | Zero-clone `Translator.from_compiled` + `html_into` | `88.71` | `93.07` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` fallback (`es-MX` to `es`) + `html_into` | `121.7` | `127.0` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `123.0` | `126.2` |
| `i18n.bench_locale_parse` | 3 BCP 47 locale tags canonicalized (`Copy` subtags) | `127.5` | `136.1` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short` + `Digital` styles (0 allocs) | `127.9` | `131.5` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `138.3` | `147.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Pre-compiled MF2 `:datetime` + automatic `<bdi>` `html_into` | `151.9` | `156.9` |
| `i18n.bench_format_measure_into` | `format_measure_into` simple + compound `Per` units (0 allocs) | `157.5` | `162.6` |
| `i18n.bench_compiled_mf2_match_markup` | Pre-compiled MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `174.5` | `177.0` |
| `i18n.bench_format_ranges_into` | Localized currency + date + measure `*_range_into` (0 allocs) | `219.1` | `223.8` |
| `i18n.bench_case_map_locale_into` | Locale-aware `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `271.2` | `283.1` |
| `i18n.bench_format_message_plural_html` | Interpreted ICU1 plural + XSS-safe `html.Html` | `330.7` | `337.1` |
| `i18n.bench_negotiate_lookup` | 5-entry `Accept-Language` across 15 locales | `374.7` | `390.9` |
| `i18n.bench_catalog_from_json` | Nested JSON catalog parse &amp; `SecureMap` flatten | `714.4` | `730.4` |
| `i18n.bench_catalog_from_arb` | ARB catalog parse + `@key` metadata extraction | `945.9` | `976.0` |
| `i18n.bench_mf2_match_markup` | Interpreted MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,144.7` | `1,219.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + tailoring, 0 allocs) | `1,321.9` | `1,340.0` |
| `i18n.bench_segmenter_word_sentence` | Zero-copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,445.7` | `1,533.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` catalog parse | `1,572.5` | `1,623.5` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 allocs) | `3,008.3` | `3,201.9` |
| `i18n.bench_i18n_gen_codegen` | End-to-end `i18n.gen` ARB/XLIFF/PO catalog analysis &amp; emit | `12,663` | `12,899` |

---

<a id="used-in-production"></a>
## Used in Production

[**Tiny Blood**](https://tinyblood.com/) runs `blood-i18n` in production to power a zero-storage, privacy-first image compression studio and CLI across **15 languages** and **180 localized server-rendered HTML routes**, handling HTTP `Accept-Language` negotiation, localized API error responses, client dictionaries, CLDR plurals, and byte/number/currency formatting from a single pure-Blood codebase.

---

<a id="compatibility"></a>
## Compatibility &amp; Verification

- **Toolchain &amp; Targets:** Built for Blood `0.0.26`; verified on native macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), the Blood VM, and mechanically verified 0-import `wasm32-unknown-unknown` (`76,261` B macOS / `78,699` B Ubuntu CI minimal core vs `90,000` B budget; `338,190` B macOS / `347,867` B Ubuntu CI full probe vs `360,000` B budget via `./scripts/verify-wasm.sh`).
- **Standards Conformance:** Mechanically verified offline against official Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100.0%**, `0` exclusions), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** stratified in `blood test`, `20,171/20,171` full upstream), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinal, **1,174/1,174** ordinal, **441/441** plural ranges, **166/166** ISO 4217 currencies, **37/37** core number symbols, **452/452** core `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`), and CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted stratified in `blood test`, `434,107/434,107` full upstream); see [docs/CONFORMANCE.md](docs/CONFORMANCE.md).
- **Security, Hardening &amp; DoS Bounds:** Enforces strict input byte, nesting depth, branch, declaration, catalog key, TMS/codegen, `MAX_DATA_BLOB_BYTES`, and `std.SecureMap` `capacity_bytes` caps using overflow-safe arithmetic (`a > limit || b > limit - a`), plus XXE-immune XLIFF 2.0 parsing and hardened companion security controls; verified across **34/34** 10s/target coverage-guided VM fuzzers, `225/225` dev tests, `191/191` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)` guards, `750/750` `pub` items + `708/708` `pub` fields/variants/ops (`scripts/arch_docs.py`), and `32/32` sensor regression tests; see [SECURITY.md](SECURITY.md).
- **Documentation &amp; Verification Suite:** Read [docs/GUIDE.md](docs/GUIDE.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), or reproduce locally:

```sh
./scripts/gate.sh                      # 8-stage gate: harness, arch, sensors, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 examples + core/full/subset BDAT E2E, codegen, dual 0-import wasm32
blood test --fuzz 10s --tag fuzz       # Coverage-guided VM fuzzing across 34 fuzz targets
blood test --asan --skip-tag fuzz      # Native AddressSanitizer suite (191/191)
blood test --ubsan --skip-tag fuzz     # Native UndefinedBehaviorSanitizer suite (191/191)
blood bench --samples 10               # Statistical microbenchmarks (-O3, 31 benches)
```

---

<a id="roadmap"></a>
## Stability &amp; Roadmap (`v1.2.1`)

`blood-i18n` `v1.2.1` delivers a clean, zero-drift SemVer `1.x` patch release on top of `v1.2.0`'s 2x-6.7x hot-path performance recovery (`10.54 ns` SIMD Collator, `12.06-14.10 ns` 6-form/cardinal plurals, `31.39 ns` `DataProvider.Baked`), pure-Blood Unicode 18.0.0 NFC lifting official MF2 WG conformance to **461/461 (100.0%, `0` exclusions)**, `76,261` B macOS / `78,699` B Linux minimal core and `338,190` B macOS / `347,867` B Linux full 0-import WASM, automated deterministic `.bdat` + `SHA256SUMS.txt` GitHub Releases, mechanical 100% `///` docstring enforcement (`750/750` `pub` items + `708/708` `pub` fields/variants/ops via `scripts/arch_docs.py`), `0` `lexicon: true` &amp; `--dead` lint findings, `34/34` fuzz targets, and 4 hardened companion bridges (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) while keeping core `pkg/i18n` strictly `caps: []` and 0-import WASM.

> [!NOTE]
> **SemVer `1.0.0` Stability Commitment:** Public APIs across `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui`, and `i18n.tui` follow [Semantic Versioning](https://semver.org/) for all `1.x` releases, while toolchain pins track upstream Blood `0.0.x` releases. See [docs/ROADMAP.md](docs/ROADMAP.md) for post-`1.0` direction.

---

<a id="license"></a>
## Contributing &amp; License

Contributions are welcome. Please read [docs/GUIDE.md](docs/GUIDE.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/CONFORMANCE.md](docs/CONFORMANCE.md), [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md), and [CHANGELOG.md](CHANGELOG.md) before opening a pull request.

If `blood-i18n` helps your Blood project, consider starring the repo or [sponsoring development on GitHub](https://github.com/sponsors/FernandoX7).

Licensed under the [MIT License](LICENSE).
