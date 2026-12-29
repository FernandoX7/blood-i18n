<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Znak blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacjonalizacja w czystym Blood i Unicode MessageFormat 2.0 dla natywnych celów i WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Dokładny 96-bitowy Decimal · CLDR v48 · MF2 WG 450/450 · Liczba mnoga 10,9 ns</i>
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
    <td align="center" width="25%"><b>0 importów WASM</b><br><sub><code>350,122</code> B / budżet <code>360,000</code> B</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 główne · 108 porządkowe · 166 walut</sub></td>
    <td align="center" width="25%"><b>MF2 WG · 450/450</b><br><sub>LDML Część 9 · Auto BiDi &lt;bdi&gt;</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) to samodzielna biblioteka internacjonalizacji dla języka Blood <code>0.0.26</code>. Łączy podtagi <code>Copy</code> BCP 47, wykrywanie i izolację BiDi Unicode 18.0.0, dane CLDR v48 offline przypięte przez SHA-256 z wymiennym <code>service i18n.DataProvider</code>, pełny Unicode MessageFormat 2.0 (LDML Część 9) z <code>service i18n.Mf2Functions</code>, prekompilowany <code>CompiledCatalog</code>, czysty efekt algebraiczny <code>service i18n.Localizer</code>, pseudolokalizację oraz renderowanie HTML odporne na XSS w pakiecie <code>caps: []</code> chronionym przed HashDoS.</sub></p>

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
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.4.1" }
        }
    ]
}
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
| **Dane CLDR v48 i `DataProvider`** | Tablice CLDR `48.2.3` offline przypięte przez SHA-256 (lekki rdzeń `BakedProvider` + pakiety binarne `.bdat` v1 bez kopiowania `BlobProvider.from_bytes`) oraz czysty `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob.blood`, `data/cldr_*.blood` |
| **BCP 47, RTL i BiDi** | Podtagi `Copy` (`Language`, `Script`, `Region`), kanoniczne rozszerzenia `-u-` (`ca`, `co`, `hc`, `ms`, `nu`), łańcuchy fallback `NonEmptyVec`, prawdopodobne podtagi i aliasy CLDR, RTL dla 37 pism, bezalokacyjne `TextDirection.detect` Unicode 18.0.0. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negocjacja HTTP i POSIX** | Ograniczony parser RFC 9110 `Accept-Language` (`q` w dokładnych tysięcznych, wykluczenia `;q=0`), RFC 4647 Lookup i Filtering, wykrywanie `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-formowa liczba mnoga i zakresy CLDR** | Dokładne reguły główne (224 języki), porządkowe (108 języków) i zakresy liczby mnogiej (91 języków) dla `Zero`, `One`, `Two`, `Few`, `Many`, `Other` na `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Pełny MF2, skompilowany IR i `<bdi>` HTML** | LDML Część 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, własne `:ns:func` (`FunctionRegistry` i `service Mf2Functions`), `@attr`, diagnostyczny `FormatResult`, automatyczna izolacja `FSI`..`PDI` i `<bdi>`, prekompilowany `CompiledMessage`, bezpieczny przed XSS `html.Html` (17 dozwolonych tagów). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Dokładne liczby i 166 walut** | Formatowanie 96-bitowego `decimal.Decimal` (grupowanie zachodnie `3,3` i indyjskie `3,2`), 5 systemów liczbowych (`latn`, `arab`, `arabext`, `deva`, `beng`), bezalokacyjne `*_into` i `parse_decimal`, wszystkie 166 aktywnych walut ISO 4217 + 255 domyślnych regionów, style `Standard` i `Accounting`. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Jednostki, daty, listy i nazwy** | Bajty SI/IEC, `MP`, `px`, `ms`, `dB`, daty kalendarzowe `std.time` z `CalendarForm` (`Format` i `Standalone`), `RelativeStyle.Auto`, listy CLDR, `Intl.DisplayNames` (`language`, `script`, `region`, `currency`). | `units.blood`, `datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` i Audit v2** | Czysty `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budżet `capacity_bytes`, `CompiledCatalog`, bezklonowy `Translator` oraz `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON i SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## Zmierzone wyniki wydajności

Pomiary wykonane na Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Benchmark | Obciążenie | Mediana (ns/iter) | p95 (ns/iter) | Szczytowy RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | Liczba mnoga główna: polski + rosyjski + francuski (0 alokacji) | `10.85` | `11.30` | `2.4 MiB` |
| `i18n.bench_plural_arabic_slovenian` | 6-formowa liczba mnoga arabska + słoweńska + litewska (0 alokacji) | `11.26` | `11.69` | `2.4 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` liczba mnoga + zakres + waluta + miesiąc | `20.35` | `20.53` | `2.5 MiB` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alokacji) | `27.17` | `28.98` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` z grupowaniem indyjskim `3,2` (0 alokacji) | `31.82` | `33.09` | `2.5 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` dla ISO 4217 `Decimal` (0 alokacji) | `36.98` | `37.39` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` dla `"1.234.567,89"` w `de-DE` (0 alokacji) | `38.01` | `39.19` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | Normalizacja cyfr wschodnioarabskich (`ar-SA`) + `parse_decimal` | `43.25` | `43.32` | `2.5 MiB` |
| `i18n.bench_compiled_message_plural_html` | Prekompilowana liczba mnoga ICU1 + bezpieczny przed XSS HTML `*_into` (0 alokacji) | `66.38` | `72.60` | `2.6 MiB` |
| `i18n.bench_locale_parse` | Kanonizacja 3 tagów BCP 47 (podtagi `Copy`) | `71.59` | `72.98` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | Bezklonowy `Translator.from_compiled` + `html_into` | `92.29` | `93.00` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Prekompilowany MF2 `:datetime` + automatyczne `<bdi>` `html_into` | `141.1` | `142.7` | `2.7 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `145.3` | `147.0` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | Prekompilowany MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `146.6` | `150.3` | `2.7 MiB` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` na `es`) + `html_into` | `147.3` | `148.6` | `2.7 MiB` |
| `i18n.bench_negotiate_lookup` | 5-wpisowy `Accept-Language` wśród 15 języków | `285.0` | `298.3` | `2.5 MiB` |
| `i18n.bench_format_message_plural_html` | Interpretowana liczba mnoga ICU1 + bezpieczny przed XSS `html.Html` | `309.7` | `315.7` | `2.6 MiB` |
| `i18n.bench_catalog_from_json` | Parsowanie zagnieżdżonego JSON i spłaszczanie w `SecureMap` | `424.6` | `429.2` | `2.5 MiB` |
| `i18n.bench_mf2_match_markup` | Interpretowany MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,156.3` | `1,228.0` | `2.8 MiB` |

---

<a id="used-in-production"></a>
## Zastosowanie produkcyjne

[**Tiny Blood**](https://tinyblood.com/) używa `blood-i18n` na produkcji do obsługi studia kompresji obrazów i narzędzia CLI działającego bez przechowywania danych i z priorytetem prywatności w **15 językach** oraz na **180 zlokalizowanych trasach HTML renderowanych po stronie serwera**, obsługując negocjację HTTP `Accept-Language`, zlokalizowane komunikaty błędów API, słowniki klienckie, liczbę mnogą CLDR oraz formatowanie bajtów, liczb i walut z jednej bazy kodu w czystym Blood.

---

<a id="compatibility"></a>
## Kompatybilność i weryfikacja

- **Łańcuch narzędzi i platformy:** Zbudowano dla Blood `0.0.26`; zweryfikowano natywnie na macOS (Apple Silicon), Linuxie (`x86_64` / `aarch64`), w maszynie wirtualnej Blood VM oraz dla mechanicznie potwierdzonego celu `wasm32-unknown-unknown` bez żadnych importów (`350,122` B / budżet `360,000` B poprzez `./scripts/verify-wasm.sh`).
- **Zgodność ze standardami:** Zweryfikowano mechanicznie offline na oficjalnych zestawach testów Unicode MF2 WG (`LDML48.2`, **450/450** testów nie-NFC zdanych; 11 przypadków NFC udokumentowano) oraz Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** głównych, **1,174/1,174** porządkowych, **441/441** zakresów, **166/166** walut ISO 4217, **37/37** symboli liczbowych, **452/452** bazowych `likelySubtags`); zobacz [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Bezpieczeństwo i limity DoS:** Wymusza ścisłe limity bajtów wejściowych, głębokości zagnieżdżenia, gałęzi, deklaracji, kluczy katalogu, `MAX_DATA_BLOB_BYTES` oraz `std.SecureMap` `capacity_bytes` z arytmetyką odporną na przepełnienie (`a > limit || b > limit - a`); zobacz [SECURITY.md](../../SECURITY.md).
- **Zestaw weryfikacyjny:**

```sh
./scripts/gate.sh                      # Harness, architektura, sensory, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 7 przykładów, wasm32 bez importów
blood test --fuzz 10s --tag fuzz       # Fuzzing VM sterowany pokryciem dla 16 celów fuzz
blood test --asan --skip-tag fuzz      # Natywny zestaw testów AddressSanitizer
blood bench --samples 5                # Statystyczne mikrobenchmarki (-O3)
```

---

<a id="roadmap"></a>
## Mapa drogowa i status przed 1.0

`blood-i18n` jest aktywnie rozwijane z myślą o **najwyższej, oficjalnej jakości pakietu `pkg/i18n` dla języka Blood** (`v1.0.0`): na bazie offline'owego potoku CLDR v48, wymiennego `service i18n.DataProvider`, pełnej zgodności Unicode MF2 oraz automatycznej izolacji BiDi z `v0.4.0` kolejne wydania dodadzą uniwersalne jednostki `MeasureUnit` i zakresy CLDR, sortowanie Unicode UCA (`Collator`), bezpieczną typowo generację kodu w czasie kompilacji (`i18n.gen`) oraz integracje z ekosystemem (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Zarówno Blood (`0.0.x`), jak i `blood-i18n` (`0.x`) są przed wersją 1.0 i szybko się rozwijają. Kolejne wydania poboczne w drodze do `v1.0.0` mogą wprowadzać zamierzone zmiany niekompatybilne w API. Szczegółowe kamienie milowe i cele projektowe znajdziesz w [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Współtworzenie i licencja

Zapraszamy do zgłaszania poprawek i ulepszeń. Przed wysłaniem pull requestu przeczytaj [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) oraz [CHANGELOG.md](../../CHANGELOG.md).

Jeśli `blood-i18n` pomaga w Twoim projekcie Blood, rozważ dodanie gwiazdki repozytorium lub [wsparcie rozwoju na GitHub Sponsors](https://github.com/sponsors/FernandoX7).

Udostępniono na podstawie [licencji MIT](../../LICENSE).
