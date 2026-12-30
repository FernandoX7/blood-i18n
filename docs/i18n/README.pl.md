<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Znak blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacjonalizacja w czystym Blood i Unicode MessageFormat 2.0 dla natywnych celów i WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Dokładny 96-bitowy Decimal · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10,22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importów"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licencja MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Skan HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 i MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Dokładny 96-bitowy Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Zgodność zweryfikowana"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produkcja · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Szybki start</a> ·
  <a href="#features">Funkcje</a> ·
  <a href="../GUIDE.md">Przewodnik</a> ·
  <a href="../ARCHITECTURE.md">Architektura</a> ·
  <a href="#examples">Przykłady</a> ·
  <a href="#benchmarks">Wydajność</a> ·
  <a href="../CONFORMANCE.md">Zgodność ze standardami</a> ·
  <a href="#used-in-production">Produkcja</a> ·
  <a href="#compatibility">Kompatybilność</a> ·
  <a href="#roadmap">Mapa drogowa</a> ·
  <a href="#license">Licencja</a>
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
  <a href="./README.nl.md">Nederlands</a> ·
  <a href="./README.ko.md">한국어</a> ·
  <b>Polski</b> ·
  <a href="./README.it.md">Italiano</a> ·
  <a href="./README.ru.md">Русский</a> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Czysty Blood 0.0.26 · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 importów WASM</b><br><sub><code>338,190</code> B pełny · <code>76,261</code> B rdzeń</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plural · 166 walut · 48 jednostek</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) to samodzielna przestrzeń robocza internacjonalizacji dla języka Blood <code>0.0.26</code>. Rdzeń <code>pkg/i18n</code> łączy podtagi <code>Copy</code> BCP 47, wykrywanie i izolację BiDi Unicode 18.0.0, dane CLDR v48 offline przypięte przez SHA-256 z wymiennym <code>service i18n.DataProvider</code>, uniwersalne <code>MeasureUnit</code> / <code>DurationFormat</code> / zakresy / <code>DateSkeleton</code> / <code>*_to_parts</code>, czysty Blood UCA/CLDR <code>Collator</code> z akceleracją SIMD ASCII, zależne od języka zmiany wielkości liter, bezkopiowe segmentery UAX #29, pełny Unicode MessageFormat 2.0 (LDML Część 9) z <code>service i18n.Mf2Functions</code>, prekompilowany <code>CompiledCatalog</code>, czysty efekt algebraiczny <code>service i18n.Localizer</code>, pseudolokalizację, renderowanie HTML odporne na XSS, obsługę formatów TMS ARB/XLIFF 2.0/PO oraz bezpieczną typowo generację kodu w czasie kompilacji <code>i18n.gen</code> w pakiecie <code>caps: []</code> chronionym przed HashDoS, wraz z 4 opcjonalnymi pakietami towarzyszącymi (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Szybki start w 30 sekund

Dodaj `blood-i18n` do `package.blood` i zablokuj zależności poleceniem `blood pkg lock`:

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

Opcjonalne oficjalne pakiety towarzyszące znajdują się w `pkg/i18n_*` w tej samej przestrzeni roboczej. Konsumenci `.Git` importujący `i18n.time`, `i18n.http`, `i18n.ui` lub `i18n.tui` autoryzują uprawnienia i przechodnie krawędzie FFI w swoim głównym `grants:` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), podczas gdy rdzeń `i18n` wymaga zera `caps` i zera `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Skompiluj obiekt `Catalog` jeden raz i udostępnij `service i18n.Localizer` przez `Localizer.Catalog` (lub pożycz przez `Translator.from_compiled`), aby formatować bogaty HTML MF2 z automatyczną izolacją `<bdi>`, dokładne waluty, rozmiary w bajtach i sprawdzać kierunek RTL bez klonowania katalogu:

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
    let rtl = i18n.Localizer.is_rtl()                                          // false dla de-DE, true dla ar-SA / he
}
```

---

<a id="features"></a>
## Możliwości

| Obszar | Funkcjonalność | Moduły |
|---|---|---|
| **Dane CLDR v48 i `DataProvider`** | Tablice CLDR `48.2.3` offline przypięte przez SHA-256 (lekki rdzeń `BakedProvider` + 16-sekcyjne pakiety binarne `.bdat` v1 bez kopiowania `BlobProvider.from_bytes`) oraz czysty `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL i BiDi** | Podtagi `Copy` (`Language`, `Script`, `Region`), kanoniczne rozszerzenia `-u-` (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), łańcuchy fallback `NonEmptyVec`, prawdopodobne podtagi i aliasy CLDR, RTL dla 37 pism, bezalokacyjne `TextDirection.detect` Unicode 18.0.0. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negocjacja HTTP i POSIX** | Ograniczony parser RFC 9110 `Accept-Language` (`q` w dokładnych tysięcznych, wykluczenia `;q=0`), RFC 4647 Lookup i Filtering, wykrywanie `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-formowa liczba mnoga i zakresy CLDR** | Dokładne reguły główne (224 języki), porządkowe (108 języków) i zakresy liczby mnogiej (91 języków) dla `Zero`, `One`, `Two`, `Few`, `Many`, `Other` na `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Pełny MF2, skompilowany IR i `<bdi>` HTML** | LDML Część 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, własne `:ns:func` (`FunctionRegistry` i `service Mf2Functions`), `@attr`, diagnostyczny `FormatResult`, automatyczna izolacja `FSI`..`PDI` i `<bdi>`, prekompilowany `CompiledMessage`, bezpieczny przed XSS `html.Html` (17 dozwolonych tagów). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Dokładne liczby, 166 walut i zakresy** | Formatowanie 96-bitowego `decimal.Decimal` (grupowanie zachodnie `3,3` i indyjskie `3,2`), 5 systemów liczbowych (`latn`, `arab`, `arabext`, `deva`, `beng`), bezalokacyjne `*_into` i `parse_decimal`, wszystkie 166 aktywnych walut ISO 4217 + 255 domyślnych regionów, style `Standard`/`Accounting`, zlokalizowane zakresy i `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Jednostki, czas trwania, daty i szkielety** | 8-domenowe CLDR `MeasureUnit` (48 jednostek + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), bajty SI/IEC, daty `std.time` z `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` itd.), zakresy dat/czasu, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listy CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Sortowanie, wielkość liter i segmentacja** | Czysty Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 poziomy, reguły językowe, sortowanie numeryczne, `sort_key_into`, `contains`, szybka ścieżka SIMD `std.simd.u8x16`), zależne od języka `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), oraz bezkopiowe UAX #29 `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` z wyjątkami CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS i Audit v2** | Czysty `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budżet `capacity_bytes`, `CompiledCatalog`, bezklonowy `Translator`, parsery/eksportery ARB / odpornego na XXE XLIFF 2.0 / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) oraz `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON i SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Generacja w kompilacji `i18n.gen`** | Generator bezpiecznego typowo kodu wiadomości w czystym Blood (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) emitujący niezawodne funkcje zgodne z `lexicon: true` z kontrolą kluczy/typów w czasie kompilacji oraz wykrywaniem nieużywanych kluczy przez `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Pakiety towarzyszące (`pkg/i18n_*`)

| Pakiet | Ścieżka i `caps` | Możliwości |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` z regułami `Disambiguation`), ładowanie TZif `load_zone` / `load_zone_from_dir`, zlokalizowane nazwy stref (`ZoneNameStyle`) i MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefiks URL z ochroną przed open-redirect `//`, cookie, `Accept-Language`), łączenie `Content-Language` i `Vary`, tagi `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (przekazujące `RequestLocale` + `i18n.Translator`) oraz `layer LocalizedHeadersApp` (plus `provide { i18n.Localizer.Catalog(...) }` bezpośrednio w handlerach tras). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | Konwersja `MessagePart` do `ui.tokens.RichDoc` (`RichStylePalette`), odbicie układu RTL w `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` oraz `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Utwardzone renderowanie ANSI SGR + OSC 8 (`parts_to_ansi`), oczyszczanie `std.text.escape_term_hazards` (`sanitize_terminal_text`), ścisłe `sanitize_link_url` i helpery RTL dla `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Działające przykłady

Każdy przykład to samodzielny kod w Blood `0.0.26`, weryfikowany w odizolowanym obszarze roboczym za pomocą `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Przykład | Co prezentuje |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` w wybranym zakresie, ładowanie katalogu JSON, zlokalizowane komunikaty, jednostki podrzędne `.EUR`, rozmiary w bajtach, sprawdzenie RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + wieloselektorowe `.match`, zakresy `{#bold}` / `{#link}` `MessagePart`, usuwanie adresów XSS `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Indyjskie grupowanie `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, względne `yesterday`, data kalendarzowa, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Zagnieżdżony `Catalog.from_json` + `CatalogAudit` wykrywający polskie `MissingPluralBranch` w zestawieniu z kompletnym 4-formowym katalogiem. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` z warstwami `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` oraz `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, własne `:acme:badge` przez `FunctionRegistry` oraz automatyczna izolacja `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` i formy mnogie), `DurationFormat`, zakresy walut/dat, `DateSkeleton`, `Collator` (`sv`, numeryczny, `contains`), wielkość liter `tr`/`el`/`nl`/`de`, `WordSegmenter` i `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negocjacja żądań `i18n.http` (prefiks URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tagi HTML `hreflang` oraz `Localizer` na żądanie w `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` z `i18n.time` ładujący TZif przez `MemFs`, rozwiązywanie luk DST, zlokalizowane nazwy stref, miasta przykładowe i MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Pełny przepływ pracy `i18n.gen` + formaty TMS ARB / XLIFF 2.0 / Gettext `.po` z `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + odbicie RTL `ui.View` + linki interaktywne) i `i18n.tui` (utwardzone ANSI SGR/OSC 8 + `tui.TestApp` + oczyszczanie zagrożeń terminala). |

---

<a id="benchmarks"></a>
## Zmierzone wyniki wydajności

Pomiary wykonane na Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Benchmark | Obciążenie | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` szybka ścieżka SIMD `u8x16` ASCII (0 alokacji) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 6-formowa liczba mnoga arabska + słoweńska + litewska (0 alokacji) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Liczba mnoga główna: polski + rosyjski + francuski (0 alokacji) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alokacji) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` liczba mnoga + zakres + waluta + miesiąc | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` z grupowaniem indyjskim `3,2` (0 alokacji) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` dla ISO 4217 `Decimal` (0 alokacji) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` dla `"1.234.567,89"` w `de-DE` (0 alokacji) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Normalizacja cyfr wschodnioarabskich (`ar-SA`) + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Prekompilowana liczba mnoga ICU1 + bezpieczny przed XSS HTML `*_into` (0 alokacji) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | Bezklonowy `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` na `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | Kanonizacja 3 tagów BCP 47 (podtagi `Copy`) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` style `Long` + `Digital` (0 alokacji) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Prekompilowany MF2 `:datetime` + automatyczne `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` jednostki proste + złożone `Per` (0 alokacji) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | Prekompilowany MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Zlokalizowane zakresy walut, dat i jednostek `*_range_into` (0 alokacji) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | Zależne od języka `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Interpretowana liczba mnoga ICU1 + bezpieczny przed XSS `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 5-wpisowy `Accept-Language` wśród 15 języków | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | Parsowanie zagnieżdżonego JSON i spłaszczanie w `SecureMap` | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | Parsowanie katalogu ARB + ekstrakcja metadanych `@key` | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | Interpretowany MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + reguły, 0 alokacji) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | Bezkopiowe UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | Parsowanie katalogów XLIFF 2.0 + Gettext `.po` | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 (ASCII/QC + NFD + CCC + Hangul, 0 alokacji) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Analiza i emisja kodu `i18n.gen` dla ARB/XLIFF/PO | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## Zastosowanie produkcyjne

[**Tiny Blood**](https://tinyblood.com/) używa `blood-i18n` na produkcji do obsługi studia kompresji obrazów i narzędzia CLI działającego bez przechowywania danych i z priorytetem prywatności w **15 językach** oraz na **180 zlokalizowanych trasach HTML renderowanych po stronie serwera**, obsługując negocjację HTTP `Accept-Language`, zlokalizowane komunikaty błędów API, słowniki klienckie, liczbę mnogą CLDR oraz formatowanie bajtów, liczb i walut z jednej bazy kodu w czystym Blood.

---

<a id="compatibility"></a>
## Kompatybilność i weryfikacja

- **Łańcuch narzędzi i platformy:** Zbudowano dla Blood `0.0.26`; zweryfikowano natywnie na macOS (Apple Silicon), Linuxie (`x86_64` / `aarch64`), w maszynie wirtualnej Blood VM oraz dla mechanicznie potwierdzonego celu `wasm32-unknown-unknown` bez żadnych importów (`338,190` (`76,261` core) B / budżet `360,000` B poprzez `./scripts/verify-wasm.sh`).
- **Zgodność ze standardami:** Zweryfikowano mechanicznie offline na oficjalnych zestawach testów Unicode MF2 WG (`LDML48.2`, **461/461** = **100.0%**, `0` wykluczeń; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** głównych, **1,174/1,174** porządkowych, **441/441** zakresów, **166/166** walut ISO 4217, **37/37** symboli liczbowych, **452/452** bazowych `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) oraz CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted w `blood test`, `434,107/434,107` łącznie); zobacz [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Bezpieczeństwo i limity DoS:** Wymusza ścisłe limity bajtów wejściowych, głębokości zagnieżdżenia, gałęzi, deklaracji, kluczy katalogu, TMS/codegen, `MAX_DATA_BLOB_BYTES` oraz `std.SecureMap` `capacity_bytes` z arytmetyką odporną na przepełnienie (`a > limit || b > limit - a`), a także odporny na XXE parser XLIFF 2.0 i zabezpieczenia pakietów towarzyszących; zobacz [SECURITY.md](../../SECURITY.md).
- **Zestaw weryfikacyjny:**

```sh
./scripts/gate.sh                      # Harness, architektura, sensory, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 przykładów, codegen, wasm32 bez importów
blood test --fuzz 10s --tag fuzz       # Fuzzing VM sterowany pokryciem dla 34 celów fuzz
blood test --asan --skip-tag fuzz      # Natywny zestaw testów AddressSanitizer
blood test --ubsan --skip-tag fuzz     # Natywny zestaw testów UndefinedBehaviorSanitizer (191/191)
blood bench --samples 10               # Statystyczne mikrobenchmarki (-O3)
```

---

<a id="roadmap"></a>
## Stabilność i mapa drogowa (`v1.2.0`)

`blood-i18n` `v1.2.0` dostarcza **oficjalną jakość pierwszej klasy dla `pkg/i18n` języka Blood**: zamrożone publiczne API SemVer `1.0` z kontraktami `ensures`, 100% pokrycia dokumentacją `///` (`750/750` `blood map --docs`), `0` ostrzeżeń `lexicon: true` i `--dead`, weryfikowaną offline zgodność CLDR v48 + MF2 WG przypiętą przez SHA-256, generację kodu `i18n.gen`, obsługę TMS ARB/XLIFF 2.0/PO oraz 4 opcjonalne pakiety towarzyszące (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`), przy zachowaniu czystego rdzenia `pkg/i18n` (`caps: []`, 0-import WASM).

> [!NOTE]
> **Zobowiązanie stabilności SemVer `1.0.0`:** Publiczne API w `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` oraz `i18n.tui` podlegają [Semantic Versioning](https://semver.org/) w całej linii `1.x`, podczas gdy przypięcia narzędzi śledzą wydania Blood `0.0.x`. Dalsze kierunki po `1.0` opisano w [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Współtworzenie i licencja

Zapraszamy do zgłaszania poprawek i ulepszeń. Przed wysłaniem pull requestu przeczytaj [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) oraz [CHANGELOG.md](../../CHANGELOG.md).

Jeśli `blood-i18n` pomaga w Twoim projekcie Blood, rozważ dodanie gwiazdki repozytorium lub [wsparcie rozwoju na GitHub Sponsors](https://github.com/sponsors/FernandoX7).

Udostępniono na podstawie [licencji MIT](../../LICENSE).
