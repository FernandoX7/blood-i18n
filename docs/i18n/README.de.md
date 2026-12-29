<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n Emblem" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internationalisierung und Unicode MessageFormat 2.0 in reinem Blood für Nativ und WebAssembly</b><br>
  <i>Kein FFI · Kein <code>std.Unsafe</code> · <code>caps: []</code> · Exakte 96-Bit-Dezimalzahlen · CLDR v48 · 7,51 ns Pluralregeln</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Kein FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 Importe"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT-Lizenz"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL-Blood-Scan"></a>
  <br>
  <a href="#features"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Exakte 96-Bit-Dezimalzahl"></a>
  <a href="#examples"><img src="https://img.shields.io/badge/15--Locale-Verified-0284C7?style=flat" alt="Für 15 Sprachen verifiziert"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produktiv · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Schnellstart</a> ·
  <a href="#features">Funktionen</a> ·
  <a href="#examples">Beispiele</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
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
    <td align="center" width="25%"><b>0 WASM-Importe</b><br><sub>Verifiziert für <code>wasm32-unknown-unknown</code></sub></td>
    <td align="center" width="25%"><b>7,51 ns · 0 Allokationen</b><br><sub>6-stufige CLDR-v48-Pluralregeln</sub></td>
    <td align="center" width="25%"><b>15 Sprachen · MF2</b><br><sub>LDML Teil 9 &amp; exaktes Decimal</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) ist eine eigenständige Internationalisierungsbibliothek für Blood <code>0.0.26</code>. Sie vereint Inline-<code>Copy</code>-BCP-47-Sprachtags, RFC-4647-Aushandlung, 6-Kategorien-Pluralregeln nach CLDR v48, Unicode MessageFormat 2.0, vorkompiliertes <code>CompiledCatalog</code>, den reinen algebraischen Effekt <code>service i18n.Localizer</code>, Pseudolokalisierung und XSS-sicheres HTML-Rendering in einem begrenzten, gegen HashDoS gehärteten <code>caps: []</code>-Paket.</sub></p>

---

<a id="quick-start"></a>
## Schnellstart in 30 Sekunden

Füge `blood-i18n` in `package.blood` hinzu und sperre die Abhängigkeiten mit `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.3.0" }
        }
    ]
}
```

Kompiliere einen `Catalog` einmalig und stelle `service i18n.Localizer` über `Localizer.Catalog` bereit (oder leihe ihn über `Translator.from_compiled`), um MF2-Rich-HTML, exakte Währungen, Byte-Einheiten und RTL-Prüfungen ohne Klonen zu formatieren:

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
| **BCP 47 &amp; RTL** | Inline-<code>Copy</code>-Subtags (`Language`, `Script`, `Region`), kanonische `-u-`-Erweiterungen (`ca`, `co`, `hc`, `ms`, `nu`), `NonEmptyVec`-Fallbackketten, Alt-Aliase (`iw` nach `he`, `zh-CN` nach `zh-Hans-CN`), CLDR Likely Subtags, Open-Graph- &amp; URL-Slugs, `TextDirection` (`Ltr` / `Rtl`). | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/locale_tables.blood` |
| **HTTP- &amp; POSIX-Aushandlung** | Begrenzter RFC-9110-Parser für `Accept-Language` (`q` in exakten Tausendsteln, `;q=0`-Ausschlüsse), Lookup &amp; Filtering nach RFC 4647, Erkennung von `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-Form-CLDR-Plurale** | Exakte Kardinal- und Ordinalregeln über `Zero`, `One`, `Two`, `Few`, `Many`, `Other` auf `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) für über 28 Sprachen. | `plural.blood`, `plural_operands.blood` |
| **MF2, kompiliertes IR &amp; HTML** | LDML Teil 9 `.input`, `.local`, Mehrfach-Selektor `.match`, `:number` / `:percent` / `:currency` / `:bytes`, vorkompiliertes `CompiledMessage`-IR, ICU1-Kompatibilität, `MessagePart`-Spans, XSS-sicheres `html.Html` mit `html.Url.parse`. | `mf2/mf2.blood`, `mf2/mf2_eval.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Exakte Zahlen &amp; Währungen** | 96-Bit-Formatierung mit `decimal.Decimal` (westliche `3,3`- und indische `3,2`-Gruppierung), allokationsfreies `*_into` &amp; `parse_decimal`, Arabisch/Hebräisch/Persisch/Urdu-Symbole, 39 ISO-4217-Währungen, Stile `Standard` &amp; `Accounting`. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Einheiten, Daten, Listen &amp; Namen** | SI/IEC-Bytes, `MP`, `px`, `ms`, `dB`, zivile Kalenderdaten via `std.time` mit `MonthForm` (`Format` vs. `Standalone`), `RelativeStyle.Auto` (`yesterday`), CLDR-Listen (`Conjunction` / `Disjunction` / `Unit`), `Intl.DisplayNames`. | `units.blood`, `datetime/datetime.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` &amp; Audit v2** | Reiner `service i18n.Localizer` (`Catalog`, `Static`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes`-Budget, `CompiledCatalog`, Zero-Clone-`Translator` und `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## Gemessene Leistung

Gemessen auf Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Benchmark | Arbeitslast | Median (ns/iter) | p95 (ns/iter) | Max. RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | Kardinalplurale Polnisch + Russisch + Französisch (0 Allokationen) | `7.50` | `7.58` | `2.3 MiB` |
| `i18n.bench_plural_arabic_slovenian` | 6-stufige Plurale Arabisch + Slowenisch + Litauisch (0 Allokationen) | `7.51` | `7.78` | `2.3 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` für `"1.234.567,89"` in `de-DE` (0 Allokationen) | `23.02` | `25.39` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` mit indischer `3,2`-Gruppierung (0 Allokationen) | `26.40` | `27.19` | `2.3 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 Allokationen) | `33.24` | `33.80` | `2.3 MiB` |
| `i18n.bench_compiled_message_plural_html` | Vorkompilierter ICU1-Plural + XSS-sicheres HTML `*_into` (0 Allokationen) | `58.09` | `62.76` | `2.5 MiB` |
| `i18n.bench_locale_parse` | Kanonisierung von 3 BCP-47-Sprachtags (`Copy`-Subtags) | `58.77` | `60.81` | `2.2 MiB` |
| `i18n.bench_translator_from_compiled` | Zero-Clone `Translator.from_compiled` + `html_into` | `77.37` | `77.77` | `2.6 MiB` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog`-Fallback (`es-MX` nach `es`) + `html_into` | `104.2` | `105.2` | `2.6 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `105.1` | `107.2` | `2.6 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | Vorkompiliertes MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `119.9` | `120.1` | `2.5 MiB` |
| `i18n.bench_negotiate_lookup` | 5-teiliger `Accept-Language`-Header über 15 Sprachen | `268.1` | `269.0` | `2.3 MiB` |
| `i18n.bench_format_message_plural_html` | Interpretiertes ICU1-Plural + XSS-sicheres `html.Html` | `299.1` | `307.5` | `2.4 MiB` |
| `i18n.bench_catalog_from_json` | Verschachteltes JSON parsen &amp; in `SecureMap` verflachen | `431.6` | `443.1` | `2.4 MiB` |
| `i18n.bench_mf2_match_markup` | Interpretiertes MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `743.1` | `747.2` | `2.5 MiB` |

---

<a id="used-in-production"></a>
## Einsatz in der Produktion

[**Tiny Blood**](https://tinyblood.com/) setzt `blood-i18n` produktiv für ein speicherfreies, datenschutzorientiertes Bildkomprimierungs-Studio und eine CLI in **15 Sprachen** über **180 serverseitig gerenderte HTML-Routen** ein. Dabei übernimmt eine einzige Codebasis aus reinem Blood die HTTP-Aushandlung über `Accept-Language`, lokalisierte API-Fehlermeldungen, Client-Wörterbücher, CLDR-Pluralregeln sowie die Formatierung von Bytes, Zahlen und Währungen.

---

<a id="compatibility"></a>
## Kompatibilität &amp; Verifikation

- **Toolchain &amp; Zielplattformen:** Entwickelt für Blood `0.0.26`; verifiziert auf nativem macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), der Blood VM sowie mechanisch ohne Importe auf `wasm32-unknown-unknown` (`339,186` B / `360,000`-B-Budget via `./scripts/verify-wasm.sh`).
- **Sicherheit &amp; DoS-Schranken:** Erzwingt strikte Obergrenzen für Eingabebytes, Verschachtelungstiefe, Zweige, Deklarationen, Katalogschlüssel und `std.SecureMap` `capacity_bytes` mit überlaufsicherer Arithmetik (`a > limit || b > limit - a`); siehe [SECURITY.md](../../SECURITY.md).
- **Verifikationssuite:**

```sh
./scripts/gate.sh                      # Harness, Architektur, Sensortests, check, lint --dead, test, --release --guard, Beispiele, 0-Import-wasm32
blood test --fuzz 10s --tag fuzz       # Coverage-gestütztes VM-Fuzzing über 12 Fuzz-Ziele
blood test --asan --skip-tag fuzz      # Native AddressSanitizer-Suite
blood bench --samples 5                # Statistische Mikrobenchmarks (-O3)
```

---

<a id="roadmap"></a>
## Roadmap &amp; Vor-1.0-Status

`blood-i18n` wird aktiv auf **erstklassiges, offizielles Blood-`pkg/i18n`-Niveau** (`v1.0.0`) ausgebaut: aufbauend auf den vorkompilierten Zero-Clone-Katalogen und `service i18n.Localizer` aus `v0.3.0` folgen datengetriebene CLDR-v48- und vollständige MF2-Konformität, ein austauschbarer `DataProvider`, Unicode-Kollation, typsichere Compile-Time-Codegenerierung (`i18n.gen`) sowie Ökosystem-Brücken (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Sowohl Blood (`0.0.x`) als auch `blood-i18n` (`0.x`) befinden sich vor Version 1.0 und entwickeln sich rasch weiter. Kommende Minor-Releases können auf dem Weg zu `v1.0.0` gezielte Breaking Changes an der API enthalten. Alle Meilensteine stehen in [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Mitwirken &amp; Lizenz

Beiträge sind willkommen. Bitte lies vor dem Öffnen eines Pull Requests [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md) und [CHANGELOG.md](../../CHANGELOG.md).

Wenn `blood-i18n` deinem Blood-Projekt hilft, gib dem Repo gern einen Stern oder [unterstütze die Entwicklung auf GitHub Sponsors](https://github.com/sponsors/FernandoX7).

Lizenziert unter der [MIT-Lizenz](../../LICENSE).
