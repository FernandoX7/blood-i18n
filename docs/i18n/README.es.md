<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema de blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacionalización y Unicode MessageFormat 2.0 en Blood puro para código nativo y WebAssembly sin importaciones</b><br>
  <i>Cero FFI · Cero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exacto de 96 bits · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · Collator SIMD 10.97 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Cero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importaciones"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licencia MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Escaneo HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 y MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal exacto de 96 bits"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="En producción · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Por qué blood-i18n</a> ·
  <a href="#quick-start">Inicio rápido</a> ·
  <a href="#features">Capacidades</a> ·
  <a href="../GUIDE.md">Guía</a> ·
  <a href="../ARCHITECTURE.md">Arquitectura</a> ·
  <a href="#examples">Ejemplos</a> ·
  <a href="#benchmarks">Rendimiento</a> ·
  <a href="../CONFORMANCE.md">Conformidad</a> ·
  <a href="#used-in-production">En producción</a> ·
  <a href="#compatibility">Compatibilidad</a> ·
  <a href="#roadmap">Estabilidad</a> ·
  <a href="#license">Licencia</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <b>Español</b> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <a href="./README.de.md">Deutsch</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.28 puro · Cero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 importaciones WASM</b><br><sub><code>73 KB</code> núcleo (<code>73,188</code> B) · <code>333 KB</code> completo</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurales · 166 divisas · 48 unidades</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Un espacio de trabajo de internacionalización autónomo y probado en producción para Blood <code>0.0.28</code>: núcleo puro <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, <code>Decimal</code> exacto, <code>Collator</code> UCA/CLDR, Unicode 18.0.0 NFC/BiDi/mayúsculas/UAX #29, MF2 completo, efectos algebraicos, HTML seguro frente a XSS, interoperabilidad TMS y generación tipada <code>i18n.gen</code>) junto a 4 puentes complementarios aislados (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Por qué elegir `blood-i18n`

| Diferenciador | Evidencia de ingeniería verificada |
|---|---|
| **Blood puro `caps: []` y WASM con 0 importaciones** | Cero enlaces a ICU4C en C++, cero FFI y cero `std.Unsafe`. Compila con LTO a **`73,188` B** en macOS / **`75,669` B** en Ubuntu CI para el núcleo mínimo (`<= 90 KB`) y **`333,313` B** en macOS / **`342,277` B** en Ubuntu CI para la sonda interactiva completa (`<= 360 KB`) con **`0` importaciones del host**. |
| **Aritmética `Decimal` exacta de 96 bits** | Todos los números, porcentajes, unidades de medida y divisas ISO 4217 (las **166** divisas activas con 0/2/3/4 decimales) usan `decimal.Decimal` exacto y `std.i64.unsigned_abs`, sin deriva de coma flotante IEEE-754. |
| **Efectos algebraicos nativos de Blood** | Desacopla la lógica de negocio (`needs { i18n.Localizer }` con parámetros por defecto de `service` en Blood `0.0.28`) del almacenamiento de datos (`DataProvider.Baked` / `DataProvider.Blob` sin copias), funciones personalizadas `:ns:func` (`service Mf2Functions`) y pseudolocalización de QA (`Localizer.Pseudo(.EnXa \| .ArXb)`) sin clonar catálogos. |
| **Seguridad de tipos en compilación (`i18n.gen`)** | Compila catálogos JSON, ARB, XLIFF 2.0 inmune a XXE y Gettext `.po` en funciones Blood infalibles para que `blood check` rechace claves faltantes o tipos incorrectos y `blood lint --dead` detecte claves sin uso automáticamente. |
| **100.0% de conformidad Unicode oficial** | **461/461 (100.0%, `0` exclusiones)** en la suite oficial Unicode MF2 WG `LDML48.2`, **100.0%** en Unicode 18.0.0 NFC respaldado por `std.text` (`1,452/1,452` en `blood test`, `20,171/20,171` completa, `900.3 ns`), **100.0%** en plurales/divisas CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break y UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Rutas críticas bajo 15 ns y cero asignaciones** | **`10.97 ns`** en `Collator` ASCII SIMD, **`12.65-14.44 ns`** en plurales cardinales/6 formas, **`27.56 ns`** en `parse_decimal` alemán y **`34.19-37.85 ns`** en números indios, `DataProvider.Baked` y divisas ISO 4217 (`-O3`), protegidos por **`29`** guardas `@budget(max_heap_allocs: 0)`. |
| **Paquetes `.bdat` precompilados en GitHub Releases** | Usa las tablas compactas integradas por defecto o descarga `cldr48-core.bdat` (`3.9 MiB`) y `cldr48-full.bdat` (`5.9 MiB`, 459 idiomas numéricos y 7,788 subetiquetas probables) + `SHA256SUMS.txt` desde [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) y móntalos sin copias con `BlobProvider.from_bytes`. |
| **Probado en producción a escala** | Impulsa [**Tiny Blood**](https://tinyblood.com/) en **15 idiomas** y **180 rutas renderizadas en servidor** desde una única base de código en Blood puro. |

---

<a id="quick-start"></a>
## Inicio rápido en 30 segundos

Agrega `blood-i18n` en `package.blood` y fija las dependencias con `blood pkg lock`:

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

Los paquetes complementarios oficiales opcionales viven en `pkg/i18n_*` dentro del mismo espacio de trabajo. Los consumidores `.Git` que importen `i18n.time`, `i18n.http`, `i18n.ui` o `i18n.tui` autorizan las capacidades y aristas FFI transitivas en su `grants:` raíz con `source: .Blood` explícito (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), mientras que el núcleo `i18n` requiere cero `caps` y cero `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compila un `Catalog` una vez y proporciona `service i18n.Localizer` mediante `Localizer.Catalog` (o toma prestado con `Translator.from_compiled`) para formatear HTML enriquecido MF2 con aislamiento automático `<bdi>`, divisas exactas, unidades en bytes y comprobaciones RTL sin clonar el catálogo y con parámetros por defecto de `service` en Blood `0.0.28`:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // parámetro por defecto CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false para de-DE, true para ar-SA / he
}
```

¿Necesitas los 459 idiomas numéricos de CLDR y las 7,788 subetiquetas probables? Descarga `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` desde GitHub Releases y móntalos sin copias con `BlobProvider.from_bytes`; consulta [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Qué hace

| Área | Capacidades | Módulos |
|---|---|---|
| **Datos CLDR v48 y `DataProvider`** | Tablas CLDR `48.2.3` sin conexión fijadas por SHA-256 (núcleo compacto `BakedProvider` + paquetes binarios `.bdat` v1 de 16 secciones sin copias `BlobProvider.from_bytes` publicados en GitHub Releases) y efecto puro `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL y BiDi** | Subetiquetas inline `Copy` (`Language`, `Script`, `Region`), extensiones `-u-` canónicas (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), cadenas de respaldo `NonEmptyVec`, subetiquetas probables y alias CLDR, RTL de 37 escrituras, `TextDirection.detect` Unicode 18.0.0 sin asignaciones. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negociación HTTP y POSIX** | Analizador acotado `Accept-Language` según RFC 9110 (`q` en milésimas exactas, exclusiones `;q=0`), Lookup y Filtering según RFC 4647, detección de `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurales CLDR de 6 formas y rangos** | Reglas exactas de cardinales (224 idiomas), ordinales (108 idiomas) y rangos plurales (91 idiomas) en `Zero`, `One`, `Two`, `Few`, `Many`, `Other` sobre `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilado y `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizados (`FunctionRegistry` y `service Mf2Functions`), `@attr`, `FormatResult` diagnóstico, aislamiento `FSI`..`PDI` y `<bdi>`, `CompiledMessage` precompilado, `html.Html` seguro frente a XSS (17 etiquetas permitidas). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Números exactos, 166 divisas y rangos** | Formato con `decimal.Decimal` de 96 bits (agrupación occidental `3,3` e india `3,2`), 5 sistemas de numeración (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` sin asignaciones y `parse_decimal`, las 166 divisas activas ISO 4217 + 255 regiones por defecto, estilos `Standard`/`Accounting`, rangos localizados y `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Unidades, duraciones, fechas y esqueletos** | `MeasureUnit` CLDR de 8 dominios (48 unidades + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), bytes SI/IEC, fechas `std.time` con `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, etc.), rangos de fecha/hora, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listas CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Colación, NFC, mayúsculas y segmentación** | `Collator` UCA 17.0.0 / CLDR 48.2 en Blood puro (4 niveles, adaptaciones por idioma, orden numérico, `sort_key_into`, `contains`, ruta rápida SIMD `std.simd.u8x16`), normalización Unicode 18.0.0 NFC respaldada por `std.text` (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, ruta rápida sin asignaciones ASCII/`< U+0300`, `900.3 ns`, 100% `NormalizationTest.txt`), `to_upper`/`to_lower`/`to_title` sensibles al idioma (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), y `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 sin copias con supresiones CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS y Audit v2** | Efecto puro `service i18n.Localizer` con parámetros por defecto (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` con límite `capacity_bytes`, `CompiledCatalog`, `Translator` sin clonación, cargadores/exportadores ARB / XLIFF 2.0 inmune a XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) y `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON y SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Generación en compilación `i18n.gen`** | Generador de código Blood con seguridad de tipos en Blood puro (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) que emite funciones infalibles y limpias para `lexicon: true` con claves/tipos verificados en compilación y detección de claves muertas con `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Paquetes complementarios (`pkg/i18n_*`)

| Paquete | Ruta y `caps` | Capacidades |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` con reglas `Disambiguation` para huecos y pliegues), carga TZif `load_zone` / `load_zone_from_dir`, nombres localizados (`ZoneNameStyle`) y MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefijo URL con protección anti-redirección abierta `//` y `/\`, cookie, `Accept-Language`), fusión de `Content-Language` y `Vary`, etiquetas `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (pasando `RequestLocale` + `i18n.Translator`) y `layer LocalizedHeadersApp` (además de `provide { i18n.Localizer.Catalog(...) }` en manejadores de rutas). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, cero C/FFI) | Conversión de `MessagePart` a `ui.tokens.RichDoc` (`RichStylePalette`), espejo de diseño RTL en `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), alertas `ui.Alert` localizadas endurecidas (`localized_alert`, `localizer_alert`), `safe_link_href` y `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Renderizado ANSI SGR + OSC 8 endurecido (`parts_to_ansi`), limpieza `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` estricto y helpers RTL para `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Ejemplos ejecutables

Cada ejemplo es código Blood `0.0.28` independiente verificado en un espacio de trabajo aislado mediante `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Ejemplo | Qué demuestra |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` con ámbito, carga de catálogo JSON, mensajes localizados, unidades menores `.EUR`, tamaños en bytes y comprobación RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | `.input` de MF2 + `.match` multiselector, segmentos `MessagePart` `{#bold}` / `{#link}` y saneamiento XSS de URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Agrupación india `3,2`, `parse_decimal` (`de-DE`), `USD` en estilo `.Accounting`, relativo `yesterday`, fecha civil y `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` anidado + `CatalogAudit` detectando `MissingPluralBranch` en polaco frente a un catálogo limpio de 4 formas. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` con `Localizer.Catalog`, valores por defecto de `service` en Blood `0.0.28`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` y `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personalizado con `FunctionRegistry` y aislamiento BiDi `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` y plurales), `DurationFormat`, rangos de divisa/fecha, `DateSkeleton`, `Collator` (`sv`, numérico, `contains`), mayúsculas/minúsculas (`tr`/`el`/`nl`/`de`), `WordSegmenter` y `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negociación HTTP en `i18n.http` (prefijo URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, etiquetas HTML `hreflang` y `Localizer` por petición en `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` de `i18n.time` cargando TZif con `MemFs`, resolución civil de saltos DST, nombres localizados de zona, ciudades de ejemplo y MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Flujo completo de generación `i18n.gen` + formatos TMS ARB / XLIFF 2.0 / Gettext `.po` con `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + espejo RTL en `ui.View` + `ui.Alert` localizada endurecida + enlaces interactivos) e `i18n.tui` (ANSI SGR/OSC 8 endurecido + `tui.TestApp` + saneamiento de terminal). |

---

<a id="benchmarks"></a>
## Rendimiento medido

Medido en Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, RSS pico `2.5-3.1 MiB`):

| Benchmark | Carga de trabajo | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Ruta rápida ASCII SIMD `u8x16` en `Collator.compare` (0 asignaciones) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | Plurales de 6 formas en árabe, esloveno y lituano (0 asignaciones) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Plurales cardinales en polaco, ruso y francés (0 asignaciones) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` sobre `"1.234.567,89"` en `de-DE` (0 asignaciones) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 asignaciones) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` con agrupación india `3,2` (0 asignaciones) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + rango + divisa + mes | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Normalización de dígitos árabes (`ar-SA`) + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 asignaciones) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Plural ICU1 precompilado + HTML `*_into` seguro frente a XSS (0 asignaciones) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` sin clonación + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | Canonicalización de 3 etiquetas BCP 47 (subetiquetas `Copy`) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | Respaldo `CompiledCatalog` (`es-MX` a `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` estilos `Short` + `Digital` (0 asignaciones) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` precompilado + `<bdi>` automático en `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` unidades simples + compuestas `Per` (0 asignaciones) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 precompilado `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Rangos localizados `*_range_into` de divisa, fecha y unidad (0 asignaciones) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Plural ICU1 interpretado + `html.Html` seguro frente a XSS | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` de 5 entradas frente a 15 idiomas | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Análisis JSON anidado y aplanado en `SecureMap` | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 vía `std.text` UAX #15 (0 asignaciones) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | Análisis de catálogo ARB + extracción de metadatos `@key` | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | MF2 interpretado `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + adaptación, 0 asignaciones) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR sin copias | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | Análisis de catálogos XLIFF 2.0 + Gettext `.po` | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Análisis y emisión de código `i18n.gen` desde ARB/XLIFF/PO | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## En producción

[**Tiny Blood**](https://tinyblood.com/) ejecuta `blood-i18n` en producción para impulsar un estudio de compresión de imágenes y una CLI sin almacenamiento y centrados en la privacidad en **15 idiomas** y **180 rutas HTML renderizadas en el servidor**, gestionando la negociación HTTP `Accept-Language`, respuestas de error de API localizadas, diccionarios de cliente, plurales CLDR y formato de bytes, números y divisas desde una única base de código en Blood puro.

---

<a id="compatibility"></a>
## Compatibilidad y verificación

- **Cadena de herramientas y destinos:** Construido para Blood `0.0.28`; verificado de forma nativa en macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), la máquina virtual de Blood y compilado con verificación mecánica de 0 importaciones a `wasm32-unknown-unknown` (`73,188` B en macOS / `75,669` B en Ubuntu CI para el núcleo mínimo frente a `90,000` B; `333,313` B en macOS / `342,277` B en Ubuntu CI para la sonda completa frente a `360,000` B mediante `./scripts/verify-wasm.sh`).
- **Conformidad con estándares:** Verificado mecánicamente sin conexión frente a las suites oficiales Unicode MF2 WG (`LDML48.2`, **461/461** = **100.0%**, `0` exclusiones), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** en `blood test`, `20,171/20,171` completa), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinales, **1,174/1,174** ordinales, **441/441** rangos plurales, **166/166** divisas ISO 4217, **37/37** símbolos numéricos base, **452/452** `likelySubtags` base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) y CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted en `blood test`, `434,107/434,107` completo); consulta [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Seguridad y límites frente a DoS:** Aplica topes estrictos de bytes de entrada, profundidad de anidamiento, ramas, declaraciones, claves de catálogo, TMS/codegen, `MAX_DATA_BLOB_BYTES` y `capacity_bytes` de `std.SecureMap` usando aritmética segura contra desbordamientos (`a > limit || b > limit - a`), junto con análisis XLIFF 2.0 inmune a XXE y controles reforzados en los paquetes complementarios (incluyendo `localized_alert`/`localizer_alert` seguros para `ui.Window.show_alert`); verificado con **35/35** fuzzers en VM de 10 s por objetivo (`837,930` casos, `0` trampas), `229/229` pruebas dev, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` guardas `@budget(max_heap_allocs: 0)`, `752/752` elementos `pub` + `708/708` campos/variantes/operaciones (`scripts/arch_docs.py`) y `35/35` pruebas de sensores; consulta [SECURITY.md](../../SECURITY.md).
- **Documentación y suite de verificación:** Lee [docs/GUIDE.md](../GUIDE.md) y [docs/ARCHITECTURE.md](../ARCHITECTURE.md), o reprodúcelo localmente:

```sh
./scripts/gate.sh                      # Puerta de 8 etapas: harness, arquitectura, sensores, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 ejemplos + BDAT core/full/subset E2E, codegen, wasm32 sin importaciones
blood test --fuzz 10s --tag fuzz       # Fuzzing en VM guiado por cobertura en 35 objetivos
blood test --asan --skip-tag fuzz      # Suite nativa con AddressSanitizer (194/194)
blood test --ubsan --skip-tag fuzz     # Suite nativa con UndefinedBehaviorSanitizer (194/194)
blood bench --samples 10               # Microbenchmarks estadísticos (-O3, 31 benchmarks)
```

---

<a id="roadmap"></a>
## Estabilidad y hoja de ruta (`v1.3.1`)

`blood-i18n` `v1.3.1` añade validación endurecida de host de URL en `scripts/markdown_links.py` (`35/35` pruebas de sensores, resolviendo CodeQL CWE-20) sobre el soporte completo de **Blood `0.0.28`** (100% compatible SemVer con `v1.0.0`--`v1.3.0`): parámetros por defecto en operaciones de `service` (`Localizer`, `localizer_*`, `Translator` y `DataProvider`), constructores puros `caps: []` de `ui.Alert` localizada endurecida en `i18n.ui`, y consolidación total de Unicode 18.0.0 UAX #15 sobre `std.text` eliminando `30,069` B de tablas duplicadas, acelerando `normalize_nfc_into` **3.34x** (`900.3 ns`) y reduciendo WASM sin importaciones a **`73,188` B** macOS / **`75,669` B** Linux en el núcleo mínimo y **`333,313` B** macOS / **`342,277` B** Linux en la sonda completa (`17,723` B de margen en Linux), junto con **461/461 (100.0%, `0` exclusiones)** en MF2 WG, publicación determinista de `.bdat` + `SHA256SUMS.txt` en GitHub Releases, `752/752` elementos `pub` + `708/708` campos/variantes/operaciones (`scripts/arch_docs.py`), `0` hallazgos en `lexicon: true` y `--dead`, `35/35` objetivos de fuzzing y 4 puentes complementarios endurecidos (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) manteniendo `pkg/i18n` estrictamente en `caps: []`.

> [!NOTE]
> **Compromiso de estabilidad SemVer `1.0.0`:** Las APIs públicas de `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` e `i18n.tui` siguen [Semantic Versioning](https://semver.org/) en toda la serie `1.x`, mientras las fijaciones del compilador acompañan a Blood `0.0.x`. Consulta la dirección posterior a `1.0` en [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contribuciones y licencia

Las contribuciones son bienvenidas. Lee [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) y [CHANGELOG.md](../../CHANGELOG.md) antes de abrir un pull request.

Si `blood-i18n` ayuda a tu proyecto en Blood, considera darle una estrella al repositorio o [patrocinar el desarrollo en GitHub](https://github.com/sponsors/FernandoX7).

Publicado bajo la [Licencia MIT](../../LICENSE).
