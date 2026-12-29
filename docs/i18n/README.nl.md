<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n-embleem" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Puur-Blood internationalisatie &amp; Unicode MessageFormat 2.0 voor native en WebAssembly</b><br>
  <i>Geen FFI · Geen <code>std.Unsafe</code> · <code>caps: []</code> · Exacte 96-bits Decimal · CLDR v48 · 7,51 ns meervouden</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Geen FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 imports"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT-licentie"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood-scan"></a>
  <br>
  <a href="#features"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 en MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Exacte 96-bits Decimal"></a>
  <a href="#examples"><img src="https://img.shields.io/badge/15--Locale-Verified-0284C7?style=flat" alt="Geverifieerd voor 15 talen"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Productie · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Snelstart</a> ·
  <a href="#features">Functies</a> ·
  <a href="#examples">Voorbeelden</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#used-in-production">Productie</a> ·
  <a href="#compatibility">Compatibiliteit</a> ·
  <a href="#roadmap">Roadmap</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Puur Blood 0.0.26 · Geen <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM-imports</b><br><sub>Geverifieerd <code>wasm32-unknown-unknown</code></sub></td>
    <td align="center" width="25%"><b>7,51 ns · 0 allocaties</b><br><sub>CLDR v48 6-vormige meervouden</sub></td>
    <td align="center" width="25%"><b>15 talen · MF2</b><br><sub>LDML Deel 9 &amp; exacte Decimal</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) is een zelfstandige internationalisatiebibliotheek voor Blood <code>0.0.26</code>. Ze combineert inline <code>Copy</code> BCP 47-locales, RFC 4647-onderhandeling, CLDR v48-meervouden met 6 categorieën, Unicode MessageFormat 2.0, vooraf gecompileerde <code>CompiledCatalog</code>, het zuivere algebraïsche effect <code>service i18n.Localizer</code>, pseudolokalisatie en XSS-veilige HTML-weergave in een begrensd, tegen HashDoS gehard <code>caps: []</code>-pakket.</sub></p>

---

<a id="quick-start"></a>
## Snelstart in 30 seconden

Voeg `blood-i18n` toe aan `package.blood` en vergrendel afhankelijkheden met `blood pkg lock`:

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

Compileer een `Catalog` eenmalig en lever `service i18n.Localizer` via `Localizer.Catalog` (of leen via `Translator.from_compiled`) om zonder klonen MF2-rijke HTML, exacte valuta, byte-eenheden en RTL-controles op te maken:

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
    let rtl = i18n.Localizer.is_rtl()                                          // false voor de-DE, true voor ar-SA / he
}
```

---

<a id="features"></a>
## Functionaliteit

| Domein | Mogelijkheden | Modules |
|---|---|---|
| **BCP 47 &amp; RTL** | Inline <code>Copy</code>-subtags (`Language`, `Script`, `Region`), canonieke `-u-`-extensies (`ca`, `co`, `hc`, `ms`, `nu`), `NonEmptyVec`-terugvalketens, verouderde aliassen (`iw` naar `he`, `zh-CN` naar `zh-Hans-CN`), waarschijnlijke CLDR-subtags, Open Graph- en URL-slugs, `TextDirection` (`Ltr` / `Rtl`). | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/locale_tables.blood` |
| **HTTP &amp; POSIX-onderhandeling** | Begrensde RFC 9110 `Accept-Language`-parser (`q` in exacte duizendsten, `;q=0`-uitsluitingen), RFC 4647 Lookup en Filtering, detectie van `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-vormige CLDR-meervouden** | Exacte hoofd- en rangtelwoordregels over `Zero`, `One`, `Two`, `Few`, `Many`, `Other` op `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) voor 28+ talen. | `plural.blood`, `plural_operands.blood` |
| **MF2, gecompileerd IR &amp; HTML** | LDML Deel 9 `.input`, `.local`, meervoudige selector `.match`, inline `:number` / `:percent` / `:currency` / `:bytes`, vooraf gecompileerd `CompiledMessage`-IR, ICU1-compatibiliteit, `MessagePart`-spans, XSS-veilige `html.Html` met `html.Url.parse`. | `mf2/mf2.blood`, `mf2/mf2_eval.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Exacte getallen &amp; valuta** | 96-bits `decimal.Decimal`-opmaak (Westers `3,3` en Indiaas `3,2`), allocatievrije `*_into` en `parse_decimal`, symbolen voor Arabisch/Hebreeuws/Perzisch/Urdu, 39 ISO 4217-valuta's, stijlen `Standard` en `Accounting`. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Eenheden, datums, lijsten &amp; namen** | SI/IEC-bytes, `MP`, `px`, `ms`, `dB`, `std.time`-kalenderdatums met `MonthForm` (`Format` vs `Standalone`), `RelativeStyle.Auto` (`yesterday`), CLDR-lijsten `Conjunction` / `Disjunction` / `Unit`, `Intl.DisplayNames`. | `units.blood`, `datetime/datetime.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` &amp; Audit v2** | Zuiver `service i18n.Localizer` (`Catalog`, `Static`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes`-budgettering, `CompiledCatalog`, zero-clone `Translator` en `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON en SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

---

<a id="examples"></a>
## Uitvoerbare voorbeelden

Elk voorbeeld is zelfstandige Blood `0.0.26`-code die in een geïsoleerde werkruimte wordt geverifieerd met `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Voorbeeld | Toont |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Afgebakende `Translator`, laden van JSON-catalogus, gelokaliseerde berichten, `.EUR`-subeenheden, bytegroottes, RTL-controle. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + meervoudige selector `.match`, `{#bold}` / `{#link}` `MessagePart`-spans, opschonen van XSS `javascript:`-URL's. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Indiase `3,2`-groepering, `parse_decimal` (`de-DE`), `.Accounting` `USD`, relatieve `yesterday`, kalenderdatum, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Geneste `Catalog.from_json` + `CatalogAudit` die Poolse `MissingPluralBranch` opspoort tegenover een schone 4-vormige catalogus. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` met `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` en `Localizer.Keys`. |

---

<a id="benchmarks"></a>
## Gemeten prestaties

Gemeten op Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Benchmark | Werkbelasting | Mediaan (ns/iter) | p95 (ns/iter) | Piek-RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | Pools + Russisch + Frans hoofdtelwoord-meervoud (0 allocaties) | `7.50` | `7.58` | `2.3 MiB` |
| `i18n.bench_plural_arabic_slovenian` | 6-vormig Arabisch + Sloveens + Litouws meervoud (0 allocaties) | `7.51` | `7.78` | `2.3 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` op `"1.234.567,89"` in `de-DE` (0 allocaties) | `23.02` | `25.39` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` Indiase `3,2`-groepering (0 allocaties) | `26.40` | `27.19` | `2.3 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 allocaties) | `33.24` | `33.80` | `2.3 MiB` |
| `i18n.bench_compiled_message_plural_html` | Vooraf gecompileerd ICU1-meervoud + XSS-veilige HTML `*_into` (0 allocaties) | `58.09` | `62.76` | `2.5 MiB` |
| `i18n.bench_locale_parse` | 3 BCP 47-localetags gecanoniseerd (`Copy`-subtags) | `58.77` | `60.81` | `2.2 MiB` |
| `i18n.bench_translator_from_compiled` | Zero-clone `Translator.from_compiled` + `html_into` | `77.37` | `77.77` | `2.6 MiB` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog`-terugval (`es-MX` naar `es`) + `html_into` | `104.2` | `105.2` | `2.6 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `105.1` | `107.2` | `2.6 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | Vooraf gecompileerd MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `119.9` | `120.1` | `2.5 MiB` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` met 5 items over 15 locales | `268.1` | `269.0` | `2.3 MiB` |
| `i18n.bench_format_message_plural_html` | Geïnterpreteerd ICU1-meervoud + XSS-veilige `html.Html` | `299.1` | `307.5` | `2.4 MiB` |
| `i18n.bench_catalog_from_json` | Geneste JSON parsen en in `SecureMap` afvlakken | `431.6` | `443.1` | `2.4 MiB` |
| `i18n.bench_mf2_match_markup` | Geïnterpreteerd MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `743.1` | `747.2` | `2.5 MiB` |

---

<a id="used-in-production"></a>
## Gebruikt in productie

[**Tiny Blood**](https://tinyblood.com/) draait `blood-i18n` in productie voor een privacygerichte beeldcompressiestudio en CLI zonder opslag in **15 talen** en **180 gelokaliseerde server-rendered HTML-routes**, waarbij HTTP `Accept-Language`-onderhandeling, gelokaliseerde API-foutmeldingen, clientwoordenboeken, CLDR-meervouden en byte-/getal-/valuta-opmaak uit een enkele puur-Blood codebase komen.

---

<a id="compatibility"></a>
## Compatibiliteit &amp; verificatie

- **Toolchain en doelplatformen:** Gebouwd voor Blood `0.0.26`; geverifieerd op native macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), de Blood VM en mechanisch geverifieerde `wasm32-unknown-unknown` zonder imports (`339,186` B / `360,000` B budget via `./scripts/verify-wasm.sh`).
- **Beveiliging en DoS-grenzen:** Handhaaft strikte limieten op invoerbytes, nestdiepte, vertakkingen, declaraties, catalogussleutels en `std.SecureMap` `capacity_bytes` met overflow-veilige rekenkunde (`a > limit || b > limit - a`); zie [SECURITY.md](../../SECURITY.md).
- **Verificatiesuite:**

```sh
./scripts/gate.sh                      # Harness, architectuur, sensortests, check, lint --dead, test, --release --guard, voorbeelden, 0-import wasm32
blood test --fuzz 10s --tag fuzz       # Dekkingsgestuurde VM-fuzzing over 12 fuzz-doelen
blood test --asan --skip-tag fuzz      # Native AddressSanitizer-suite
blood bench --samples 5                # Statistische microbenchmarks (-O3)
```

---

<a id="roadmap"></a>
## Roadmap &amp; pre-1.0-status

`blood-i18n` wordt actief doorontwikkeld naar **eersteklas, officiële Blood `pkg/i18n`-kwaliteit** (`v1.0.0`): voortbouwend op de vooraf gecompileerde zero-clone-catalogi en `service i18n.Localizer` van `v0.3.0` voegen komende releases datagedreven CLDR v48- en volledige MF2-conformiteit, een inplugbare `DataProvider`, Unicode-collatie, compile-time typeveilige codegeneratie (`i18n.gen`) en ecosysteemkoppelingen (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`) toe.

> [!NOTE]
> Zowel Blood (`0.0.x`) als `blood-i18n` (`0.x`) bevinden zich vóór 1.0 en ontwikkelen zich snel. Komende minor-releases kunnen op weg naar `v1.0.0` opzettelijke brekende API-wijzigingen bevatten. Bekijk de komende mijlpalen en ontwerpdoelen in [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Bijdragen &amp; licentie

Bijdragen zijn welkom. Lees [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md) en [CHANGELOG.md](../../CHANGELOG.md) voordat u een pull request opent.

Als `blood-i18n` uw Blood-project helpt, geef de repository dan een ster of [sponsor de ontwikkeling op GitHub](https://github.com/sponsors/FernandoX7).

Uitgegeven onder de [MIT-licentie](../../LICENSE).
