<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internazionalizzazione in puro Blood e Unicode MessageFormat 2.0 per nativo e WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal esatto a 96 bit · CLDR v48 · Plurali in 7,51 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importazioni"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licenza MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Scansione HOL Blood"></a>
  <br>
  <a href="#features"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 e MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal esatto a 96 bit"></a>
  <a href="#examples"><img src="https://img.shields.io/badge/15--Locale-Verified-0284C7?style=flat" alt="Verificato su 15 lingue"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produzione · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Avvio rapido</a> ·
  <a href="#features">Funzionalità</a> ·
  <a href="#examples">Esempi</a> ·
  <a href="#benchmarks">Benchmark</a> ·
  <a href="#used-in-production">Produzione</a> ·
  <a href="#compatibility">Compatibilità</a> ·
  <a href="#roadmap">Roadmap</a> ·
  <a href="#license">Licenza</a>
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
  <a href="./README.pl.md">Polski</a> ·
  <b>Italiano</b> ·
  <a href="./README.ru.md">Русский</a> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Puro Blood 0.0.26 · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 importazioni WASM</b><br><sub><code>wasm32-unknown-unknown</code> verificato</sub></td>
    <td align="center" width="25%"><b>7,51 ns · 0 allocazioni</b><br><sub>Plurali CLDR v48 a 6 forme</sub></td>
    <td align="center" width="25%"><b>15 lingue · MF2</b><br><sub>LDML Parte 9 e Decimal esatto</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) è una libreria di internazionalizzazione autonoma per Blood <code>0.0.26</code>. Unisce sottotag <code>Copy</code> BCP 47, negoziazione RFC 4647, plurali CLDR v48 a 6 categorie, Unicode MessageFormat 2.0, <code>CompiledCatalog</code> precompilato, l'effetto algebrico puro <code>service i18n.Localizer</code>, pseudolocalizzazione e rendering HTML protetto da XSS in un pacchetto <code>caps: []</code> limitato e protetto da HashDoS.</sub></p>

---

<a id="quick-start"></a>
## Avvio rapido in 30 secondi

Aggiungi `blood-i18n` in `package.blood` e blocca le dipendenze con `blood pkg lock`:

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

Compila un `Catalog` una sola volta e fornisci `service i18n.Localizer` tramite `Localizer.Catalog` (oppure prendilo in prestito con `Translator.from_compiled`) per formattare HTML ricco MF2, valute esatte, unità in byte e controlli RTL senza clonare il catalogo:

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
    let rtl = i18n.Localizer.is_rtl()                                          // false per de-DE, true per ar-SA / he
}
```

---

<a id="features"></a>
## Cosa fa

| Area | Capacità | Moduli |
|---|---|---|
| **BCP 47 e RTL** | Sottotag inline <code>Copy</code> (`Language`, `Script`, `Region`), estensioni `-u-` canoniche (`ca`, `co`, `hc`, `ms`, `nu`), catene di fallback `NonEmptyVec`, alias storici (`iw` in `he`, `zh-CN` in `zh-Hans-CN`), sottotag probabili CLDR, slug Open Graph e URL, `TextDirection` (`Ltr` / `Rtl`). | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/locale_tables.blood` |
| **Negoziazione HTTP e POSIX** | Parser RFC 9110 `Accept-Language` con limiti (`q` in millesimi esatti, esclusioni `;q=0`), RFC 4647 Lookup e Filtering, rilevamento di `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurali CLDR a 6 forme** | Regole esatte per cardinali e ordinali su `Zero`, `One`, `Two`, `Few`, `Many`, `Other` tramite `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) per oltre 28 lingue. | `plural.blood`, `plural_operands.blood` |
| **MF2, IR compilato e HTML** | LDML Parte 9 `.input`, `.local`, `.match` multi-selettore, `:number` / `:percent` / `:currency` / `:bytes`, IR precompilato `CompiledMessage`, compatibilità ICU1, span `MessagePart`, `html.Html` sicuro da XSS con `html.Url.parse`. | `mf2/mf2.blood`, `mf2/mf2_eval.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Numeri esatti e valute** | Formattazione `decimal.Decimal` a 96 bit (raggruppamento occidentale `3,3` e indiano `3,2`), `*_into` senza allocazioni e `parse_decimal`, simboli arabo/ebraico/persiano/urdu, 39 valute ISO 4217, stili `Standard` e `Accounting`. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unità, date, elenchi e nomi** | Byte SI/IEC, `MP`, `px`, `ms`, `dB`, date civili `std.time` con `MonthForm` (`Format` vs `Standalone`), `RelativeStyle.Auto` (`yesterday`), elenchi CLDR `Conjunction` / `Disjunction` / `Unit`, `Intl.DisplayNames`. | `units.blood`, `datetime/datetime.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` e Audit v2** | Effetto puro `service i18n.Localizer` (`Catalog`, `Static`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budget `capacity_bytes`, `CompiledCatalog`, `Translator` senza clonazione e `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON e SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

---

<a id="examples"></a>
## Esempi eseguibili

Ogni esempio è codice Blood `0.0.26` autonomo, verificato in un workspace isolato tramite `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Esempio | Dimostra |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` con ambito definito, caricamento del catalogo JSON, messaggi localizzati, unità minori `.EUR`, dimensioni in byte, controllo RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multi-selettore, span `{#bold}` / `{#link}` `MessagePart`, rimozione di URL XSS `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Raggruppamento indiano `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, `yesterday` relativo, data civile, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` annidato + `CatalogAudit` che individua `MissingPluralBranch` in polacco rispetto a un catalogo completo a 4 forme. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` con `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` e `Localizer.Keys`. |

---

<a id="benchmarks"></a>
## Prestazioni misurate

Misurato su Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Benchmark | Carico di lavoro | Mediana (ns/iter) | p95 (ns/iter) | Picco RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_cardinal` | Plurali cardinali polacco + russo + francese (0 allocazioni) | `7.50` | `7.58` | `2.3 MiB` |
| `i18n.bench_plural_arabic_slovenian` | Plurali a 6 forme arabo + sloveno + lituano (0 allocazioni) | `7.51` | `7.78` | `2.3 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` su `"1.234.567,89"` in `de-DE` (0 allocazioni) | `23.02` | `25.39` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` raggruppamento indiano `3,2` (0 allocazioni) | `26.40` | `27.19` | `2.3 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 allocazioni) | `33.24` | `33.80` | `2.3 MiB` |
| `i18n.bench_compiled_message_plural_html` | Plurale ICU1 precompilato + HTML `*_into` protetto da XSS (0 allocazioni) | `58.09` | `62.76` | `2.5 MiB` |
| `i18n.bench_locale_parse` | Canonicalizzazione di 3 tag BCP 47 (sottotag `Copy`) | `58.77` | `60.81` | `2.2 MiB` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` senza clonazione + `html_into` | `77.37` | `77.77` | `2.6 MiB` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` in `es`) + `html_into` | `104.2` | `105.2` | `2.6 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `105.1` | `107.2` | `2.6 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 precompilato `.input` + `.match` + `{#bold}` + `:bytes` | `119.9` | `120.1` | `2.5 MiB` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` con 5 voci su 15 lingue | `268.1` | `269.0` | `2.3 MiB` |
| `i18n.bench_format_message_plural_html` | Plurale ICU1 interpretato + `html.Html` protetto da XSS | `299.1` | `307.5` | `2.4 MiB` |
| `i18n.bench_catalog_from_json` | Parsing JSON annidato e appiattimento in `SecureMap` | `431.6` | `443.1` | `2.4 MiB` |
| `i18n.bench_mf2_match_markup` | MF2 interpretato `.input` + `.match` + `{#bold}` + `:bytes` | `743.1` | `747.2` | `2.5 MiB` |

---

<a id="used-in-production"></a>
## Usato in produzione

[**Tiny Blood**](https://tinyblood.com/) utilizza `blood-i18n` in produzione per alimentare uno studio di compressione immagini e una CLI senza archiviazione e incentrati sulla privacy in **15 lingue** e **180 route HTML localizzate renderizzate lato server**, gestendo negoziazione HTTP `Accept-Language`, risposte di errore API localizzate, dizionari client, plurali CLDR e formattazione di byte, numeri e valute da un'unica base di codice in puro Blood.

---

<a id="compatibility"></a>
## Compatibilità e verifica

- **Toolchain e target:** Compilato per Blood `0.0.26`; verificato su macOS nativo (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM e su target `wasm32-unknown-unknown` verificato meccanicamente a 0 importazioni (`339,186` B / budget di `360,000` B tramite `./scripts/verify-wasm.sh`).
- **Sicurezza e limiti DoS:** Applica limiti rigorosi a byte di input, profondità di annidamento, rami, dichiarazioni, chiavi di catalogo e `capacity_bytes` di `std.SecureMap` tramite aritmetica sicura contro l'overflow (`a > limit || b > limit - a`); consulta [SECURITY.md](../../SECURITY.md).
- **Suite di verifica:**

```sh
./scripts/gate.sh                      # Harness, architettura, test dei sensori, check, lint --dead, test, --release --guard, esempi, wasm32 a 0 importazioni
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guidato dalla copertura su 12 target fuzz
blood test --asan --skip-tag fuzz      # Suite AddressSanitizer nativa
blood bench --samples 5                # Microbenchmark statistici (-O3)
```

---

<a id="roadmap"></a>
## Roadmap e stato pre-1.0

`blood-i18n` è in sviluppo attivo verso una **qualità ufficiale di prima classe per `pkg/i18n` di Blood** (`v1.0.0`): partendo dai cataloghi precompilati senza clonazione e da `service i18n.Localizer` introdotti in `v0.3.0`, le prossime release aggiungeranno piena conformità CLDR v48 e MF2 basata sui dati, `DataProvider` collegabile, ordinamento Unicode (`Collator`), generazione di codice type-safe a tempo di compilazione (`i18n.gen`) e ponti per l'ecosistema (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Sia Blood (`0.0.x`) sia `blood-i18n` (`0.x`) sono in fase pre-1.0 ed evolvono rapidamente. Le prossime release minori verso `v1.0.0` possono includere modifiche intenzionali non retrocompatibili alle API. Consulta traguardi e piano operativo in [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contributi e licenza

I contributi sono benvenuti. Leggi [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md) e [CHANGELOG.md](../../CHANGELOG.md) prima di aprire una pull request.

Se `blood-i18n` aiuta il tuo progetto Blood, valuta di mettere una stella al repository o di [sponsorizzare lo sviluppo su GitHub](https://github.com/sponsors/FernandoX7).

Rilasciato sotto [licenza MIT](../../LICENSE).
