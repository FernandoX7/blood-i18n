<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n Emblem" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internationalisierung und Unicode MessageFormat 2.0 in reinem Blood für Nativ und WebAssembly</b><br>
  <i>Kein FFI · Kein <code>std.Unsafe</code> · <code>caps: []</code> · Exakte 96-Bit-Dezimalzahlen · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD-Collator 10,22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Kein FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 Importe"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT-Lizenz"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL-Blood-Scan"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Exakte 96-Bit-Dezimalzahl"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Konformität verifiziert"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produktiv · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Schnellstart</a> ·
  <a href="#features">Funktionen</a> ·
  <a href="../GUIDE.md">Handbuch</a> ·
  <a href="../ARCHITECTURE.md">Architektur</a> ·
  <a href="#examples">Beispiele</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="../CONFORMANCE.md">Konformität</a> ·
  <a href="#used-in-production">Produktion</a> ·
  <a href="#compatibility">Kompatibilität</a> ·
  <a href="#roadmap">Roadmap</a> ·
  <a href="#license">Lizenz</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <b>Deutsch</b> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.pt-br.md">Português (Brasil)</a> ·
  <a href="./README.nl.md">Nederlands</a> ·
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.pl.md">Polski</a> ·
  <a href="./README.it.md">Italiano</a> ·
  <a href="./README.ru.md">Русский</a> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Reines Blood 0.0.26 · Kein <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM-Importe</b><br><sub><code>338,190</code> B voll · <code>76,261</code> B Kern</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 Plurale · 166 Währungen · 48 Einheiten</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) ist ein eigenständiger Internationalisierungs-Workspace für Blood <code>0.0.26</code>. Der Kern <code>pkg/i18n</code> vereint Inline-<code>Copy</code>-BCP-47-Sprachtags, Unicode-18.0.0-BiDi-Erkennung und -Isolation, SHA-256-verifizierte CLDR-v48-Daten mit austauschbarem <code>service i18n.DataProvider</code>, universelles <code>MeasureUnit</code> / <code>DurationFormat</code> / Bereiche / <code>DateSkeleton</code> / <code>*_to_parts</code>, reinen Blood-UCA/CLDR-<code>Collator</code> mit SIMD-ASCII-Beschleunigung, sprachabhängige Groß-/Kleinschreibung, Zero-Copy-UAX-#29-Wort- und Satzsegmentierer, vollständiges Unicode MessageFormat 2.0 (LDML Teil 9) mit <code>service i18n.Mf2Functions</code>, vorkompiliertes <code>CompiledCatalog</code>, den reinen algebraischen Effekt <code>service i18n.Localizer</code>, Pseudolokalisierung, XSS-sicheres HTML-Rendering, ARB/XLIFF-2.0/PO-TMS-Interoperabilität und typsichere Compile-Time-Codegenerierung <code>i18n.gen</code> in einem begrenzten, gegen HashDoS gehärteten <code>caps: []</code>-Paket, ergänzt um 4 optionale Begleitpakete (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Schnellstart in 30 Sekunden

Füge `blood-i18n` in `package.blood` hinzu und sperre die Abhängigkeiten mit `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n" }
        }
    ]
}
```

Optionale offizielle Begleitpakete liegen unter `pkg/i18n_*` im selben Workspace. `.Git`-Konsumenten, die `i18n.time`, `i18n.http`, `i18n.ui` oder `i18n.tui` einbinden, autorisieren Begleit- und transitive Capability-/FFI-Kanten in ihrem Root-`grants:` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), während der Kern `i18n` null `caps` und null `grants` benötigt:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Kompiliere einen `Catalog` einmalig und stelle `service i18n.Localizer` über `Localizer.Catalog` bereit (oder leihe ihn über `Translator.from_compiled`), um MF2-Rich-HTML mit automatischer `<bdi>`-Isolation, exakte Währungen, Byte-Einheiten und RTL-Prüfungen ohne Klonen zu formatieren:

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
    let rtl = i18n.Localizer.is_rtl()                                          // false für de-DE, true für ar-SA / he
}
```

---

<a id="features"></a>
## Funktionsumfang

| Bereich | Fähigkeiten | Module |
|---|---|---|
| **CLDR-v48-Daten &amp; `DataProvider`** | Offline-SHA-256-verifizierte CLDR-`48.2.3`-Tabellen (`BakedProvider` kompakter Kern + Zero-Copy-16-Sektionen-`BlobProvider.from_bytes` `.bdat`-v1-Pakete) und reiner `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | Inline-<code>Copy</code>-Subtags (`Language`, `Script`, `Region`), kanonische `-u-`-Erweiterungen (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec`-Fallbackketten, CLDR Likely Subtags &amp; Aliase, 37-Schriften-RTL, allokationsfreie Unicode-18.0.0-`TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP- &amp; POSIX-Aushandlung** | Begrenzter RFC-9110-Parser für `Accept-Language` (`q` in exakten Tausendsteln, `;q=0`-Ausschlüsse), Lookup &amp; Filtering nach RFC 4647, Erkennung von `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-Form-CLDR-Plurale &amp; Bereiche** | Exakte Kardinal- (224 Sprachen), Ordinal- (108 Sprachen) und Pluralbereichsregeln (91 Sprachen) über `Zero`, `One`, `Two`, `Few`, `Many`, `Other` auf `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Vollständiges MF2, kompiliertes IR &amp; `<bdi>` HTML** | LDML Teil 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, benutzerdefinierte `:ns:func` (`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, diagnostisches `FormatResult`, automatische `FSI`..`PDI`- &amp; `<bdi>`-Isolation, vorkompiliertes `CompiledMessage`, XSS-sicheres `html.Html` (17 erlaubte Tags). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Exakte Zahlen, 166 Währungen &amp; Bereiche** | 96-Bit-Formatierung mit `decimal.Decimal` (westliche `3,3`- und indische `3,2`-Gruppierung), 5 Zahlensysteme (`latn`, `arab`, `arabext`, `deva`, `beng`), allokationsfreies `*_into` &amp; `parse_decimal`, alle 166 aktiven ISO-4217-Währungen + 255 Regionsstandards, Stile `Standard`/`Accounting`, lokalisierte Bereiche und `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Einheiten, Dauer, Daten &amp; Skelette** | 8-Domänen-CLDR-`MeasureUnit` (48 Einheiten + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC-Bytes, `std.time`-Daten mit `CalendarForm`, CLDR-`DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, usw.), Datums-/Zeitbereiche, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR-Listen, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Kollation, Groß-/Kleinschreibung &amp; Segmentierung** | Reiner Blood-UCA-17.0.0/CLDR-48.2-`Collator` (4 Stärken, Sprachanpassungen, numerisches Sortieren, `sort_key_into`, `contains`, `std.simd.u8x16`-ASCII-Schnellpfad), sprachabhängiges `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), und Zero-Copy-UAX-#29-`WordSegmenter` (`is_word_like`) + CLDR-unterdrückter `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | Reiner `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes`-Budget, `CompiledCatalog`, Zero-Clone-`Translator`, ARB- / XXE-immune XLIFF-2.0- / Gettext-`.po`-Loader &amp; -Exporter (`KeyMetadata`, `PlaceholderType`) und `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Compile-Time-Codegen `i18n.gen`** | Reiner Blood- (`caps: []`) typsicherer Nachrichten-Codegenerator (`generate_from_catalog`, `generate_from_sources`) für fehlerfreie, `lexicon: true`-konforme Funktionen mit zur Compile-Zeit geprüften Schlüsseln/Typen und Totcode-Erkennung via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Begleitpakete (`pkg/i18n_*`)

| Paket | Pfad &amp; `caps` | Fähigkeiten |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` mit `Disambiguation`-Regeln), `load_zone` / `load_zone_from_dir` TZif-Laden, lokalisierte Zeitzonennamen (`ZoneNameStyle`) und MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (URL-Präfix mit `//`-Open-Redirect-Schutz, Cookie, `Accept-Language`), `Content-Language`- &amp; `Vary`-Merge, `HreflangLink`-Tags, `with_request_translator` / `with_static_translator` / `handle_localized` (übergibt `RequestLocale` + `i18n.Translator`) und `layer LocalizedHeadersApp` (sowie direkt `provide { i18n.Localizer.Catalog(...) }` in Route-Handlern). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, null C/FFI) | `MessagePart` nach `ui.tokens.RichDoc` (`RichStylePalette`), RTL-Layout-Spiegelung für `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` und `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Gehärtetes ANSI-SGR- + OSC-8-Rendering (`parts_to_ansi`), `std.text.escape_term_hazards`-Bereinigung (`sanitize_terminal_text`), striktes `sanitize_link_url` und `tui.View`-RTL-Helfer (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Ausführbare Beispiele

Jedes Beispiel besteht aus eigenständigem Blood-`0.0.26`-Code und wird durch `./scripts/verify-examples.sh` in einem isolierten Arbeitsbereich geprüft:

```sh
./scripts/verify-examples.sh
```

| Beispiel | Demonstriert |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Gültigkeitsbereichsbezogener `Translator`, Laden eines JSON-Katalogs, lokalisierte Nachrichten, `.EUR`-Untereinheiten, Byte-Größen, RTL-Prüfung. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + Mehrfach-Selektor `.match`, `{#bold}` / `{#link}` `MessagePart`-Spans, XSS-Bereinigung von `javascript:`-URLs. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Indische `3,2`-Gruppierung, `parse_decimal` (`de-DE`), `.Accounting` `USD`, relatives `yesterday`, ziviles Datum, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Verschachteltes `Catalog.from_json` + `CatalogAudit` meldet `MissingPluralBranch` im Polnischen im Vergleich zu einem sauberen 4-Form-Katalog. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` mit `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` und `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, benutzerdefiniertes `:acme:badge` via `FunctionRegistry` und automatische `<bdi>`-Isolation. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR-`MeasureUnit` (`Per` &amp; Plurale), `DurationFormat`, Währungs-/Datumsbereiche, `DateSkeleton`, `Collator` (`sv`, numerisch, `contains`), `tr`/`el`/`nl`/`de`-Casing, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http`-Request-Aushandlung (URL-Präfix + Cookie + `Accept-Language`), `Content-Language` / `Vary`, `hreflang`-HTML-Tags und Per-Request-`Localizer` in `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` TZif-Laden über `MemFs`, DST-Lückenauflösung, lokalisierte Zonennamen, Beispielstädte und MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Durchgängiger `i18n.gen`-Codegen- + ARB- / XLIFF-2.0- / Gettext-`.po`-TMS-Workflow mit `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View`-RTL-Spiegelung + interaktive Links) und `i18n.tui` (gehärtetes ANSI SGR/OSC 8 + `tui.TestApp` + Terminal-Hazard-Bereinigung). |

---

<a id="benchmarks"></a>
## Gemessene Leistung

Gemessen auf Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Benchmark | Arbeitslast | Median (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD-`u8x16`-ASCII-Schnellpfad (0 Allokationen) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 6-stufige Plurale Arabisch + Slowenisch + Litauisch (0 Allokationen) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Kardinalplurale Polnisch + Russisch + Französisch (0 Allokationen) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 Allokationen) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` Plural + Bereich + Währung + Monat | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` mit indischer `3,2`-Gruppierung (0 Allokationen) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 Allokationen) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` für `"1.234.567,89"` in `de-DE` (0 Allokationen) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Ostarabische (`ar-SA`) Ziffernnormalisierung + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Vorkompilierter ICU1-Plural + XSS-sicheres HTML `*_into` (0 Allokationen) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | Zero-Clone `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog`-Fallback (`es-MX` nach `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | Kanonisierung von 3 BCP-47-Sprachtags (`Copy`-Subtags) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` Stile `Long` + `Digital` (0 Allokationen) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Vorkompiliertes MF2 `:datetime` + automatisches `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` einfache + zusammengesetzte `Per`-Einheiten (0 Allokationen) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | Vorkompiliertes MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Lokalisierte Währungs- + Datums- + Einheitsbereiche `*_range_into` (0 Allokationen) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | Sprachabhängiges `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Interpretiertes ICU1-Plural + XSS-sicheres `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 5-teiliger `Accept-Language`-Header über 15 Sprachen | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | Verschachteltes JSON parsen &amp; in `SecureMap` verflachen | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | ARB-Katalog parsen + `@key`-Metadaten extrahieren | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | Interpretiertes MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + Tailoring, 0 Allokationen) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | Zero-Copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF-2.0- + Gettext-`.po`-Katalog parsen | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode-18.0.0-`normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 Allokationen) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Durchgängige `i18n.gen`-Analyse &amp; -Codegenerierung (ARB/XLIFF/PO) | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## Einsatz in der Produktion

[**Tiny Blood**](https://tinyblood.com/) setzt `blood-i18n` produktiv für ein speicherfreies, datenschutzorientiertes Bildkomprimierungs-Studio und eine CLI in **15 Sprachen** über **180 serverseitig gerenderte HTML-Routen** ein. Dabei übernimmt eine einzige Codebasis aus reinem Blood die HTTP-Aushandlung über `Accept-Language`, lokalisierte API-Fehlermeldungen, Client-Wörterbücher, CLDR-Pluralregeln sowie die Formatierung von Bytes, Zahlen und Währungen.

---

<a id="compatibility"></a>
## Kompatibilität &amp; Verifikation

- **Toolchain &amp; Zielplattformen:** Entwickelt für Blood `0.0.26`; verifiziert auf nativem macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), der Blood VM sowie mechanisch ohne Importe auf `wasm32-unknown-unknown` (`338,190` (`76,261` core) B / `360,000`-B-Budget via `./scripts/verify-wasm.sh`).
- **Standard-Konformität:** Offline mechanisch verifiziert gegen offizielle Unicode-MF2-WG-Testsuiten (`LDML48.2`, **461/461** = **100.0%**, `0` Ausnahmen; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** Kardinal-, **1,174/1,174** Ordinal-, **441/441** Pluralbereichsregeln, **166/166** ISO-4217-Währungen, **37/37** Kern-Zahlensymbole, **452/452** Kern-`likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) und CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted in `blood test`, `434,107/434,107` gesamt); siehe [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sicherheit &amp; DoS-Schranken:** Erzwingt strikte Obergrenzen für Eingabebytes, Verschachtelungstiefe, Zweige, Deklarationen, Katalogschlüssel, TMS/Codegen, `MAX_DATA_BLOB_BYTES` und `std.SecureMap` `capacity_bytes` mit überlaufsicherer Arithmetik (`a > limit || b > limit - a`), ergänzt durch XXE-immunen XLIFF-2.0-Parser und gehärtete Begleitpaket-Schutzmechanismen; siehe [SECURITY.md](../../SECURITY.md).
- **Verifikationssuite:**

```sh
./scripts/gate.sh                      # Harness, Architektur, Sensortests, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 Beispiele, Codegen, 0-Import-wasm32
blood test --fuzz 10s --tag fuzz       # Coverage-gestütztes VM-Fuzzing über 34 Fuzz-Ziele
blood test --asan --skip-tag fuzz      # Native AddressSanitizer-Suite
blood test --ubsan --skip-tag fuzz     # Native UndefinedBehaviorSanitizer-Suite (191/191)
blood bench --samples 10               # Statistische Mikrobenchmarks (-O3)
```

---

<a id="roadmap"></a>
## Stabilität &amp; Roadmap (`v1.2.0`)

`blood-i18n` `v1.2.0` liefert **erstklassige, offizielle Blood-`pkg/i18n`-Qualität**: eingefrorene SemVer-`1.0`-APIs mit `ensures`-Verträgen, 100% `///`-Dokumentationsabdeckung (`750/750` `blood map --docs`), `0` `lexicon: true`- &amp; `--dead`-Lint-Funde, offline per SHA-256 gepinnte CLDR-v48- &amp; MF2-WG-Konformität, typsichere Compile-Time-Codegenerierung `i18n.gen`, ARB/XLIFF-2.0/PO-TMS-Interoperabilität und 4 optionale Begleitpakete (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) bei strikt reinem Kern `pkg/i18n` (`caps: []`, 0-Import-WASM).

> [!NOTE]
> **SemVer-`1.0.0`-Stabilitätszusage:** Öffentliche APIs über `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` und `i18n.tui` folgen für alle `1.x`-Releases [Semantic Versioning](https://semver.org/), während Toolchain-Pins Blood `0.0.x` verfolgen. Details zur Post-`1.0`-Planung stehen in [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Mitwirken &amp; Lizenz

Beiträge sind willkommen. Bitte lies vor dem Öffnen eines Pull Requests [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) und [CHANGELOG.md](../../CHANGELOG.md).

Wenn `blood-i18n` deinem Blood-Projekt hilft, gib dem Repo gern einen Stern oder [unterstütze die Entwicklung auf GitHub Sponsors](https://github.com/sponsors/FernandoX7).

Lizenziert unter der [MIT-Lizenz](../../LICENSE).
