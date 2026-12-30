<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n Emblem" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Reines Blood für Internationalisierung &amp; Unicode MessageFormat 2.0 auf Native und 0-Import-WebAssembly</b><br>
  <i>Null FFI · Null <code>std.Unsafe</code> · <code>caps: []</code> · Exaktes 96-Bit-Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100 %) · 10,97 ns SIMD-Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Null FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 Importe"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT-Lizenz"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood Scan"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Exaktes 96-Bit-Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100 %)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produktion · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Warum blood-i18n?</a> ·
  <a href="#quick-start">Schnellstart</a> ·
  <a href="#features">Funktionen</a> ·
  <a href="../GUIDE.md">Leitfaden</a> ·
  <a href="../ARCHITECTURE.md">Architektur</a> ·
  <a href="#examples">Beispiele</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="../CONFORMANCE.md">Konformität</a> ·
  <a href="#used-in-production">Produktion</a> ·
  <a href="#compatibility">Kompatibilität</a> ·
  <a href="#roadmap">Stabilität</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Reines Blood 0.0.28 · Null <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM-Importe</b><br><sub><code>73 KB</code> Kern (<code>73,188</code> B) · <code>333 KB</code> voll</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100 %</b><br><sub>224 Plurale · 166 Währungen · 48 Einheiten</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100 %) · 100 % NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Ein eigenständiger, produktionserprobter Internationalisierungs-Workspace für Blood <code>0.0.28</code>: reiner <code>caps: []</code>-Kern <code>pkg/i18n</code> (BCP 47, CLDR v48, exaktes <code>Decimal</code>, UCA/CLDR-<code>Collator</code>, Unicode 18.0.0 NFC/BiDi/Casing/UAX #29, vollständiges MF2, algebraische Effekte, XSS-sicheres HTML, TMS-Interop und typsichere <code>i18n.gen</code>-Codegenerierung) kombiniert mit 4 isolierten Begleitpaketen (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Warum `blood-i18n`?

| Alleinstellungsmerkmal | Verifizierter Engineering-Nachweis |
|---|---|
| **Reines Blood `caps: []` &amp; 0-Import-WASM** | Keine C++-ICU4C-Bindings, null FFI und null `std.Unsafe`. Kompiliert mit LTO-Tree-Shaking auf **`73,188` B** macOS / **`75,669` B** Ubuntu-CI im minimalen Kern (`<= 90 KB`) und **`333,313` B** macOS / **`342,277` B** Ubuntu-CI im vollständigen interaktiven Probe (`<= 360 KB`) mit **`0` Host-Importen**. |
| **Exakte 96-Bit-`Decimal`-Arithmetik** | Alle Zahlen, Prozente, Maßeinheiten und ISO-4217-Währungen (alle **166** aktiven Währungen, 0/2/3/4 Nachkommastellen) rechnen mit exaktem `decimal.Decimal` und `std.i64.unsigned_abs` ohne IEEE-754-Gleitkomma-Drift. |
| **Blood-native algebraische Effekte** | Trennt Anwendungslogik (`needs { i18n.Localizer }` mit Blood-`0.0.28`-`service`-Defaultparametern) sauber von Datenhaltung (`DataProvider.Baked` / Zero-Copy `DataProvider.Blob`), eigenen `:ns:func`-Formatern (`service Mf2Functions`) und QA-Pseudolokalisierung (`Localizer.Pseudo(.EnXa \| .ArXb)`) ohne Katalog-Klonen. |
| **Typsicherheit zur Kompilierzeit (`i18n.gen`)** | Kompiliert JSON-, ARB-, XXE-sichere XLIFF-2.0- und Gettext-`.po`-Kataloge in unfehlbare Blood-Funktionen: `blood check` lehnt fehlende Schlüssel oder falsche Platzhaltertypen ab, `blood lint --dead` findet ungenutzte Übersetzungen automatisch. |
| **100,0 % offizielle Unicode-Konformität** | **461/461 (100,0 %, `0` Ausschlüsse)** in der offiziellen Unicode-MF2-WG-Suite `LDML48.2`, **100,0 %** `std.text`-gestütztes Unicode 18.0.0 NFC (`1,452/1,452` in `blood test`, `20,171/20,171` vollständig, `900.3 ns`), **100,0 %** CLDR-v48-Plurale/Währungen, `SpecialCasing`, UAX #29 Word/Sentence Break und UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Hot-Paths unter 15 ns &amp; Zero-Alloc-Writer** | **`10.97 ns`** SIMD-ASCII-`Collator`, **`12.65-14.44 ns`** 6-Formen-/Kardinalplurale, **`27.56 ns`** deutsches `parse_decimal` und **`34.19-37.85 ns`** indische Zahlen, `DataProvider.Baked` &amp; ISO-4217-Währungen (`-O3`), abgesichert durch **`29`** `@budget(max_heap_allocs: 0)`-Guards. |
| **Fertige GitHub-Release-`.bdat`-Pakete** | Standardmäßig schlank mit eingebetteten Kerntabellen oder per Download der deterministischen, SHA-256-geprüften `cldr48-core.bdat` (`3,9 MiB`) &amp; `cldr48-full.bdat` (`5,9 MiB`, 459 Zahlen-Locales &amp; 7.788 Likely Subtags) + `SHA256SUMS.txt` aus den [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases), Zero-Copy geladen via `BlobProvider.from_bytes`. |
| **Produktionserprobt im Echtbetrieb** | Betreibt [**Tiny Blood**](https://tinyblood.com/) über **15 Sprachen** und **180 servergerenderte lokalisierte Routen** aus einer einzigen reinen Blood-Codebasis. |

---

<a id="quick-start"></a>
## 30-Sekunden-Schnellstart

Füge `blood-i18n` in `package.blood` hinzu und sperre Abhängigkeiten mit `blood pkg lock`:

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

Optionale offizielle Begleitpakete liegen unter `pkg/i18n_*` im selben Workspace. `.Git`-Konsumenten, die `i18n.time`, `i18n.http`, `i18n.ui` oder `i18n.tui` einbinden, autorisieren die zugehörigen transitiven Capabilities und FFI-Kanten in ihrem Root-`grants:` mit explizitem `source: .Blood` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), während der Kern `i18n` null `caps` und null `grants` benötigt:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Kompiliere einen `Catalog` einmalig und stelle `service i18n.Localizer` via `Localizer.Catalog` bereit (oder leihe ihn per `Translator.from_compiled`), um MF2-Rich-HTML mit automatischer `<bdi>`-Isolation, exakte Währungen, Byte-Einheiten und RTL-Prüfungen ohne Katalog-Klonen und mit Blood-`0.0.28`-`service`-Defaultparametern zu formatieren:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // Standard-Parameter CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false für de-DE, true für ar-SA / he
}
```

Alle 459 CLDR-Zahlen-Locales und 7.788 Likely Subtags benötigt? Lade die vorgebauten `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` aus den GitHub Releases und mounte sie Zero-Copy mit `BlobProvider.from_bytes` -- siehe [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Funktionsumfang

| Bereich | Funktionen | Module |
|---|---|---|
| **CLDR-v48-Daten &amp; `DataProvider`** | Offline SHA-256-gepinnte CLDR-`48.2.3`-Tabellen (`BakedProvider` schlanker Kern + Zero-Copy 16-Sektionen-`BlobProvider.from_bytes` `.bdat`-v1-Pakete auf GitHub Releases) und reiner `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | Inline-`Copy`-Subtags (`Language`, `Script`, `Region`), kanonische `-u-`-Erweiterungen (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec`-Fallback-Ketten, CLDR-Likely-Subtags &amp; Aliase, 37-Skript-RTL, Zero-Alloc Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP- &amp; POSIX-Aushandlung** | Begrenzter RFC-9110-`Accept-Language`-Parser (`q` in exakten Tausendsteln, `;q=0`-Ausschlüsse), RFC-4647-Lookup &amp; Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG`-Erkennung. | `locale/negotiate.blood`, `i18n.blood` |
| **6-Formen-CLDR-Plurale &amp; Bereiche** | Exakte Kardinal- (224 Locales), Ordinal- (108 Locales) und Pluralbereichsregeln (91 Locales) über `Zero`, `One`, `Two`, `Few`, `Many`, `Other` auf `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Vollständiges MF2, IR &amp; `<bdi>`-HTML** | LDML Teil 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, eigene `:ns:func` (`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, diagnostisches `FormatResult`, automatische `FSI`..`PDI`- &amp; `<bdi>`-Isolation, vorkompiliertes `CompiledMessage`, XSS-sicheres `html.Html` (17 erlaubte Tags). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Exakte Zahlen, 166 Währungen &amp; Bereiche** | 96-Bit-`decimal.Decimal`-Formatierung (westliche `3,3`- &amp; indische `3,2`-Gruppierung), 5 Zahlensysteme (`latn`, `arab`, `arabext`, `deva`, `beng`), Zero-Alloc-`*_into` &amp; `parse_decimal`, alle 166 aktiven ISO-4217-Währungen + 255 Regionsstandards, `Standard`/`Accounting`-Stile, lokalisierte Bereiche und `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Einheiten, Dauern, Daten &amp; Namen** | 8-Domänen-CLDR-`MeasureUnit` (48 Einheiten + zusammengesetztes `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), SI/IEC-Bytes, `std.time`-Daten mit `CalendarForm`, CLDR-`DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` usw.), Datums-/Zeitbereiche, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR-Listen, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Kollation, NFC, Groß-/Kleinschreibung &amp; Segmentierung** | Reiner Blood UCA-17.0.0 / CLDR-48.2-`Collator` (4 Stärken, Sprach-Tailorings, numerisches Sortieren, `sort_key_into`, `contains`, `std.simd.u8x16`-ASCII-Fast-Path), `std.text`-gestütztes Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, Zero-Alloc ASCII/`< U+0300`-Fast-Path, `900.3 ns`, 100 % `NormalizationTest.txt`), sprachbewusstes `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), Zero-Copy UAX #29 `WordSegmenter` (`is_word_like`) + CLDR-unterdrückter `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | Reiner `service i18n.Localizer` mit Defaultparametern (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes`-Budgetierung, `CompiledCatalog`, Zero-Clone-`Translator`, ARB- / XXE-immunisierte XLIFF-2.0- / Gettext-`.po`-Loader &amp; Exporter (`KeyMetadata`, `PlaceholderType`) und `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Compile-Time-Codegen `i18n.gen`** | Reiner Blood-Codegenerator (`caps: []`, `generate_from_catalog`, `generate_from_sources`) für unfehlbare, `lexicon: true`-saubere Funktionen mit statisch geprüften Schlüsseln/Typen und Dead-Key-Erkennung via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Begleitpakete (`pkg/i18n_*`)

| Paket | Pfad &amp; `caps` | Funktionen |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` mit `Disambiguation` für DST-Lücken/Überlappungen), TZif-Laden über `load_zone` / `load_zone_from_dir`, lokalisierte Zeitzonennamen (`ZoneNameStyle`) und MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (URL-Präfix mit `//`- &amp; `/\`-Open-Redirect-Schutz, Cookie, `Accept-Language`), `Content-Language`- &amp; `Vary`-Header-Merging, `HreflangLink`-Tags, `with_request_translator` / `with_static_translator` / `handle_localized` und `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, null C/FFI) | `MessagePart` nach `ui.tokens.RichDoc` (`RichStylePalette`), `ui.View`-RTL-Layout-Spiegelung (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), gehärtete lokalisierte `ui.Alert`-Dialoge (`localized_alert`, `localizer_alert`), `safe_link_href` und `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Gehärtetes ANSI-SGR- + OSC-8-Rendering (`parts_to_ansi`), `std.text.escape_term_hazards`-Bereinigung (`sanitize_terminal_text`), strikte `sanitize_link_url` und `tui.View`-RTL-Helfer (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Ausführbare Beispiele

Jedes Beispiel ist eigenständiger Blood-`0.0.28`-Code, der über `./scripts/verify-examples.sh` in einem isolierten Workspace geprüft wird:

```sh
./scripts/verify-examples.sh
```

| Beispiel | Zeigt |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Scoped `Translator`, JSON-Katalogladen, lokalisierte Meldungen, `.EUR`-Cent-Einheiten, Byte-Größen, RTL-Check. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + Multi-Selektor-`.match`, `{#bold}` / `{#link}` `MessagePart`-Spans, XSS-Bereinigung von `javascript:`-URLs. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Indische `3,2`-Gruppierung, `parse_decimal` (`de-DE`), `.Accounting`-`USD`, relatives `yesterday`, Kalenderdatum, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Verschachteltes `Catalog.from_json` + `CatalogAudit` erkennt polnisches `MissingPluralBranch` vs. sauberen 4-Formen-Katalog. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` mit `Localizer.Catalog`, Blood-`0.0.28`-`service`-Defaultparametern, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` und `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, eigenes `:acme:badge` per `FunctionRegistry` und automatische `<bdi>`-Isolation. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR-`MeasureUnit` (`Per` + Plurale), `DurationFormat`, Währungs-/Datumsbereiche, `DateSkeleton`, `Collator` (`sv`, numerisch, `contains`), `tr`/`el`/`nl`/`de`-Casing, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http`-Request-Aushandlung (URL-Präfix + Cookie + `Accept-Language`), `Content-Language` / `Vary`, `hreflang`-HTML-Tags und Pro-Request-`Localizer` in `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time`-`ZonedDateTime`-TZif-Laden über `MemFs`, DST-Lücken-Auflösung, lokalisierte Zonennamen, Beispielstädte und MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | End-to-End `i18n.gen` + ARB / XLIFF 2.0 / Gettext-`.po`-TMS-Workflow mit `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + `ui.View`-RTL-Spiegelung + gehärtete lokalisierte `ui.Alert` + interaktive Links) und `i18n.tui` (gehärtetes ANSI SGR/OSC 8 + `tui.TestApp` + Terminal-Bereinigung). |

---

<a id="benchmarks"></a>
## Gemessene Leistung

Gemessen auf Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, Peak-RSS `2.5-3.1 MiB`):

| Benchmark | Arbeitslast | Median (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD-`u8x16`-ASCII-Fast-Path (0 Allocs) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6-Formen Arabisch + Slowenisch + Litauisch Plurale (0 Allocs) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Polnisch + Russisch + Französisch Kardinalplurale (0 Allocs) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` auf `"1.234.567,89"` in `de-DE` (0 Allocs) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 Allocs) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` indische `3,2`-Gruppierung (0 Allocs) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` Plural + Bereich + Währung + Monat | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Ostarabische (`ar-SA`) Ziffernnormalisierung + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO-4217-`Decimal` (0 Allocs) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Vorkompiliertes ICU1-Plural + XSS-sicheres HTML `*_into` (0 Allocs) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | Zero-Clone `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3 BCP-47-Locale-Tags kanonisiert (`Copy`-Subtags) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog`-Fallback (`es-MX` auf `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short`- + `Digital`-Stil (0 Allocs) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Vorkompiliertes MF2 `:datetime` + automatisches `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` einfache + zusammengesetzte `Per`-Einheiten (0 Allocs) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | Vorkompiliertes MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Lokalisierte Währungs-, Datums- und Einheitenbereiche `*_range_into` (0 Allocs) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | Sprachbewusstes `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Interpretiertes ICU1-Plural + XSS-sicheres `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` mit 5 Einträgen gegen 15 Locales | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Verschachteltes JSON-Katalog-Parsing &amp; `SecureMap`-Flattening | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` via `std.text` UAX #15 (0 Allocs) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB-Katalog-Parsing + `@key`-Metadatenextraktion | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | Interpretiertes MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + Tailoring, 0 Allocs) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | Zero-Copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF-2.0- + Gettext-`.po`-Katalog-Parsing | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | End-to-End `i18n.gen` ARB/XLIFF/PO-Analyse &amp; Codegenerierung | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Im Produktiveinsatz

[**Tiny Blood**](https://tinyblood.com/) setzt `blood-i18n` produktiv für ein speicherloses, datenschutzfreundliches Bildkompressions-Studio und CLI in **15 Sprachen** und **180 lokalisierten servergerenderten HTML-Routen** ein und wickelt HTTP-`Accept-Language`-Aushandlung, lokalisierte API-Fehler, Client-Wörterbücher, CLDR-Plurale sowie Byte-/Zahlen-/Währungsformatierung aus einer einzigen reinen Blood-Codebasis ab.

---

<a id="compatibility"></a>
## Kompatibilität &amp; Verifikation

- **Toolchain &amp; Ziele:** Gebaut für Blood `0.0.28`; verifiziert auf nativem macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), der Blood-VM sowie mechanisch geprüften 0-Import-`wasm32-unknown-unknown`-Binaries (`73,188` B macOS / `75,669` B Ubuntu-CI minimaler Kern vs. `90,000` B Budget; `333,313` B macOS / `342,277` B Ubuntu-CI vollständiger Probe vs. `360,000` B Budget per `./scripts/verify-wasm.sh`).
- **Standardkonformität:** Offline mechanisch verifiziert gegen offizielle Unicode-MessageFormat-2.0-WG (`LDML48.2`, **461/461** = **100,0 %**, `0` Ausschlüsse), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** in `blood test`, `20,171/20,171` vollständig), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** Kardinal, **1,174/1,174** Ordinal, **441/441** Pluralbereiche, **166/166** ISO-4217-Währungen, **37/37** Kern-Zahlensymbole, **452/452** Kern-`likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) und CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted in `blood test`, `434,107/434,107` vollständig); siehe [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sicherheit &amp; DoS-Grenzen:** Erzwingt strikte Eingabe-, Tiefen-, Zweig-, Deklarations-, Schlüssel-, TMS/Codegen-, `MAX_DATA_BLOB_BYTES`- und `std.SecureMap`-`capacity_bytes`-Limits mit überlaufsicherer Arithmetik (`a > limit || b > limit - a`), XXE-immune XLIFF-2.0-Verarbeitung und gehärtete Begleitpakete (einschließlich `ui.Window.show_alert`-sicherer `localized_alert`/`localizer_alert`); geprüft über **35/35** 10s-VM-Fuzzer (`837,930` Fälle, `0` Traps), `229/229` Dev-Tests, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` `@budget(max_heap_allocs: 0)`-Guards, `752/752` `pub`-Elemente + `708/708` Felder/Varianten/Ops (`scripts/arch_docs.py`) und `35/35` Sensor-Tests; siehe [SECURITY.md](../../SECURITY.md).
- **Dokumentation &amp; Verifikations-Suite:** Lies [docs/GUIDE.md](../GUIDE.md) und [docs/ARCHITECTURE.md](../ARCHITECTURE.md) oder führe lokal aus:

```sh
./scripts/gate.sh                      # 8-stufiges Gate: Harness, Architektur, Sensoren, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 Beispiele + core/full/subset BDAT E2E, Codegen, dual 0-Import wasm32
blood test --fuzz 10s --tag fuzz       # Coverage-geführtes VM-Fuzzing über 35 Ziele
blood test --asan --skip-tag fuzz      # Native AddressSanitizer-Suite (194/194)
blood test --ubsan --skip-tag fuzz     # Native UndefinedBehaviorSanitizer-Suite (194/194)
blood bench --samples 10               # Statistische Mikrobenchmarks (-O3, 31 Benchmarks)
```

---

<a id="roadmap"></a>
## Stabilität &amp; Roadmap (`v1.3.1`)

`blood-i18n` `v1.3.1` ergänzt gehärtete URL-Host-Prüfung in `scripts/markdown_links.py` (`35/35` Sensor-Tests, behebt CodeQL CWE-20) auf Basis voller **Blood-`0.0.28`**-Unterstützung (100 % SemVer-kompatibel mit `v1.0.0`--`v1.3.0`): `service`-Defaultparameter für `Localizer`, `localizer_*`, `Translator` und `DataProvider`, reine `caps: []` gehärtete lokalisierte `ui.Alert`-Builder in `i18n.ui`, sowie volle `std.text`-Konsolidierung für Unicode 18.0.0 UAX #15 (`-30,069` B doppelte Tabellen, **3,34x** schnelleres `normalize_nfc_into` mit `900.3 ns`, 0-Import-WASM geschrumpft auf **`73,188` B** macOS / **`75,669` B** Linux minimaler Kern &amp; **`333,313` B** macOS / **`342,277` B** Linux voll [`17,723` B Linux-Reserve]), zusammen mit **461/461 (100,0 %, `0` Ausschlüsse)** MF2 WG, automatischen deterministischen `.bdat` + `SHA256SUMS.txt` GitHub Releases, `752/752` `pub`-Elementen + `708/708` Feldern/Varianten/Ops (`scripts/arch_docs.py`), `0` `lexicon: true`- &amp; `--dead`-Funden, `35/35` Fuzz-Zielen und 4 gehärteten Begleitpaketen (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) bei strikt reinem `pkg/i18n` `caps: []`.

> [!NOTE]
> **SemVer-`1.0.0`-Stabilitätszusage:** Öffentliche APIs über `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` und `i18n.tui` folgen für alle `1.x`-Releases [Semantic Versioning](https://semver.org/), während Toolchain-Pins den Upstream-Releases von Blood `0.0.x` folgen. Weitere Pläne nach `1.0` stehen in [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Mitwirken &amp; Lizenz

Beiträge sind willkommen. Bitte lies [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) und [CHANGELOG.md](../../CHANGELOG.md) vor dem Öffnen eines Pull Requests.

Wenn `blood-i18n` deinem Blood-Projekt hilft, gib dem Repository gern einen Stern oder [unterstütze die Entwicklung auf GitHub](https://github.com/sponsors/FernandoX7).

Lizenziert unter der [MIT-Lizenz](../../LICENSE).
