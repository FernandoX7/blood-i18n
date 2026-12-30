<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblemat blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacjonalizacja i Unicode MessageFormat 2.0 w czystym Blood dla kodu natywnego i WebAssembly bez importów</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Dokładny 96-bitowy Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · Collator SIMD 10,97 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importów"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licencja MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Skan HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 i MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Dokładny 96-bitowy Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produkcja · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Dlaczego blood-i18n?</a> ·
  <a href="#quick-start">Szybki start</a> ·
  <a href="#features">Funkcje</a> ·
  <a href="../GUIDE.md">Przewodnik</a> ·
  <a href="../ARCHITECTURE.md">Architektura</a> ·
  <a href="#examples">Przykłady</a> ·
  <a href="#benchmarks">Wydajność</a> ·
  <a href="../CONFORMANCE.md">Zgodność</a> ·
  <a href="#used-in-production">Produkcja</a> ·
  <a href="#compatibility">Kompatybilność</a> ·
  <a href="#roadmap">Stabilność</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Czysty Blood 0.0.28 · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 importów WASM</b><br><sub><code>73 KB</code> rdzeń (<code>73,188</code> B) · <code>333 KB</code> pełny</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 liczby mnogie · 166 walut · 48 jednostek</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Samodzielny, sprawdzony w produkcji workspace internacjonalizacji dla Blood <code>0.0.28</code>: czysty rdzeń <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, dokładny <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/wielkość liter/UAX #29, pełny MF2, efekty algebraiczne, HTML bezpieczny przed XSS, interoperacyjność TMS i typowana generacja kodu <code>i18n.gen</code>) oraz 4 odizolowane pakiety towarzyszące (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Dlaczego `blood-i18n`?

| Wyróżnik | Zweryfikowany dowód inżynierski |
|---|---|
| **Czysty Blood `caps: []` i WASM bez importów** | Zero wiązań C++ ICU4C, zero FFI i zero `std.Unsafe`. Kompiluje się z LTO tree-shaking do **`73,188` B** macOS / **`75,669` B** Ubuntu CI w minimalnym rdzeniu (`<= 90 KB`) i **`333,313` B** macOS / **`342,277` B** Ubuntu CI w pełnej sondzie (`<= 360 KB`) przy **`0` importach hosta**. |
| **Dokładna 96-bitowa arytmetyka `Decimal`** | Wszystkie liczby, procenty, jednostki miar i waluty ISO 4217 (wszystkie **166** aktywnych walut, 0/2/3/4 miejsca po przecinku) korzystają z dokładnego `decimal.Decimal` i `std.i64.unsigned_abs`, bez błędów zmiennoprzecinkowych IEEE-754. |
| **Natywne efekty algebraiczne Blood** | Oddziel logikę aplikacji (`needs { i18n.Localizer }` z domyślnymi parametrami `service` w Blood `0.0.28`) od danych (`DataProvider.Baked` / zero-copy `DataProvider.Blob`), własnych funkcji `:ns:func` (`service Mf2Functions`) i pseudolokalizacji QA (`Localizer.Pseudo(.EnXa \| .ArXb)`) bez klonowania katalogów. |
| **Bezpieczeństwo typów w kompilacji (`i18n.gen`)** | Kompiluj katalogi JSON, ARB, odporny na XXE XLIFF 2.0 i Gettext `.po` do niezawodnych funkcji Blood: `blood check` odrzuca brakujące klucze lub błędne typy, a `blood lint --dead` automatycznie wykrywa nieużywane klucze. |
| **100,0% oficjalnej zgodności z Unicode** | **461/461 (100,0%, `0` wykluczeń)** w oficjalnym zestawie Unicode MF2 WG `LDML48.2`, **100,0%** w opartym na `std.text` Unicode 18.0.0 NFC (`1,452/1,452` w `blood test`, `20,171/20,171` pełny zestaw, `900.3 ns`), **100,0%** w liczbach mnogich/walutach CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break i UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Gorące ścieżki poniżej 15 ns i zero alokacji** | **`10.97 ns`** SIMD ASCII `Collator`, **`12.65-14.44 ns`** liczby mnogie 6-formowe/główne, **`27.56 ns`** niemieckie `parse_decimal` oraz **`34.19-37.85 ns`** liczby indyjskie, `DataProvider.Baked` i waluty ISO 4217 (`-O3`), strzeżone przez **`29`** testów `@budget(max_heap_allocs: 0)`. |
| **Gotowe paczki `.bdat` w GitHub Releases** | Domyślnie lekki rdzeń wbudowany lub pobranie zweryfikowanych przez SHA-256 `cldr48-core.bdat` (`3,9 MiB`) i `cldr48-full.bdat` (`5,9 MiB`, 459 lokali liczbowych i 7 788 prawdopodobnych podtagów) + `SHA256SUMS.txt` z [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) i zero-copy montaż przez `BlobProvider.from_bytes`. |
| **Sprawdzone produkcyjnie w skali** | Napędza [**Tiny Blood**](https://tinyblood.com/) w **15 językach** i **180 lokalizowanych trasach renderowanych po stronie serwera** z jednej bazy kodu w czystym Blood. |

---

<a id="quick-start"></a>
## Szybki start w 30 sekund

Dodaj `blood-i18n` do `package.blood` i zablokuj zależności poleceniem `blood pkg lock`:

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

Opcjonalne oficjalne pakiety towarzyszące znajdują się w `pkg/i18n_*` w tym samym workspace. Konsumenci `.Git` importujący `i18n.time`, `i18n.http`, `i18n.ui` lub `i18n.tui` autoryzują przechodnie uprawnienia i krawędzie FFI w głównym `grants:` z jawnym `source: .Blood` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), natomiast rdzeń `i18n` nie wymaga żadnych `caps` ani `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Skompiluj `Catalog` raz i udostępnij `service i18n.Localizer` przez `Localizer.Catalog` (lub pożycz przez `Translator.from_compiled`), aby bez klonowania katalogu i z domyślnymi parametrami `service` Blood `0.0.28` renderować bogaty HTML MF2 z automatyczną izolacją `<bdi>`, dokładne waluty, jednostki bajtowe i sprawdzanie RTL:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // domyślny parametr CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false dla de-DE, true dla ar-SA / he
}
```

Potrzebujesz wszystkich 459 lokali liczbowych CLDR i 7 788 prawdopodobnych podtagów? Pobierz `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` z GitHub Releases i zamontuj zero-copy przez `BlobProvider.from_bytes` -- zobacz [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Możliwości

| Obszar | Funkcje | Moduły |
|---|---|---|
| **Dane CLDR v48 i `DataProvider`** | Offline tablice CLDR `48.2.3` przypięte SHA-256 (lekki rdzeń `BakedProvider` + zero-copy 16-sekcyjne paczki `.bdat` v1 `BlobProvider.from_bytes` publikowane w GitHub Releases) i czysty `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL i BiDi** | Podtagi inline `Copy` (`Language`, `Script`, `Region`), kanoniczne rozszerzenia `-u-` (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), łańcuchy fallback `NonEmptyVec`, prawdopodobne podtagi i aliasy CLDR, RTL 37 pism, bezalokacyjne Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negocjacja HTTP i POSIX** | Ograniczony parser RFC 9110 `Accept-Language` (`q` w dokładnych tysięcznych, wykluczenia `;q=0`), RFC 4647 Lookup i Filtering, wykrywanie `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-formowe liczby mnogie CLDR i zakresy** | Dokładne reguły główne (224 języki), porządkowe (108 języków) i zakresy mnogie (91 języków) dla `Zero`, `One`, `Two`, `Few`, `Many`, `Other` na `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Pełny MF2, IR i `<bdi>` HTML** | LDML Część 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, własne `:ns:func` (`FunctionRegistry` i `service Mf2Functions`), `@attr`, diagnostyczny `FormatResult`, automatyczna izolacja `FSI`..`PDI` i `<bdi>`, prekompilowany `CompiledMessage`, bezpieczny przed XSS `html.Html` (17 dozwolonych tagów). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Dokładne liczby, 166 walut i zakresy** | Formatowanie 96-bitowego `decimal.Decimal` (grupowanie zachodnie `3,3` i indyjskie `3,2`), 5 systemów liczbowych (`latn`, `arab`, `arabext`, `deva`, `beng`), bezalokacyjne `*_into` i `parse_decimal`, wszystkie 166 aktywnych walut ISO 4217 + 255 domyślnych regionów, style `Standard`/`Accounting`, zlokalizowane zakresy i `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Jednostki, czasy trwania, daty i nazwy** | 8-domenowy CLDR `MeasureUnit` (48 jednostek + złożone `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), bajty SI/IEC, daty `std.time` z `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` itd.), zakresy dat/czasu, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listy CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Sortowanie, NFC, wielkość liter i segmentacja** | Czysty Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 poziomy, reguły językowe, sortowanie numeryczne, `sort_key_into`, `contains`, szybka ścieżka SIMD `std.simd.u8x16`), oparty na `std.text` Unicode 18.0.0 NFC (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, bezalokacyjna ścieżka ASCII/`< U+0300`, `900.3 ns`, 100% `NormalizationTest.txt`), zależne od języka `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), oraz zero-copy UAX #29 `WordSegmenter` (`is_word_like`) + tłumiący skróty CLDR `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS i Audit v2** | Czysty `service i18n.Localizer` z parametrami domyślnymi (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budżet `capacity_bytes`, `CompiledCatalog`, bezklonowy `Translator`, parsery/eksportery ARB / odpornego na XXE XLIFF 2.0 / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) i `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON i SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Generacja kodu `i18n.gen`** | Czysty Blood (`caps: []`) typowany generator funkcji wiadomości (`generate_from_catalog`, `generate_from_sources`) zgodny z `lexicon: true`, ze statyczną kontrolą kluczy/typów i wykrywaniem martwych kluczy przez `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Pakiety towarzyszące (`pkg/i18n_*`)

| Pakiet | Ścieżka i `caps` | Funkcje |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` z `Disambiguation` dla luk/nakładek DST), ładowanie TZif `load_zone` / `load_zone_from_dir`, zlokalizowane nazwy stref (`ZoneNameStyle`) i MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefiks URL z ochroną przed open-redirect `//` i `/\`, cookie, `Accept-Language`), łączenie nagłówków `Content-Language` i `Vary`, tagi `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` i `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | `MessagePart` do `ui.tokens.RichDoc` (`RichStylePalette`), odbicie RTL w `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), utwardzone zlokalizowane okna `ui.Alert` (`localized_alert`, `localizer_alert`), `safe_link_href` i `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Utwardzone renderowanie ANSI SGR + OSC 8 (`parts_to_ansi`), neutralizacja `std.text.escape_term_hazards` (`sanitize_terminal_text`), ścisła `sanitize_link_url` i pomocniki RTL dla `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Przykłady do uruchomienia

Każdy przykład to samodzielny kod Blood `0.0.28` weryfikowany w izolowanym workspace przez `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Przykład | Co prezentuje |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator`, ładowanie katalogu JSON, komunikaty zlokalizowane, jednostki podrzędne `.EUR`, rozmiary bajtowe, sprawdzanie RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + wieloselektorowe `.match`, segmenty `MessagePart` `{#bold}` / `{#link}`, usuwanie XSS z URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Grupowanie indyjskie `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, względne `yesterday`, data cywilna, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Zagnieżdżony `Catalog.from_json` + `CatalogAudit` wykrywający polskie `MissingPluralBranch` vs czysty katalog 4-formowy. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` z `Localizer.Catalog`, domyślnymi parametrami `service` Blood `0.0.28`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` i `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, własne `:acme:badge` przez `FunctionRegistry` i automatyczna izolacja `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` i liczby mnogie), `DurationFormat`, zakresy walut/dat, `DateSkeleton`, `Collator` (`sv`, numeryczny, `contains`), wielkość liter `tr`/`el`/`nl`/`de`, `WordSegmenter` i `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negocjacja żądań `i18n.http` (prefiks URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tagi HTML `hreflang` i `Localizer` na żądanie w `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` ładujący TZif z `MemFs`, rozwiązywanie luk DST, nazwy stref, miasta przykładowe i MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Pełny przepływ `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` ze `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + lustrzane RTL w `ui.View` + utwardzone zlokalizowane `ui.Alert` + linki interaktywne) i `i18n.tui` (utwardzone ANSI SGR/OSC 8 + `tui.TestApp` + oczyszczanie terminala). |

---

<a id="benchmarks"></a>
## Zmierzona wydajność

Zmierzono na Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, szczytowy RSS `2.5-3.1 MiB`):

| Benchmark | Obciążenie | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Szybka ścieżka ASCII SIMD `u8x16` w `Collator.compare` (0 alokacji) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6-formowe liczby mnogie arabski + słoweński + litewski (0 alokacji) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Liczby mnogie główne polski + rosyjski + francuski (0 alokacji) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` dla `"1.234.567,89"` w `de-DE` (0 alokacji) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 alokacji) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` grupowanie indyjskie `3,2` (0 alokacji) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + zakres + waluta + miesiąc | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Normalizacja cyfr arabskich (`ar-SA`) + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alokacji) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Prekompilowany plural ICU1 + bezpieczny przed XSS HTML `*_into` (0 alokacji) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | Bezklonowy `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | Kanonizacja 3 tagów BCP 47 (podtagi `Copy`) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` do `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` style `Short` + `Digital` (0 alokacji) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Prekompilowany MF2 `:datetime` + automatyczne `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` jednostki proste + złożone `Per` (0 alokacji) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | Prekompilowany MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Zlokalizowane zakresy waluty, daty i jednostek `*_range_into` (0 alokacji) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | Zależne od języka `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Interpretowany plural ICU1 + bezpieczny przed XSS `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` z 5 wpisami wobec 15 lokali | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Parsowanie zagnieżdżonego JSON i spłaszczanie `SecureMap` | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` przez `std.text` UAX #15 (0 alokacji) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | Parsowanie katalogu ARB + ekstrakcja metadanych `@key` | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | Interpretowany MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + reguły, 0 alokacji) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | Zero-copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | Parsowanie katalogów XLIFF 2.0 + Gettext `.po` | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Pełna analiza i generacja `i18n.gen` z ARB/XLIFF/PO | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Używane w produkcji

[**Tiny Blood**](https://tinyblood.com/) używa `blood-i18n` produkcyjnie do napędzania bezmagazynowego, dbającego o prywatność studia kompresji obrazów i CLI w **15 językach** oraz **180 lokalizowanych trasach HTML renderowanych po stronie serwera**, obsługując negocjację HTTP `Accept-Language`, lokalizowane błędy API, słowniki klienta, liczby mnogie CLDR oraz formatowanie bajtów, liczb i walut z jednej bazy w czystym Blood.

---

<a id="compatibility"></a>
## Kompatybilność i weryfikacja

- **Toolchain i platformy:** Zbudowane dla Blood `0.0.28`; zweryfikowane natywnie na macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), w maszynie wirtualnej Blood oraz mechanicznie w 0-importowym `wasm32-unknown-unknown` (`73,188` B macOS / `75,669` B Ubuntu CI minimalny rdzeń wobec limitu `90,000` B; `333,313` B macOS / `342,277` B Ubuntu CI pełna sonda wobec limitu `360,000` B przez `./scripts/verify-wasm.sh`).
- **Zgodność ze standardami:** Zweryfikowana mechanicznie offline z oficjalnymi zestawami Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100,0%**, `0` wykluczeń), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** w `blood test`, `20,171/20,171` pełny zestaw), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** główne, **1,174/1,174** porządkowe, **441/441** zakresy mnogie, **166/166** walut ISO 4217, **37/37** symboli liczbowych, **452/452** rdzeniowych `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) oraz CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted w `blood test`, `434,107/434,107` pełny zestaw); zobacz [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Bezpieczeństwo i limity DoS:** Egzekwuje ścisłe limity bajtów wejścia, głębokości, gałęzi, deklaracji, kluczy, TMS/codegen, `MAX_DATA_BLOB_BYTES` i `capacity_bytes` `std.SecureMap` arytmetyką odporną na przepełnienia (`a > limit || b > limit - a`), odporny na XXE parser XLIFF 2.0 oraz zabezpieczenia pakietów towarzyszących (w tym `localized_alert`/`localizer_alert` spełniające niezmienniki `ui.Window.show_alert`); sprawdzone w **35/35** 10s fuzzerach VM (`837,930` przypadków, `0` pułapek), `229/229` testach dev, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` strażnikach `@budget(max_heap_allocs: 0)`, `752/752` elementach `pub` + `708/708` polach/wariantach/operacjach (`scripts/arch_docs.py`) i `35/35` testach sensorów; zobacz [SECURITY.md](../../SECURITY.md).
- **Dokumentacja i zestaw weryfikacyjny:** Przeczytaj [docs/GUIDE.md](../GUIDE.md) oraz [docs/ARCHITECTURE.md](../ARCHITECTURE.md) lub odtwórz lokalnie:

```sh
./scripts/gate.sh                      # 8-etapowa bramka: harness, architektura, sensory, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 przykładów + core/full/subset BDAT E2E, codegen, podwójny 0-import wasm32
blood test --fuzz 10s --tag fuzz       # Fuzzing VM sterowany pokryciem dla 35 celów
blood test --asan --skip-tag fuzz      # Natywny pakiet AddressSanitizer (194/194)
blood test --ubsan --skip-tag fuzz     # Natywny pakiet UndefinedBehaviorSanitizer (194/194)
blood bench --samples 10               # Statystyczne mikrobenchmarki (-O3, 31 testów)
```

---

<a id="roadmap"></a>
## Stabilność i plan rozwoju (`v1.3.1`)

`blood-i18n` `v1.3.1` wprowadza utwardzoną walidację hostów URL w `scripts/markdown_links.py` (`35/35` testów sensorów, rozwiązując CodeQL CWE-20) na bazie pełnego wsparcia dla **Blood `0.0.28`** (100% wsteczna zgodność SemVer z `v1.0.0`--`v1.3.0`): domyślne parametry operacji `service` (`Localizer`, `localizer_*`, `Translator` i `DataProvider`), czyste `caps: []` utwardzone kreatory zlokalizowanych okien `ui.Alert` w `i18n.ui`, oraz pełną konsolidację Unicode 18.0.0 UAX #15 na `std.text` (`-30,069` B zduplikowanych tablic, **3,34x** szybsze `normalize_nfc_into` `900.3 ns`, 0-importowy WASM zmniejszony do **`73,188` B** macOS / **`75,669` B** Linux minimalny rdzeń i **`333,313` B** macOS / **`342,277` B** Linux pełny [`17,723` B zapasu na Linux]), w parze z **461/461 (100,0%, `0` wykluczeń)** MF2 WG, automatycznymi deterministycznymi paczkami `.bdat` + `SHA256SUMS.txt` w GitHub Releases, `752/752` elementami `pub` + `708/708` polami/wariantami/operacjami (`scripts/arch_docs.py`), `0` ostrzeżeniami `lexicon: true` i `--dead`, `35/35` celami fuzzingu oraz 4 utwardzonymi pakietami towarzyszącymi (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) przy ścisłym zachowaniu `pkg/i18n` `caps: []`.

> [!NOTE]
> **Zobowiązanie stabilności SemVer `1.0.0`:** Publiczne API w `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` oraz `i18n.tui` podlegają [Semantic Versioning](https://semver.org/) we wszystkich wydaniach `1.x`, podczas gdy przypięcia toolchaina śledzą wydania Blood `0.0.x`. Zobacz kierunek po `1.0` w [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Współpraca i licencja

Zapraszamy do współtworzenia. Przed otwarciem pull requestu przeczytaj [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) oraz [CHANGELOG.md](../../CHANGELOG.md).

Jeśli `blood-i18n` pomaga w Twoim projekcie Blood, rozważ dodanie gwiazdki repozytorium lub [wsparcie rozwoju na GitHub](https://github.com/sponsors/FernandoX7).

Udostępniane na [Licencji MIT](../../LICENSE).
