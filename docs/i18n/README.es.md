<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema de blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacionalización y Unicode MessageFormat 2.0 en Blood puro para código nativo y WebAssembly</b><br>
  <i>Cero FFI · Cero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exacto de 96 bits · CLDR v48 · UCA Collator · MF2 WG 450/450 · Plurales 9.4 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Cero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 importaciones"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licencia MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Escaneo HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 y MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal exacto de 96 bits"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Conformidad verificada"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="En producción · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Inicio rápido</a> ·
  <a href="#features">Capacidades</a> ·
  <a href="#examples">Ejemplos</a> ·
  <a href="#benchmarks">Rendimiento</a> ·
  <a href="../CONFORMANCE.md">Conformidad</a> ·
  <a href="#used-in-production">En producción</a> ·
  <a href="#compatibility">Compatibilidad</a> ·
  <a href="#roadmap">Hoja de ruta</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.26 puro · Cero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 importaciones WASM</b><br><sub><code>346,851</code> B / presupuesto <code>360,000</code> B</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurales · 166 divisas · 48 unidades</sub></td>
    <td align="center" width="25%"><b>MF2 · UCA · UAX #29</b><br><sub>450/450 MF2 · 100% Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) es una biblioteca autónoma de internacionalización para Blood <code>0.0.26</code>. Combina etiquetas BCP 47 inline <code>Copy</code>, detección y aislamiento BiDi Unicode 18.0.0, datos CLDR v48 fijados por SHA-256 con <code>service i18n.DataProvider</code> conectable, <code>MeasureUnit</code> / <code>DurationFormat</code> / rangos / <code>DateSkeleton</code> / <code>*_to_parts</code>, <code>Collator</code> UCA/CLDR puro con aceleración SIMD ASCII, conversión de mayúsculas/minúsculas sensible al idioma, segmentadores UAX #29 sin copias, Unicode MessageFormat 2.0 completo (LDML Parte 9) con <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> precompilado, el efecto algebraico puro <code>service i18n.Localizer</code>, pseudolocalización y renderizado HTML seguro frente a XSS dentro de un paquete <code>caps: []</code> acotado y endurecido contra HashDoS.</sub></p>

---

<a id="quick-start"></a>
## Inicio rápido en 30 segundos

Agrega `blood-i18n` en `package.blood` y bloquea las dependencias con `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.5.0" }
        }
    ]
}
```

Compila un `Catalog` una vez y proporciona `service i18n.Localizer` mediante `Localizer.Catalog` (o toma prestado con `Translator.from_compiled`) para formatear HTML enriquecido MF2 con aislamiento automático `<bdi>`, divisas exactas, unidades en bytes y comprobaciones RTL sin clonar el catálogo:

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
    let rtl = i18n.Localizer.is_rtl()                                          // false para de-DE, true para ar-SA / he
}
```

---

<a id="features"></a>
## Qué hace

| Área | Capacidades | Módulos |
|---|---|---|
| **Datos CLDR v48 y `DataProvider`** | Tablas CLDR `48.2.3` sin conexión fijadas por SHA-256 (núcleo compacto `BakedProvider` + paquetes binarios `.bdat` v1 de 16 secciones sin copias `BlobProvider.from_bytes`) y efecto puro `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL y BiDi** | Subetiquetas inline `Copy` (`Language`, `Script`, `Region`), extensiones `-u-` canónicas (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), cadenas de respaldo `NonEmptyVec`, subetiquetas probables y alias CLDR, RTL de 37 escrituras, `TextDirection.detect` Unicode 18.0.0 sin asignaciones. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negociación HTTP y POSIX** | Analizador acotado `Accept-Language` según RFC 9110 (`q` en milésimas exactas, exclusiones `;q=0`), Lookup y Filtering según RFC 4647, detección de `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurales CLDR de 6 formas y rangos** | Reglas exactas de cardinales (224 idiomas), ordinales (108 idiomas) y rangos plurales (91 idiomas) en `Zero`, `One`, `Two`, `Few`, `Many`, `Other` sobre `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilado y `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizados (`FunctionRegistry` y `service Mf2Functions`), `@attr`, `FormatResult` diagnóstico, aislamiento `FSI`..`PDI` y `<bdi>`, `CompiledMessage` precompilado, `html.Html` seguro frente a XSS (17 etiquetas permitidas). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Números exactos, 166 divisas y rangos** | Formato con `decimal.Decimal` de 96 bits (agrupación occidental `3,3` e india `3,2`), 5 sistemas de numeración (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` sin asignaciones y `parse_decimal`, las 166 divisas activas ISO 4217 + 255 regiones por defecto, estilos `Standard`/`Accounting`, rangos localizados y `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unidades, duraciones, fechas y esqueletos** | `MeasureUnit` CLDR de 8 dominios (48 unidades + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), bytes SI/IEC, fechas `std.time` con `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, etc.), rangos de fecha/hora, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listas CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Colación, mayúsculas y segmentación** | `Collator` UCA 17.0.0 / CLDR 48.2 en Blood puro (4 niveles, adaptaciones por idioma, orden numérico, `sort_key_into`, `contains`, ruta rápida SIMD `std.simd.u8x16`), `to_upper`/`to_lower`/`to_title` sensibles al idioma (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), y `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 sin copias con supresiones CLDR. | `collation/*.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog` y Audit v2** | Efecto puro `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` con límite `capacity_bytes`, `CompiledCatalog`, `Translator` sin clonación y `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON y SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

---

<a id="examples"></a>
## Ejemplos ejecutables

Cada ejemplo es código Blood `0.0.26` independiente verificado en un espacio de trabajo aislado mediante `./scripts/verify-examples.sh`:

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
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` con `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` y `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personalizado con `FunctionRegistry` y aislamiento BiDi `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` y plurales), `DurationFormat`, rangos de divisa/fecha, `DateSkeleton`, `Collator` (`sv`, numérico, `contains`), mayúsculas/minúsculas (`tr`/`el`/`nl`/`de`), `WordSegmenter` y `SentenceSegmenter`. |

---

<a id="benchmarks"></a>
## Rendimiento medido

Medido en Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Benchmark | Carga de trabajo | Mediana (ns/iter) | p95 (ns/iter) | RSS pico |
|---|---|---:|---:|---:|
| `i18n.bench_plural_arabic_slovenian` | Plurales de 6 formas en árabe, esloveno y lituano (0 asignaciones) | `9.40` | `9.60` | `2.5 MiB` |
| `i18n.bench_plural_cardinal` | Plurales cardinales en polaco, ruso y francés (0 asignaciones) | `10.32` | `11.89` | `2.5 MiB` |
| `i18n.bench_collator_ascii_simd` | Ruta rápida ASCII SIMD `u8x16` en `Collator.compare` (0 asignaciones) | `11.95` | `12.79` | `2.5 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + rango + divisa + mes | `24.70` | `25.84` | `2.6 MiB` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 asignaciones) | `25.67` | `27.57` | `2.4 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` con agrupación india `3,2` (0 asignaciones) | `31.28` | `33.00` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` sobre `"1.234.567,89"` en `de-DE` (0 asignaciones) | `35.96` | `36.92` | `2.5 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 asignaciones) | `39.67` | `40.58` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | Normalización de dígitos árabes (`ar-SA`) + `parse_decimal` | `41.25` | `42.58` | `2.5 MiB` |
| `i18n.bench_compiled_message_plural_html` | Plural ICU1 precompilado + HTML `*_into` seguro frente a XSS (0 asignaciones) | `70.26` | `78.36` | `2.7 MiB` |
| `i18n.bench_locale_parse` | Canonicalización de 3 etiquetas BCP 47 (subetiquetas `Copy`) | `72.97` | `73.87` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` sin clonación + `html_into` | `95.01` | `96.44` | `2.8 MiB` |
| `i18n.bench_format_measure_into` | `format_measure_into` unidades simples + compuestas `Per` (0 asignaciones) | `140.1` | `140.3` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` precompilado + `<bdi>` automático en `html_into` | `142.7` | `145.8` | `2.8 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 precompilado `.input` + `.match` + `{#bold}` + `:bytes` | `144.4` | `145.7` | `2.8 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `159.2` | `164.3` | `2.8 MiB` |
| `i18n.bench_compiled_catalog_format_into` | Respaldo `CompiledCatalog` (`es-MX` a `es`) + `html_into` | `159.4` | `164.1` | `2.8 MiB` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `185.6` | `186.6` | `2.6 MiB` |
| `i18n.bench_format_duration_into` | `format_duration_into` estilos `Long` + `Digital` (0 asignaciones) | `242.1` | `247.6` | `2.7 MiB` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `268.8` | `274.6` | `2.5 MiB` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` de 5 entradas frente a 15 idiomas | `288.7` | `294.2` | `2.5 MiB` |
| `i18n.bench_format_ranges_into` | Rangos localizados `*_range_into` de divisa, fecha y unidad (0 asignaciones) | `298.9` | `300.7` | `2.8 MiB` |
| `i18n.bench_format_message_plural_html` | Plural ICU1 interpretado + `html.Html` seguro frente a XSS | `315.4` | `323.7` | `2.7 MiB` |
| `i18n.bench_catalog_from_json` | Análisis JSON anidado y aplanado en `SecureMap` | `464.8` | `531.5` | `2.6 MiB` |
| `i18n.bench_mf2_match_markup` | MF2 interpretado `.input` + `.match` + `{#bold}` + `:bytes` | `1,161.0` | `1,164.1` | `2.9 MiB` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + adaptación, 0 asignaciones) | `1,374.2` | `1,904.3` | `2.6 MiB` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR sin copias | `1,503.2` | `1,536.2` | `2.5 MiB` |

---

<a id="used-in-production"></a>
## En producción

[**Tiny Blood**](https://tinyblood.com/) ejecuta `blood-i18n` en producción para impulsar un estudio de compresión de imágenes y una CLI sin almacenamiento y centrados en la privacidad en **15 idiomas** y **180 rutas HTML renderizadas en el servidor**, gestionando la negociación HTTP `Accept-Language`, respuestas de error de API localizadas, diccionarios de cliente, plurales CLDR y formato de bytes, números y divisas desde una única base de código en Blood puro.

---

<a id="compatibility"></a>
## Compatibilidad y verificación

- **Cadena de herramientas y destinos:** Construido para Blood `0.0.26`; verificado de forma nativa en macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), la máquina virtual de Blood y compilado con verificación mecánica de 0 importaciones a `wasm32-unknown-unknown` (`346,851` B / presupuesto de `360,000` B mediante `./scripts/verify-wasm.sh`).
- **Conformidad con estándares:** Verificado mecánicamente sin conexión frente a las suites oficiales Unicode MF2 WG (`LDML48.2`, **450/450** pruebas no-NFC aprobadas; 11 casos NFC documentados), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinales, **1,174/1,174** ordinales, **441/441** rangos plurales, **166/166** divisas ISO 4217, **37/37** símbolos numéricos base, **452/452** `likelySubtags` base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) y CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted en `blood test`, `434,107/434,107` completo); consulta [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Seguridad y límites frente a DoS:** Aplica topes estrictos de bytes de entrada, profundidad de anidamiento, ramas, declaraciones, claves de catálogo, `MAX_DATA_BLOB_BYTES` y `capacity_bytes` de `std.SecureMap` usando aritmética segura contra desbordamientos (`a > limit || b > limit - a`); consulta [SECURITY.md](../../SECURITY.md).
- **Suite de verificación:**

```sh
./scripts/gate.sh                      # Harness, arquitectura, sensores, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 8 ejemplos, wasm32 sin importaciones
blood test --fuzz 10s --tag fuzz       # Fuzzing en VM guiado por cobertura en 22 objetivos
blood test --asan --skip-tag fuzz      # Suite nativa con AddressSanitizer
blood bench --samples 5                # Microbenchmarks estadísticos (-O3)
```

---

<a id="roadmap"></a>
## Hoja de ruta y estado pre-1.0

`blood-i18n` evoluciona activamente hacia la **calidad de paquete oficial `pkg/i18n` de Blood** (`v1.0.0`): partiendo del pipeline sin conexión CLDR v48, `service i18n.DataProvider`, unidades universales `MeasureUnit`/rangos/`DateSkeleton`, `Collator` UCA/CLDR, mayúsculas por idioma, segmentación UAX #29 y la conformidad completa con Unicode MF2 de `v0.5.0`, las próximas versiones añadirán generación de código con seguridad de tipos en compilación (`i18n.gen`), formatos TMS (ARB, XLIFF 2.0, Gettext `.po`) e integraciones del ecosistema (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Tanto Blood (`0.0.x`) como `blood-i18n` (`0.x`) están en fase previa a la versión 1.0 y evolucionan rápidamente. Las próximas versiones menores pueden incluir cambios incompatibles de API en el camino hacia `v1.0.0`. Consulta los próximos hitos y objetivos de diseño en [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contribuciones y licencia

Las contribuciones son bienvenidas. Lee [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) y [CHANGELOG.md](../../CHANGELOG.md) antes de abrir un pull request.

Si `blood-i18n` ayuda a tu proyecto en Blood, considera darle una estrella al repositorio o [patrocinar el desarrollo en GitHub](https://github.com/sponsors/FernandoX7).

Publicado bajo la [Licencia MIT](../../LICENSE).
