<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n embleem" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Puur-Blood internationalisatie &amp; Unicode MessageFormat 2.0 voor native en 0-import WebAssembly</b><br>
  <i>Nul FFI · Nul <code>std.Unsafe</code> · <code>caps: []</code> · Exacte 96-bits Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · 10,97 ns SIMD Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Nul FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 imports"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT-licentie"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood scan"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Exacte 96-bits Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Productie · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Waarom blood-i18n?</a> ·
  <a href="#quick-start">Snelstart</a> ·
  <a href="#features">Functionaliteit</a> ·
  <a href="../GUIDE.md">Gids</a> ·
  <a href="../ARCHITECTURE.md">Architectuur</a> ·
  <a href="#examples">Voorbeelden</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="../CONFORMANCE.md">Conformiteit</a> ·
  <a href="#used-in-production">Productie</a> ·
  <a href="#compatibility">Compatibiliteit</a> ·
  <a href="#roadmap">Stabiliteit</a> ·
  <a href="#license">Licentie</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <a href="./README.de.md">Deutsch</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.pt-br.md">Português (Brasil)</a> ·
  <b>Nederlands</b> ·
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.pl.md">Polski</a> ·
  <a href="./README.it.md">Italiano</a> ·
  <a href="./README.ru.md">Русский</a> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Puur Blood 0.0.28 · Nul <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM-imports</b><br><sub><code>73 KB</code> kern (<code>73,188</code> B) · <code>333 KB</code> volledig</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 meervouden · 166 valuta · 48 eenheden</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Een zelfstandige, in productie bewezen internationalisatie-workspace voor Blood <code>0.0.28</code>: pure <code>caps: []</code>-kern <code>pkg/i18n</code> (BCP 47, CLDR v48, exacte <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/casing/UAX #29, volledig MF2, algebraïsche effecten, XSS-veilige HTML, TMS-interop en typeveilige <code>i18n.gen</code>-codegen) samen met 4 geïsoleerde uitbreidingspakketten (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Waarom `blood-i18n`?

| Onderscheidend punt | Geverifieerd technisch bewijs |
|---|---|
| **Puur Blood `caps: []` &amp; 0-import WASM** | Geen C++ ICU4C-bindings, nul FFI en nul `std.Unsafe`. Compileert met LTO tree-shaking naar **`73,188` B** macOS / **`75,669` B** Ubuntu CI voor de minimale kern (`<= 90 KB`) en **`333,313` B** macOS / **`342,277` B** Ubuntu CI voor de volledige probe (`<= 360 KB`) met **`0` host-imports**. |
| **Exacte 96-bits `Decimal`-rekenkunde** | Alle getallen, percentages, maateenheden en ISO 4217-valuta (alle **166** actieve valuta, 0/2/3/4 decimalen) draaien op exacte `decimal.Decimal` en `std.i64.unsigned_abs` zonder IEEE-754 floating-point afwijking. |
| **Blood-native algebraïsche effecten** | Scheid domeinlogica (`needs { i18n.Localizer }` met Blood `0.0.28` `service`-standaardparameters) van data (`DataProvider.Baked` / zero-copy `DataProvider.Blob`), eigen `:ns:func`-formatters (`service Mf2Functions`) en QA-pseudolokalisatie (`Localizer.Pseudo(.EnXa \| .ArXb)`) zonder catalogi te klonen. |
| **Compile-time typeveiligheid (`i18n.gen`)** | Compileer JSON-, ARB-, XXE-immune XLIFF 2.0- en Gettext `.po`-catalogi naar onfeilbare Blood-functies zodat `blood check` ontbrekende sleutels of foute typen blokkeert en `blood lint --dead` ongebruikte sleutels vindt. |
| **100,0% officiële Unicode-conformiteit** | **461/461 (100,0%, `0` uitzonderingen)** op de officiële Unicode MF2 WG `LDML48.2`-suite, **100,0%** op `std.text`-gebaseerde Unicode 18.0.0 NFC (`1,452/1,452` in `blood test`, `20,171/20,171` volledig, `900.3 ns`), **100,0%** op CLDR v48 meervouden/valuta, `SpecialCasing`, UAX #29 Word/Sentence Break en UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Sub-15 ns hot paths &amp; zero-alloc writers** | **`10.97 ns`** SIMD ASCII `Collator`, **`12.65-14.44 ns`** 6-vorm/kardinale meervouden, **`27.56 ns`** Duitse `parse_decimal` en **`34.19-37.85 ns`** Indiase getallen, `DataProvider.Baked` &amp; ISO 4217-valuta (`-O3`), bewaakt door **`29`** `@budget(max_heap_allocs: 0)`-guards. |
| **Kant-en-klare GitHub Release `.bdat`-pakketten** | Standaard compact ingebakken of download SHA-256-geverifieerde `cldr48-core.bdat` (`3,9 MiB`) en `cldr48-full.bdat` (`5,9 MiB`, 459 nummerlocales &amp; 7.788 likely subtags) + `SHA256SUMS.txt` van [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) en laad ze zero-copy via `BlobProvider.from_bytes`. |
| **Bewezen in productie op schaal** | Draait [**Tiny Blood**](https://tinyblood.com/) in **15 talen** en **180 server-rendered gelokaliseerde routes** vanuit een enkele pure-Blood codebase. |

---

<a id="quick-start"></a>
## 30-seconden snelstart

Voeg `blood-i18n` toe in `package.blood` en vergrendel afhankelijkheden met `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.28"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n" }
        }
    ]
}
```

Optionele officiële uitbreidingspakketten staan in `pkg/i18n_*` binnen dezelfde workspace. `.Git`-gebruikers die `i18n.time`, `i18n.http`, `i18n.ui` of `i18n.tui` gebruiken autoriseren transitieve capabilities en FFI in hun root `grants:` met expliciete `source: .Blood` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), terwijl de kern `i18n` nul `caps` en nul `grants` vraagt:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compileer een `Catalog` eenmalig en lever `service i18n.Localizer` via `Localizer.Catalog` (of leen via `Translator.from_compiled`) om MF2 rich HTML met automatische `<bdi>`-isolatie, exacte valuta, byte-eenheden en RTL-controles zonder klonen en met Blood `0.0.28` `service`-standaardparameters te renderen:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // standaardparameter CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false voor de-DE, true voor ar-SA / he
}
```

Alle 459 CLDR-nummerlocales en 7.788 likely subtags nodig? Download `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` van GitHub Releases en laad ze zero-copy via `BlobProvider.from_bytes` -- zie [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Wat het doet

| Domein | Mogelijkheden | Modules |
|---|---|---|
| **CLDR v48 data &amp; `DataProvider`** | Offline SHA-256-gepinde CLDR `48.2.3`-tabellen (`BakedProvider` slanke kern + zero-copy 16-secties `BlobProvider.from_bytes` `.bdat` v1-pakketten op GitHub Releases) en pure `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | Inline `Copy`-subtags (`Language`, `Script`, `Region`), canonieke `-u-`-extensies (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec`-fallbackketens, CLDR likely subtags &amp; aliassen, 37-schrift RTL, zero-alloc Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP- &amp; POSIX-onderhandeling** | Begrensde RFC 9110 `Accept-Language`-parser (`q` in exacte duizendsten, `;q=0`-uitsluitingen), RFC 4647 Lookup &amp; Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG`-detectie. | `locale/negotiate.blood`, `i18n.blood` |
| **6-vorms CLDR-meervouden &amp; bereiken** | Exacte kardinale (224 locales), ordinale (108 locales) en meervoudsbereikregels (91 locales) over `Zero`, `One`, `Two`, `Few`, `Many`, `Other` op `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Volledig MF2, IR &amp; `<bdi>` HTML** | LDML Deel 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, eigen `:ns:func` (`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, diagnostische `FormatResult`, automatische `FSI`..`PDI`- &amp; `<bdi>`-isolatie, voorgecompileerde `CompiledMessage`, XSS-veilige `html.Html` (17 toegestane tags). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Exacte getallen, 166 valuta &amp; bereiken** | 96-bits `decimal.Decimal`-opmaak (westerse `3,3` &amp; Indiase `3,2` groepering), 5 cijfersystemen (`latn`, `arab`, `arabext`, `deva`, `beng`), zero-alloc `*_into` &amp; `parse_decimal`, alle 166 actieve ISO 4217-valuta + 255 regiostandaarden, `Standard`/`Accounting`-stijlen, gelokaliseerde bereiken en `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Eenheden, duren, data &amp; namen** | 8-domein CLDR `MeasureUnit` (48 eenheden + samengesteld `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC-bytes, `std.time`-data met `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` enz.), datum-/tijdbereiken, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR-lijsten, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Sortering, NFC, hoofdletters &amp; segmentatie** | Puur-Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 niveaus, taalaanpassingen, numeriek sorteren, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII fast path), `std.text`-gebaseerde Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, zero-alloc ASCII/`< U+0300` fast path, `900.3 ns`, 100% `NormalizationTest.txt`), taalgevoelige `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), en zero-copy UAX #29 `WordSegmenter` (`is_word_like`) + CLDR-onderdrukte `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | Pure `service i18n.Localizer` met standaardparameters (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes`-budget, `CompiledCatalog`, zero-clone `Translator`, ARB / XXE-immune XLIFF 2.0 / Gettext `.po` loaders &amp; exporters (`KeyMetadata`, `PlaceholderType`) en `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Compile-time `i18n.gen`-codegen** | Pure-Blood (`caps: []`) typeveilige codegenerator (`generate_from_catalog`, `generate_from_sources`) voor onfeilbare `lexicon: true`-schone functies met statische sleutel-/typecontrole en detectie van dode sleutels via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Uitbreidingspakketten (`pkg/i18n_*`)

| Pakket | Pad &amp; `caps` | Mogelijkheden |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` met `Disambiguation` voor DST-sprongen/overlappen), TZif-laden via `load_zone` / `load_zone_from_dir`, gelokaliseerde zonenamen (`ZoneNameStyle`) en MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (URL-prefix met `//`- &amp; `/\`-open-redirectbescherming, cookie, `Accept-Language`), `Content-Language` &amp; `Vary`-header samenvoegen, `HreflangLink`-tags, `with_request_translator` / `with_static_translator` / `handle_localized` en `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, nul C/FFI) | `MessagePart` naar `ui.tokens.RichDoc` (`RichStylePalette`), `ui.View` RTL-spiegeling (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), geharde gelokaliseerde `ui.Alert`-dialogen (`localized_alert`, `localizer_alert`), `safe_link_href` en `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Geharde ANSI SGR + OSC 8 rendering (`parts_to_ansi`), `std.text.escape_term_hazards`-filtering (`sanitize_terminal_text`), strikte `sanitize_link_url` en `tui.View` RTL-helpers (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Uitvoerbare voorbeelden

Elk voorbeeld is zelfstandige Blood `0.0.28`-code die geïsoleerd wordt getest door `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Voorbeeld | Demonstreert |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Scoped `Translator`, JSON-catalogus, gelokaliseerde berichten, `.EUR`-centen, bytegroottes, RTL-check. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + multi-selector `.match`, `{#bold}` / `{#link}` `MessagePart`-spans, XSS-strippen van `javascript:`-URL's. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Indiase `3,2`-groepering, `parse_decimal` (`de-DE`), `.Accounting` `USD`, relatief `yesterday`, kalenderdatum, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Geneste `Catalog.from_json` + `CatalogAudit` die Poolse `MissingPluralBranch` opspoort vs schone 4-vorm catalogus. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` met `Localizer.Catalog`, Blood `0.0.28` `service`-standaardparameters, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` en `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, eigen `:acme:badge` via `FunctionRegistry` en automatische `<bdi>`-isolatie. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` + meervouden), `DurationFormat`, valuta-/datumbereiken, `DateSkeleton`, `Collator` (`sv`, numeriek, `contains`), `tr`/`el`/`nl`/`de`-casing, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http`-verzoekonderhandeling (URL-prefix + cookie + `Accept-Language`), `Content-Language` / `Vary`, `hreflang`-HTML-tags en per-request `Localizer` in `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` TZif-laden via `MemFs`, DST-sprongoplossing, gelokaliseerde zonenamen, voorbeeldsteden en MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | End-to-end `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` TMS-workflow met `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View` RTL-spiegeling + geharde gelokaliseerde `ui.Alert` + interactieve links) en `i18n.tui` (geharde ANSI SGR/OSC 8 + `tui.TestApp` + terminalfiltering). |

---

<a id="benchmarks"></a>
## Gemeten prestaties

Gemeten op Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, piek RSS `2.5-3.1 MiB`):

| Benchmark | Workload | Mediaan (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII fast path (0 allocs) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6-vorm Arabisch + Sloveens + Litouws meervouden (0 allocs) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Pools + Russisch + Frans kardinale meervouden (0 allocs) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` op `"1.234.567,89"` in `de-DE` (0 allocs) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 allocs) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Indiase `3,2`-groepering (0 allocs) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` meervoud + bereik + valuta + maand | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Oost-Arabische (`ar-SA`) cijfernormalisatie + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 allocs) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Voorgecompileerd ICU1-meervoud + XSS-veilige HTML `*_into` (0 allocs) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | Zero-clone `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3 BCP 47-localetags genormaliseerd (`Copy`-subtags) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog`-fallback (`es-MX` naar `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short`- + `Digital`-stijl (0 allocs) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Voorgecompileerde MF2 `:datetime` + automatische `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` enkelvoudige + samengestelde `Per`-eenheden (0 allocs) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | Voorgecompileerde MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Gelokaliseerde valuta-, datum- en eenheidsbereiken `*_range_into` (0 allocs) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | Taalbewuste `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Geïnterpreteerd ICU1-meervoud + XSS-veilige `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` met 5 items tegen 15 locales | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Geneste JSON-catalogus parsen &amp; `SecureMap`-flattening | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` via `std.text` UAX #15 (0 allocs) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB-catalogus parsen + `@key`-metadata-extractie | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | Geïnterpreteerde MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + tailoring, 0 allocs) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | Zero-copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0- + Gettext `.po`-catalogus parsen | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | End-to-end `i18n.gen` ARB/XLIFF/PO-analyse &amp; codegeneratie | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Gebruikt in productie

[**Tiny Blood**](https://tinyblood.com/) draait `blood-i18n` in productie voor een privacygerichte beeldcompressiestudio zonder opslag en CLI in **15 talen** en **180 server-rendered gelokaliseerde HTML-routes**, inclusief HTTP `Accept-Language`-onderhandeling, gelokaliseerde API-foutmeldingen, clientwoordenboeken, CLDR-meervouden en byte-/getal-/valutaopmaak vanuit een enkele pure-Blood codebase.

---

<a id="compatibility"></a>
## Compatibiliteit &amp; verificatie

- **Toolchain &amp; doelen:** Gebouwd voor Blood `0.0.28`; geverifieerd op native macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), de Blood VM en mechanisch geverifieerde 0-import `wasm32-unknown-unknown` (`73,188` B macOS / `75,669` B Ubuntu CI minimale kern vs `90,000` B budget; `333,313` B macOS / `342,277` B Ubuntu CI volledige probe vs `360,000` B budget via `./scripts/verify-wasm.sh`).
- **Standaardconformiteit:** Offline mechanisch geverifieerd tegen officiële Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100,0%**, `0` uitzonderingen), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** in `blood test`, `20,171/20,171` volledig), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** kardinaal, **1,174/1,174** ordinaal, **441/441** meervoudsbereiken, **166/166** ISO 4217-valuta, **37/37** kern-getalsymbolen, **452/452** kern-`likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) en CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted in `blood test`, `434,107/434,107` volledig); zie [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Beveiliging &amp; DoS-grenzen:** Handhaaft strikte invoer-, diepte-, tak-, declaratie-, sleutel-, TMS/codegen-, `MAX_DATA_BLOB_BYTES`- en `std.SecureMap` `capacity_bytes`-limieten met overflow-veilige rekenkunde (`a > limit || b > limit - a`), XXE-immune XLIFF 2.0-parsing en geharde uitbreidingspakketten (inclusief `ui.Window.show_alert`-veilige `localized_alert`/`localizer_alert`); geverifieerd over **35/35** 10s VM-fuzzers (`837,930` cases, `0` traps), `229/229` dev-tests, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)`-guards, `752/752` `pub`-items + `708/708` velden/varianten/ops (`scripts/arch_docs.py`) en `35/35` sensortests; zie [SECURITY.md](../../SECURITY.md).
- **Documentatie &amp; verificatiesuite:** Lees [docs/GUIDE.md](../GUIDE.md) en [docs/ARCHITECTURE.md](../ARCHITECTURE.md), of reproduceer lokaal:

```sh
./scripts/gate.sh                      # 8-staps gate: harness, architectuur, sensoren, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 voorbeelden + core/full/subset BDAT E2E, codegen, dubbele 0-import wasm32
blood test --fuzz 10s --tag fuzz       # Coverage-gestuurde VM-fuzzing op 35 doelen
blood test --asan --skip-tag fuzz      # Native AddressSanitizer-suite (194/194)
blood test --ubsan --skip-tag fuzz     # Native UndefinedBehaviorSanitizer-suite (194/194)
blood bench --samples 10               # Statistische microbenchmarks (-O3, 31 benchmarks)
```

---

<a id="roadmap"></a>
## Stabiliteit &amp; roadmap (`v1.3.1`)

`blood-i18n` `v1.3.1` voegt geharde URL-hostvalidatie in `scripts/markdown_links.py` toe (`35/35` sensortests, lost CodeQL CWE-20 op) bovenop volledige **Blood `0.0.28`**-ondersteuning (100% SemVer achterwaarts compatibel met `v1.0.0`--`v1.3.0`): `service`-standaardparameters op `Localizer`, `localizer_*`, `Translator` en `DataProvider`, pure `caps: []` geharde gelokaliseerde `ui.Alert`-builders in `i18n.ui`, en volledige `std.text`-consolidatie voor Unicode 18.0.0 UAX #15 (`-30,069` B dubbele tabellen, `normalize_nfc_into` **3,34x** sneller op `900.3 ns`, 0-import WASM verkleind naar **`73,188` B** macOS / **`75,669` B** Linux minimale kern &amp; **`333,313` B** macOS / **`342,277` B** Linux volledig [`17,723` B Linux-ruimte]), met **461/461 (100,0%, `0` uitzonderingen)** MF2 WG, automatische deterministische `.bdat` + `SHA256SUMS.txt` GitHub Releases, `752/752` `pub`-items + `708/708` velden/varianten/ops (`scripts/arch_docs.py`), `0` `lexicon: true`- &amp; `--dead`-bevindingen, `35/35` fuzz-doelen en 4 geharde uitbreidingspakketten (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) met een strikt pure `pkg/i18n` `caps: []`.

> [!NOTE]
> **SemVer `1.0.0`-stabiliteitsbelofte:** Publieke API's in `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` en `i18n.tui` volgen [Semantic Versioning](https://semver.org/) voor alle `1.x`-releases, terwijl toolchain-pins upstream Blood `0.0.x`-releases volgen. Zie [docs/ROADMAP.md](../ROADMAP.md) voor de koers na `1.0`.

---

<a id="license"></a>
## Bijdragen &amp; licentie

Bijdragen zijn welkom. Lees [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) en [CHANGELOG.md](../../CHANGELOG.md) voordat je een pull request opent.

Als `blood-i18n` je Blood-project helpt, geef de repository gerust een ster of [sponsor de ontwikkeling op GitHub](https://github.com/sponsors/FernandoX7).

Gelicentieerd onder de [MIT-licentie](../../LICENSE).
