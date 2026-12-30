<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internazionalizzazione in puro Blood e Unicode MessageFormat 2.0 per nativo e WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal esatto a 96 bit · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · Collator SIMD 10,22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importazioni"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licenza MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Scansione HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 e MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal esatto a 96 bit"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Conformità verificata"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produzione · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Avvio rapido</a> ·
  <a href="#features">Funzionalità</a> ·
  <a href="../GUIDE.md">Guida</a> ·
  <a href="../ARCHITECTURE.md">Architettura</a> ·
  <a href="#examples">Esempi</a> ·
  <a href="#benchmarks">Benchmark</a> ·
  <a href="../CONFORMANCE.md">Conformità</a> ·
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
    <td align="center" width="25%"><b>0 importazioni WASM</b><br><sub><code>338,190</code> B completo · <code>76,261</code> B core</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurali · 166 valute · 48 unità</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) è un workspace di internazionalizzazione autonomo per Blood <code>0.0.26</code>. Il nucleo <code>pkg/i18n</code> unisce sottotag <code>Copy</code> BCP 47, rilevamento e isolamento BiDi Unicode 18.0.0, dati CLDR v48 offline verificati via SHA-256 con <code>service i18n.DataProvider</code> collegabile, <code>MeasureUnit</code> / <code>DurationFormat</code> / intervalli / <code>DateSkeleton</code> / <code>*_to_parts</code>, <code>Collator</code> UCA/CLDR in puro Blood con accelerazione SIMD ASCII, conversione maiuscole/minuscole sensibile alla lingua, segmentatori UAX #29 zero-copy, Unicode MessageFormat 2.0 completo (LDML Parte 9) con <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> precompilato, l'effetto algebrico puro <code>service i18n.Localizer</code>, pseudolocalizzazione, rendering HTML protetto da XSS, interoperabilità TMS ARB/XLIFF 2.0/PO e generazione di codice type-safe a tempo di compilazione <code>i18n.gen</code> in un pacchetto <code>caps: []</code> limitato e protetto da HashDoS, affiancato da 4 pacchetti companion opzionali (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Avvio rapido in 30 secondi

Aggiungi `blood-i18n` in `package.blood` e blocca le dipendenze con `blood pkg lock`:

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

I pacchetti companion ufficiali opzionali si trovano sotto `pkg/i18n_*` nello stesso workspace. I consumer `.Git` che importano `i18n.time`, `i18n.http`, `i18n.ui` o `i18n.tui` autorizzano i rami di capability e FFI transitivi nel proprio `grants:` principale (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), mentre il nucleo `i18n` richiede zero `caps` e zero `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compila un `Catalog` una sola volta e fornisci `service i18n.Localizer` tramite `Localizer.Catalog` (oppure prendilo in prestito con `Translator.from_compiled`) per formattare HTML ricco MF2 con isolamento `<bdi>` automatico, valute esatte, unità in byte e controlli RTL senza clonare il catalogo:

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
| **Dati CLDR v48 e `DataProvider`** | Tabelle CLDR `48.2.3` offline verificate via SHA-256 (core snello `BakedProvider` + pacchetti binari `.bdat` v1 a 16 sezioni zero-copy `BlobProvider.from_bytes`) e `service i18n.DataProvider` puro (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL e BiDi** | Sottotag inline <code>Copy</code> (`Language`, `Script`, `Region`), estensioni `-u-` canoniche (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), catene di fallback `NonEmptyVec`, sottotag probabili e alias CLDR, RTL su 37 scritture, `TextDirection.detect` Unicode 18.0.0 senza allocazioni. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negoziazione HTTP e POSIX** | Parser RFC 9110 `Accept-Language` con limiti (`q` in millesimi esatti, esclusioni `;q=0`), RFC 4647 Lookup e Filtering, rilevamento di `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurali CLDR a 6 forme e intervalli** | Regole esatte cardinali (224 lingue), ordinali (108 lingue) e intervalli plurali (91 lingue) su `Zero`, `One`, `Two`, `Few`, `Many`, `Other` tramite `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilato e `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizzate (`FunctionRegistry` e `service Mf2Functions`), `@attr`, `FormatResult` diagnostico, isolamento auto `FSI`..`PDI` e `<bdi>`, `CompiledMessage` precompilato, `html.Html` sicuro da XSS (17 tag consentiti). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Numeri esatti, 166 valute e intervalli** | Formattazione `decimal.Decimal` a 96 bit (raggruppamento occidentale `3,3` e indiano `3,2`), 5 sistemi numerici (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` senza allocazioni e `parse_decimal`, tutte le 166 valute attive ISO 4217 + 255 regioni predefinite, stili `Standard`/`Accounting`, intervalli localizzati e `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unità, durate, date e scheletri** | `MeasureUnit` CLDR a 8 domini (48 unità + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), byte SI/IEC, date `std.time` con `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, ecc.), intervalli data/ora, `DatePart`/`ListPart`, `RelativeStyle.Auto`, elenchi CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Collation, maiuscole e segmentazione** | `Collator` UCA 17.0.0 / CLDR 48.2 in puro Blood (4 livelli, adattamenti linguistici, ordinamento numerico, `sort_key_into`, `contains`, percorso rapido SIMD `std.simd.u8x16`), `to_upper`/`to_lower`/`to_title` sensibili alla lingua (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), e `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zero-copy con eccezioni CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS e Audit v2** | Effetto puro `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budget `capacity_bytes`, `CompiledCatalog`, `Translator` senza clonazione, caricatori/esportatori ARB / XLIFF 2.0 immune da XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) e `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON e SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Codegen `i18n.gen` a compilazione** | Generatore di codice messaggi type-safe in puro Blood (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) che emette funzioni infallibili conformi a `lexicon: true` con chiavi/tipi verificati a tempo di compilazione e rilevamento di chiavi morte tramite `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Pacchetti companion (`pkg/i18n_*`)

| Pacchetto | Percorso e `caps` | Funzionalità |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` con regole `Disambiguation`), caricamento TZif `load_zone` / `load_zone_from_dir`, nomi localizzati di fuso (`ZoneNameStyle`) e MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefisso URL con guardia anti-open-redirect `//`, cookie, `Accept-Language`), unione `Content-Language` e `Vary`, tag `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (passando `RequestLocale` + `i18n.Translator`) e `layer LocalizedHeadersApp` (oltre a `provide { i18n.Localizer.Catalog(...) }` direttamente negli handler di route). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | Conversione `MessagePart` in `ui.tokens.RichDoc` (`RichStylePalette`), mirroring RTL del layout `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` e `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Rendering ANSI SGR + OSC 8 protetto (`parts_to_ansi`), sanitizzazione `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` rigoroso e helper RTL `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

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
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personalizzato via `FunctionRegistry` e isolamento `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` e plurali), `DurationFormat`, intervalli valuta/data, `DateSkeleton`, `Collator` (`sv`, numerico, `contains`), maiuscole `tr`/`el`/`nl`/`de`, `WordSegmenter` e `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negoziazione della richiesta `i18n.http` (prefisso URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tag HTML `hreflang` e `Localizer` per richiesta in `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` di `i18n.time` con caricamento TZif via `MemFs`, risoluzione civile di salti DST, nomi localizzati di fuso, città esemplari e MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Flusso completo di generazione `i18n.gen` + formati TMS ARB / XLIFF 2.0 / Gettext `.po` con `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + mirroring RTL `ui.View` + link interattivi) e `i18n.tui` (ANSI SGR/OSC 8 protetto + `tui.TestApp` + rimozione pericoli da terminale). |

---

<a id="benchmarks"></a>
## Prestazioni misurate

Misurato su Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Benchmark | Carico di lavoro | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` percorso rapido ASCII SIMD `u8x16` (0 allocazioni) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | Plurali a 6 forme arabo + sloveno + lituano (0 allocazioni) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Plurali cardinali polacco + russo + francese (0 allocazioni) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 allocazioni) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plurale + intervallo + valuta + mese | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` raggruppamento indiano `3,2` (0 allocazioni) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 allocazioni) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` su `"1.234.567,89"` in `de-DE` (0 allocazioni) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Normalizzazione cifre arabe (`ar-SA`) + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Plurale ICU1 precompilato + HTML `*_into` protetto da XSS (0 allocazioni) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` senza clonazione + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` in `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | Canonicalizzazione di 3 tag BCP 47 (sottotag `Copy`) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` stili `Long` + `Digital` (0 allocazioni) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` precompilato + `<bdi>` automatico `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` unità semplici + composte `Per` (0 allocazioni) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 precompilato `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Intervalli localizzati valuta + data + unità `*_range_into` (0 allocazioni) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Plurale ICU1 interpretato + `html.Html` protetto da XSS | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` con 5 voci su 15 lingue | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | Parsing JSON annidato e appiattimento in `SecureMap` | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | Parsing catalogo ARB + estrazione metadati `@key` | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | MF2 interpretato `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + adattamento, 0 allocazioni) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` zero-copy | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | Parsing cataloghi XLIFF 2.0 + Gettext `.po` | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 (ASCII/QC + NFD + CCC + Hangul, 0 allocazioni) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Analisi e emissione end-to-end `i18n.gen` (ARB/XLIFF/PO) | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## Usato in produzione

[**Tiny Blood**](https://tinyblood.com/) utilizza `blood-i18n` in produzione per alimentare uno studio di compressione immagini e una CLI senza archiviazione e incentrati sulla privacy in **15 lingue** e **180 route HTML localizzate renderizzate lato server**, gestendo negoziazione HTTP `Accept-Language`, risposte di errore API localizzate, dizionari client, plurali CLDR e formattazione di byte, numeri e valute da un'unica base di codice in puro Blood.

---

<a id="compatibility"></a>
## Compatibilità e verifica

- **Toolchain e target:** Compilato per Blood `0.0.26`; verificato su macOS nativo (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM e su target `wasm32-unknown-unknown` verificato meccanicamente a 0 importazioni (`338,190` (`76,261` core) B / budget di `360,000` B tramite `./scripts/verify-wasm.sh`).
- **Conformità agli standard:** Verificato meccanicamente offline sulle suite ufficiali Unicode MF2 WG (`LDML48.2`, **461/461** = **100.0%**, `0` esclusioni; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinali, **1,174/1,174** ordinali, **441/441** intervalli plurali, **166/166** valute ISO 4217, **37/37** simboli numerici base, **452/452** `likelySubtags` base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) e CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted in `blood test`, `434,107/434,107` completo); consulta [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sicurezza e limiti DoS:** Applica limiti rigorosi a byte di input, profondità di annidamento, rami, dichiarazioni, chiavi di catalogo, TMS/codegen, `MAX_DATA_BLOB_BYTES` e `capacity_bytes` di `std.SecureMap` tramite aritmetica sicura contro l'overflow (`a > limit || b > limit - a`), insieme a parsing XLIFF 2.0 immune da XXE e controlli di sicurezza sui pacchetti companion; consulta [SECURITY.md](../../SECURITY.md).
- **Suite di verifica:**

```sh
./scripts/gate.sh                      # Harness, architettura, sensori, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 esempi, codegen, wasm32 a 0 importazioni
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guidato dalla copertura su 34 target fuzz
blood test --asan --skip-tag fuzz      # Suite AddressSanitizer nativa
blood test --ubsan --skip-tag fuzz     # Suite UndefinedBehaviorSanitizer nativa (191/191)
blood bench --samples 10               # Microbenchmark statistici (-O3)
```

---

<a id="roadmap"></a>
## Stabilità e roadmap (`v1.2.0`)

`blood-i18n` `v1.2.0` offre **qualità ufficiale di prima classe per `pkg/i18n` di Blood**: API SemVer `1.0` congelate con contratti `ensures`, 100% copertura docstring `///` (`750/750` `blood map --docs`), `0` segnalazioni `lexicon: true` e `--dead`, conformità offline CLDR v48 + MF2 WG fissata con SHA-256, generazione di codice `i18n.gen`, interoperabilità TMS ARB/XLIFF 2.0/PO e 4 pacchetti companion (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) mantenendo il core `pkg/i18n` rigorosamente `caps: []` e WASM a 0 importazioni.

> [!NOTE]
> **Impegno di stabilità SemVer `1.0.0`:** Le API pubbliche di `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` e `i18n.tui` rispettano [Semantic Versioning](https://semver.org/) per tutta la serie `1.x`, mentre i pin della toolchain seguono Blood `0.0.x`. Consulta [docs/ROADMAP.md](../ROADMAP.md) per gli sviluppi post-`1.0`.

---

<a id="license"></a>
## Contributi e licenza

I contributi sono benvenuti. Leggi [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) e [CHANGELOG.md](../../CHANGELOG.md) prima di aprire una pull request.

Se `blood-i18n` aiuta il tuo progetto Blood, valuta di mettere una stella al repository o di [sponsorizzare lo sviluppo su GitHub](https://github.com/sponsors/FernandoX7).

Rilasciato sotto [licenza MIT](../../LICENSE).
