<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internazionalizzazione e Unicode MessageFormat 2.0 in puro Blood per codice nativo e WebAssembly a 0 importazioni</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal esatto a 96 bit · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · Collator SIMD 10,97 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importazioni"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licenza MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Scansione HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 e MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal esatto a 96 bit"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produzione · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Perché blood-i18n?</a> ·
  <a href="#quick-start">Avvio rapido</a> ·
  <a href="#features">Funzionalità</a> ·
  <a href="../GUIDE.md">Guida</a> ·
  <a href="../ARCHITECTURE.md">Architettura</a> ·
  <a href="#examples">Esempi</a> ·
  <a href="#benchmarks">Prestazioni</a> ·
  <a href="../CONFORMANCE.md">Conformità</a> ·
  <a href="#used-in-production">Produzione</a> ·
  <a href="#compatibility">Compatibilità</a> ·
  <a href="#roadmap">Stabilità</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Puro Blood 0.0.28 · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 importazioni WASM</b><br><sub><code>73 KB</code> core (<code>73,188</code> B) · <code>333 KB</code> completo</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurali · 166 valute · 48 unità</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Uno workspace di internazionalizzazione autonomo e collaudato in produzione per Blood <code>0.0.28</code>: nucleo puro <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, <code>Decimal</code> esatto, <code>Collator</code> UCA/CLDR, Unicode 18.0.0 NFC/BiDi/casing/UAX #29, MF2 completo, effetti algebrici, HTML sicuro contro XSS, interoperabilità TMS e generazione tipizzata <code>i18n.gen</code>) affiancato da 4 pacchetti companion isolati (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Perché scegliere `blood-i18n`?

| Punto di forza | Evidenza ingegneristica verificata |
|---|---|
| **Puro Blood `caps: []` e WASM 0 importazioni** | Zero binding C++ ICU4C, zero FFI e zero `std.Unsafe`. Compila con LTO tree-shaking a **`73,188` B** macOS / **`75,669` B** Ubuntu CI per il core minimo (`<= 90 KB`) e **`333,313` B** macOS / **`342,277` B** Ubuntu CI per la sonda completa (`<= 360 KB`) con **`0` importazioni host**. |
| **Aritmetica `Decimal` esatta a 96 bit** | Ogni numero, percentuale, unità di misura e valuta ISO 4217 (tutte le **166** valute attive, 0/2/3/4 decimali) utilizza `decimal.Decimal` esatto e `std.i64.unsigned_abs`, senza deriva in virgola mobile IEEE-754. |
| **Effetti algebrici nativi di Blood** | Disaccoppia la logica di dominio (`needs { i18n.Localizer }` con parametri predefiniti di `service` Blood `0.0.28`) dai dati (`DataProvider.Baked` / `DataProvider.Blob` zero-copy), dai formattatori `:ns:func` (`service Mf2Functions`) e dalla pseudolocalizzazione QA (`Localizer.Pseudo(.EnXa \| .ArXb)`) senza clonare i cataloghi. |
| **Sicurezza dei tipi a compilazione (`i18n.gen`)** | Compila cataloghi JSON, ARB, XLIFF 2.0 immune a XXE e Gettext `.po` in funzioni Blood infallibili: `blood check` rifiuta chiavi mancanti o tipi errati e `blood lint --dead` individua automaticamente le chiavi inutilizzate. |
| **100,0% di conformità Unicode ufficiale** | **461/461 (100,0%, `0` esclusioni)** sulla suite ufficiale Unicode MF2 WG `LDML48.2`, **100,0%** su Unicode 18.0.0 NFC basato su `std.text` (`1,452/1,452` in `blood test`, `20,171/20,171` completa, `900.3 ns`), **100,0%** su plurali/valute CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break e UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Hot path sotto i 15 ns e zero allocazioni** | **`10.97 ns`** sul `Collator` ASCII SIMD, **`12.65-14.44 ns`** sui plurali 6 forme/cardinali, **`27.56 ns`** su `parse_decimal` tedesco e **`34.19-37.85 ns`** su numeri indiani, `DataProvider.Baked` e valute ISO 4217 (`-O3`), protetti da **`29`** guardie `@budget(max_heap_allocs: 0)`. |
| **Pacchetti `.bdat` pronti su GitHub Releases** | Usa le tabelle leggere integrate per default oppure scarica `cldr48-core.bdat` (`3,9 MiB`) e `cldr48-full.bdat` (`5,9 MiB`, 459 locale numerici e 7.788 likely subtag) + `SHA256SUMS.txt` verificati via SHA-256 da [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) e montali zero-copy con `BlobProvider.from_bytes`. |
| **Provato in produzione su scala reale** | Alimenta [**Tiny Blood**](https://tinyblood.com/) in **15 lingue** e **180 rotte renderizzate lato server** da una singola codebase in puro Blood. |

---

<a id="quick-start"></a>
## Avvio rapido in 30 secondi

Aggiungi `blood-i18n` in `package.blood` e blocca le dipendenze con `blood pkg lock`:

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

I pacchetti companion ufficiali opzionali si trovano in `pkg/i18n_*` nello stesso workspace. I consumer `.Git` che importano `i18n.time`, `i18n.http`, `i18n.ui` o `i18n.tui` autorizzano capacità e archi FFI transitivi nel proprio `grants:` radice con `source: .Blood` esplicito (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), mentre il nucleo `i18n` richiede zero `caps` e zero `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compila un `Catalog` una volta e fornisci `service i18n.Localizer` con `Localizer.Catalog` (o prendilo in prestito via `Translator.from_compiled`) per formattare HTML ricco MF2 con isolamento automatico `<bdi>`, valute esatte, unità in byte e controlli RTL senza clonare il catalogo e con i parametri predefiniti di `service` Blood `0.0.28`:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // parametro predefinito CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false per de-DE, true per ar-SA / he
}
```

Servono tutti i 459 locale numerici CLDR e 7.788 likely subtag? Scarica `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` da GitHub Releases e montali zero-copy con `BlobProvider.from_bytes`; vedi [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Cosa offre

| Area | Funzionalità | Moduli |
|---|---|---|
| **Dati CLDR v48 e `DataProvider`** | Tabelle CLDR `48.2.3` offline fissate via SHA-256 (core compatto `BakedProvider` + pacchetti binari `.bdat` v1 a 16 sezioni zero-copy `BlobProvider.from_bytes` su GitHub Releases) e servizio puro `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL e BiDi** | Subtag inline `Copy` (`Language`, `Script`, `Region`), estensioni `-u-` canoniche (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), catene di fallback `NonEmptyVec`, likely subtag e alias CLDR, RTL su 37 scritture, `TextDirection.detect` Unicode 18.0.0 senza allocazioni. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negoziazione HTTP e POSIX** | Parser limitato RFC 9110 `Accept-Language` (`q` in millesimi esatti, esclusioni `;q=0`), Lookup e Filtering RFC 4647, rilevamento `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurali CLDR a 6 forme e intervalli** | Regole esatte cardinali (224 locale), ordinali (108 locale) e intervalli plurali (91 locale) su `Zero`, `One`, `Two`, `Few`, `Many`, `Other` tramite `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilato e `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizzate (`FunctionRegistry` e `service Mf2Functions`), `@attr`, `FormatResult` diagnostico, isolamento `FSI`..`PDI` e `<bdi>`, `CompiledMessage` precompilato, `html.Html` sicuro XSS (17 tag consentiti). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Numeri esatti, 166 valute e intervalli** | Formattazione `decimal.Decimal` a 96 bit (raggruppamento occidentale `3,3` e indiano `3,2`), 5 sistemi numerici (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` zero-alloc e `parse_decimal`, tutte le 166 valute attive ISO 4217 + 255 valute regionali predefinite, stili `Standard`/`Accounting`, intervalli localizzati e `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Unità, durate, date e scheletri** | `MeasureUnit` CLDR su 8 domini (48 unità + `Per` composto, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), byte SI/IEC, date `std.time` con `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` ecc.), intervalli data/ora, `DatePart`/`ListPart`, `RelativeStyle.Auto`, liste CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Collation, NFC, maiuscole e segmentazione** | `Collator` UCA 17.0.0 / CLDR 48.2 in puro Blood (4 livelli, adattamenti linguistici, ordinamento numerico, `sort_key_into`, `contains`, percorso rapido SIMD `std.simd.u8x16`), Unicode 18.0.0 NFC basato su `std.text` (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, percorso zero-alloc ASCII/`< U+0300`, `900.3 ns`, 100% `NormalizationTest.txt`), `to_upper`/`to_lower`/`to_title` sensibili al locale (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), e `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zero-copy con soppressioni CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS e Audit v2** | Servizio puro `service i18n.Localizer` con parametri predefiniti (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + budget `capacity_bytes`, `CompiledCatalog`, `Translator` zero-clone, parser/esportatori ARB / XLIFF 2.0 immune a XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) e `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON e SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Generazione `i18n.gen` a compilazione** | Generatore di codice Blood tipizzato in puro Blood (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) che emette funzioni infallibili conformi a `lexicon: true` con controllo statico di chiavi/tipi e rilevamento chiavi morte tramite `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Pacchetti companion (`pkg/i18n_*`)

| Pacchetto | Percorso e `caps` | Funzionalità |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` con `Disambiguation` per salti/sovrapposizioni DST), caricamento TZif `load_zone` / `load_zone_from_dir`, nomi fuso localizzati (`ZoneNameStyle`) e MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefisso URL con protezione open-redirect `//` e `/\`, cookie, `Accept-Language`), fusione header `Content-Language` e `Vary`, tag `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` e `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | Conversione `MessagePart` in `ui.tokens.RichDoc` (`RichStylePalette`), mirroring RTL su `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), finestre `ui.Alert` localizzate protette (`localized_alert`, `localizer_alert`), `safe_link_href` e `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Rendering ANSI SGR + OSC 8 protetto (`parts_to_ansi`), bonifica `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` rigoroso e helper RTL per `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Esempi eseguibili

Ogni esempio è codice Blood `0.0.28` autonomo verificato in uno workspace isolato da `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Esempio | Cosa mostra |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator`, caricamento catalogo JSON, messaggi localizzati, centesimi `.EUR`, dimensioni in byte, controllo RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multiselettore, span `MessagePart` `{#bold}` / `{#link}`, filtraggio XSS degli URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Raggruppamento indiano `3,2`, `parse_decimal` (`de-DE`), `USD` `.Accounting`, relativo `yesterday`, data civile, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` annidato + `CatalogAudit` che rileva `MissingPluralBranch` in polacco rispetto a un catalogo completo a 4 forme. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` con `Localizer.Catalog`, parametri predefiniti di `service` Blood `0.0.28`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` e `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personalizzato via `FunctionRegistry` e isolamento `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` e plurali), `DurationFormat`, intervalli valuta/data, `DateSkeleton`, `Collator` (`sv`, numerico, `contains`), casing `tr`/`el`/`nl`/`de`, `WordSegmenter` e `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negoziazione richieste `i18n.http` (prefisso URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tag HTML `hreflang` e `Localizer` per richiesta in `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` di `i18n.time` con caricamento TZif via `MemFs`, risoluzione salti DST, nomi fuso localizzati, città esempio e MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Flusso completo `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` con `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + mirroring RTL su `ui.View` + `ui.Alert` localizzata protetta + link interattivi) e `i18n.tui` (ANSI SGR/OSC 8 protetto + `tui.TestApp` + bonifica terminale). |

---

<a id="benchmarks"></a>
## Prestazioni misurate

Misurate su Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, picco RSS `2.5-3.1 MiB`):

| Benchmark | Carico di lavoro | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Percorso rapido ASCII SIMD `u8x16` di `Collator.compare` (0 alloc) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | Plurali a 6 forme arabo + sloveno + lituano (0 alloc) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Plurali cardinali polacco + russo + francese (0 alloc) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` su `"1.234.567,89"` in `de-DE` (0 alloc) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alloc) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` raggruppamento indiano `3,2` (0 alloc) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plurale + intervallo + valuta + mese | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Normalizzazione cifre arabe (`ar-SA`) + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alloc) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Plurale ICU1 precompilato + HTML `*_into` sicuro XSS (0 alloc) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` zero-clone + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | Canonicalizzazione di 3 tag BCP 47 (subtag `Copy`) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` a `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` stili `Short` + `Digital` (0 alloc) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` precompilato + `<bdi>` automatico in `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` unità semplici + composte `Per` (0 alloc) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 precompilato `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Intervalli localizzati valuta, data e unità `*_range_into` (0 alloc) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Plurale ICU1 interpretato + `html.Html` sicuro XSS | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` con 5 voci su 15 locale | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Parsing JSON annidato e flattening `SecureMap` | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 via `std.text` UAX #15 (0 alloc) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | Parsing catalogo ARB + estrazione metadati `@key` | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | MF2 interpretato `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + tailoring, 0 alloc) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR zero-copy | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | Parsing cataloghi XLIFF 2.0 + Gettext `.po` | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Analisi e generazione `i18n.gen` end-to-end da ARB/XLIFF/PO | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Usato in produzione

[**Tiny Blood**](https://tinyblood.com/) esegue `blood-i18n` in produzione per alimentare uno studio di compressione immagini e CLI senza archiviazione orientato alla privacy in **15 lingue** e **180 rotte HTML renderizzate lato server**, gestendo negoziazione HTTP `Accept-Language`, errori API localizzati, dizionari client, plurali CLDR e formattazione di byte, numeri e valute da una singola codebase in puro Blood.

---

<a id="compatibility"></a>
## Compatibilità e verifica

- **Toolchain e target:** Costruito per Blood `0.0.28`; verificato nativamente su macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM e verificato meccanicamente su `wasm32-unknown-unknown` a 0 importazioni (`73,188` B macOS / `75,669` B Ubuntu CI core minimo vs budget `90,000` B; `333,313` B macOS / `342,277` B Ubuntu CI sonda completa vs budget `360,000` B via `./scripts/verify-wasm.sh`).
- **Conformità agli standard:** Verificata meccanicamente offline sulle suite ufficiali Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100,0%**, `0` esclusioni), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** in `blood test`, `20,171/20,171` completa), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinali, **1,174/1,174** ordinali, **441/441** intervalli plurali, **166/166** valute ISO 4217, **37/37** simboli numerici base, **452/452** `likelySubtags` base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) e CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted in `blood test`, `434,107/434,107` completo); vedi [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Sicurezza e limiti anti-DoS:** Applica tetti rigorosi su byte di input, profondità, rami, dichiarazioni, chiavi, TMS/codegen, `MAX_DATA_BLOB_BYTES` e `capacity_bytes` di `std.SecureMap` con aritmetica sicura contro overflow (`a > limit || b > limit - a`), parser XLIFF 2.0 immune a XXE e controlli rafforzati nei pacchetti companion (incluse `localized_alert`/`localizer_alert` conformi a `ui.Window.show_alert`); verificato su **35/35** fuzzer VM da 10 s (`837,930` casi, `0` trap), `229/229` test dev, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` guardie `@budget(max_heap_allocs: 0)`, `752/752` elementi `pub` + `708/708` campi/varianti/op (`scripts/arch_docs.py`) e `35/35` test sensori; vedi [SECURITY.md](../../SECURITY.md).
- **Documentazione e suite di verifica:** Leggi [docs/GUIDE.md](../GUIDE.md) e [docs/ARCHITECTURE.md](../ARCHITECTURE.md), oppure riproduci in locale:

```sh
./scripts/gate.sh                      # Gate a 8 fasi: harness, architettura, sensori, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 esempi + core/full/subset BDAT E2E, codegen, doppio wasm32 0 import
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guidato da copertura su 35 target
blood test --asan --skip-tag fuzz      # Suite nativa AddressSanitizer (194/194)
blood test --ubsan --skip-tag fuzz     # Suite nativa UndefinedBehaviorSanitizer (194/194)
blood bench --samples 10               # Microbenchmark statistici (-O3, 31 benchmark)
```

---

<a id="roadmap"></a>
## Stabilità e roadmap (`v1.3.1`)

`blood-i18n` `v1.3.1` introduce la validazione rafforzata degli host URL in `scripts/markdown_links.py` (`35/35` test sensori, risolvendo CodeQL CWE-20) sul supporto completo a **Blood `0.0.28`** (100% retrocompatibile SemVer con `v1.0.0`--`v1.3.0`): parametri predefiniti sulle operazioni `service` (`Localizer`, `localizer_*`, `Translator` e `DataProvider`), builder puri `caps: []` di `ui.Alert` localizzata protetta in `i18n.ui`, e consolidamento completo di Unicode 18.0.0 UAX #15 su `std.text` (`-30,069` B di tabelle duplicate, `normalize_nfc_into` **3,34x** più veloce a `900.3 ns`, WASM a 0 importazioni ridotto a **`73,188` B** macOS / **`75,669` B** Linux core minimo e **`333,313` B** macOS / **`342,277` B** Linux completo [`17,723` B margine Linux]), uniti a **461/461 (100,0%, `0` esclusioni)** MF2 WG, rilascio deterministico automatico `.bdat` + `SHA256SUMS.txt` su GitHub Releases, `752/752` elementi `pub` + `708/708` campi/varianti/op (`scripts/arch_docs.py`), `0` segnalazioni `lexicon: true` e `--dead`, `35/35` target di fuzzing e 4 pacchetti companion protetti (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) mantenendo `pkg/i18n` rigorosamente `caps: []`.

> [!NOTE]
> **Impegno di stabilità SemVer `1.0.0`:** Le API pubbliche di `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` e `i18n.tui` seguono [Semantic Versioning](https://semver.org/) per tutte le release `1.x`, mentre i pin del compilatore seguono Blood `0.0.x`. Consulta la direzione post-`1.0` in [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contributi e licenza

I contributi sono benvenuti. Leggi [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) e [CHANGELOG.md](../../CHANGELOG.md) prima di aprire una pull request.

Se `blood-i18n` aiuta il tuo progetto Blood, considera di mettere una stella al repository o di [sponsorizzare lo sviluppo su GitHub](https://github.com/sponsors/FernandoX7).

Rilasciato con [Licenza MIT](../../LICENSE).
