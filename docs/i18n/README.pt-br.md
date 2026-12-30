<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema do blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacionalização e Unicode MessageFormat 2.0 em Blood puro para nativo e WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exato de 96 bits · CLDR v48 · UCA Collator · MF2 WG 450/450 · Collator SIMD 10,51 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 imports"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licença MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Verificação HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 e MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal exato de 96 bits"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Conformidade verificada"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produção · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Início rápido</a> ·
  <a href="#features">Recursos</a> ·
  <a href="../GUIDE.md">Guia</a> ·
  <a href="../ARCHITECTURE.md">Arquitetura</a> ·
  <a href="#examples">Exemplos</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="../CONFORMANCE.md">Conformidade</a> ·
  <a href="#used-in-production">Produção</a> ·
  <a href="#compatibility">Compatibilidade</a> ·
  <a href="#roadmap">Roteiro</a> ·
  <a href="#license">Licença</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <a href="./README.de.md">Deutsch</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <b>Português (Brasil)</b> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.26 puro · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 imports WASM</b><br><sub><code>330,901</code> B completo · <code>80,706</code> B núcleo</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurais · 166 moedas · 48 unidades</sub></td>
    <td align="center" width="25%"><b>MF2 · UCA · UAX #29</b><br><sub>450/450 MF2 · 100% Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) é um workspace de internacionalização autocontido para Blood <code>0.0.26</code>. O núcleo <code>pkg/i18n</code> reúne tags BCP 47 inline <code>Copy</code>, detecção e isolamento BiDi Unicode 18.0.0, dados CLDR v48 offline fixados por SHA-256 com <code>service i18n.DataProvider</code> plugável, <code>MeasureUnit</code> / <code>DurationFormat</code> / intervalos / <code>DateSkeleton</code> / <code>*_to_parts</code>, <code>Collator</code> UCA/CLDR puro com aceleração SIMD ASCII, conversão de maiúsculas/minúsculas por idioma, segmentadores UAX #29 zero-copy, Unicode MessageFormat 2.0 completo (LDML Parte 9) com <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> pré-compilado, o efeito algébrico puro <code>service i18n.Localizer</code>, pseudolocalização, renderização HTML segura contra XSS, interoperabilidade TMS ARB/XLIFF 2.0/PO e geração de código com segurança de tipos em compilação <code>i18n.gen</code> dentro de um pacote <code>caps: []</code> limitado e protegido contra HashDoS, acompanhado de 4 pacotes complementares opcionais (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Início rápido em 30 segundos

Adicione `blood-i18n` em `package.blood` e trave as dependências com `blood pkg lock`:

```blood
Package {
    name: "my_app"
    toolchain: "0.0.26"
    entry: "my_app.main"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.1.0", path: "pkg/i18n" }
        }
    ]
}
```

Pacotes complementares oficiais opcionais vivem em `pkg/i18n_*` no mesmo workspace. Consumidores `.Git` que importam `i18n.time`, `i18n.http`, `i18n.ui` ou `i18n.tui` autorizam as capacidades e arestas FFI transitivas no `grants:` raiz (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), enquanto o núcleo `i18n` exige zero `caps` e zero `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.1.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.1.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.1.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.1.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compile um `Catalog` uma única vez e forneça `service i18n.Localizer` via `Localizer.Catalog` (ou empreste com `Translator.from_compiled`) para formatar HTML rico MF2 com isolamento `<bdi>` automático, moedas exatas, unidades de bytes e verificações RTL sem clonar o catálogo:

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
## O que ele faz

| Área | Recursos | Módulos |
|---|---|---|
| **Dados CLDR v48 e `DataProvider`** | Tabelas CLDR `48.2.3` offline fixadas por SHA-256 (núcleo enxuto `BakedProvider` + pacotes binários `.bdat` v1 de 16 seções zero-copy `BlobProvider.from_bytes`) e efeito puro `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL e BiDi** | Subtags inline `Copy` (`Language`, `Script`, `Region`), extensões `-u-` canônicas (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), cadeias de fallback `NonEmptyVec`, subtags prováveis e aliases CLDR, RTL para 37 escritas, `TextDirection.detect` Unicode 18.0.0 com zero alocação. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negociação HTTP e POSIX** | Analisador limitado de `Accept-Language` segundo RFC 9110 (`q` em milésimos exatos, exclusões `;q=0`), Lookup e Filtering segundo RFC 4647, detecção de `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurais CLDR de 6 formas e intervalos** | Regras exatas cardinais (224 idiomas), ordinais (108 idiomas) e de intervalos plurais (91 idiomas) em `Zero`, `One`, `Two`, `Few`, `Many`, `Other` sobre `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilado e `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizadas (`FunctionRegistry` e `service Mf2Functions`), `@attr`, `FormatResult` diagnóstico, isolamento `FSI`..`PDI` e `<bdi>`, `CompiledMessage` pré-compilado, `html.Html` seguro contra XSS (17 tags permitidas). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Números exatos, 166 moedas e intervalos** | Formatação `decimal.Decimal` de 96 bits (agrupamento ocidental `3,3` e indiano `3,2`), 5 sistemas numéricos (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` zero-alocação e `parse_decimal`, todas as 166 moedas ativas ISO 4217 + 255 regiões padrão, estilos `Standard`/`Accounting`, intervalos localizados e `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unidades, durações, datas e esqueletos** | `MeasureUnit` CLDR de 8 domínios (48 unidades + `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), bytes SI/IEC, datas `std.time` com `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`, etc.), intervalos de data/hora, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listas CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Colação, maiúsculas e segmentação** | `Collator` UCA 17.0.0 / CLDR 48.2 em Blood puro (4 níveis, adaptações por idioma, ordenação numérica, `sort_key_into`, `contains`, caminho rápido SIMD `std.simd.u8x16`), `to_upper`/`to_lower`/`to_title` sensíveis ao idioma (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), e `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zero-copy com supressões CLDR. | `collation/*.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS e Audit v2** | Efeito puro `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + orçamento `capacity_bytes`, `CompiledCatalog`, `Translator` sem clonagem, carregadores/exportadores ARB / XLIFF 2.0 imune a XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) e `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON e SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Codegen `i18n.gen` em compilação** | Gerador de código de mensagens com segurança de tipos em Blood puro (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) emitindo funções infalíveis e limpas para `lexicon: true` com chaves/tipos verificados em compilação e detecção de chaves mortas via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Pacotes complementares (`pkg/i18n_*`)

| Pacote | Caminho e `caps` | Recursos |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` com regras `Disambiguation` para lacunas e dobras), carregamento TZif `load_zone` / `load_zone_from_dir`, nomes localizados de fuso (`ZoneNameStyle`) e MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefixo URL com proteção contra open-redirect `//`, cookie, `Accept-Language`), mesclagem `Content-Language` e `Vary`, tags `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (passando `RequestLocale` + `i18n.Translator`) e `layer LocalizedHeadersApp` (além de `provide { i18n.Localizer.Catalog(...) }` diretamente nos handlers de rota). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | Conversão de `MessagePart` para `ui.tokens.RichDoc` (`RichStylePalette`), espelhamento RTL de layout em `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` e `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Renderização ANSI SGR + OSC 8 endurecida (`parts_to_ansi`), limpeza `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` estrito e helpers RTL para `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Exemplos executáveis

Cada exemplo é um código Blood `0.0.26` independente, verificado em um workspace isolado por `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Exemplo | O que demonstra |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` com escopo, carregamento de catálogo JSON, mensagens localizadas, subunidades `.EUR`, tamanhos em bytes e verificação RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` com múltiplos seletores, trechos `MessagePart` `{#bold}` / `{#link}` e sanitização XSS de URL `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Agrupamento indiano `3,2`, `parse_decimal` (`de-DE`), `USD` em estilo `.Accounting`, relativo `yesterday`, data civil e `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` aninhado + `CatalogAudit` detectando `MissingPluralBranch` em polonês em comparação a um catálogo limpo de 4 formas. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` com `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` e `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personalizado com `FunctionRegistry` e isolamento BiDi `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` e plurais), `DurationFormat`, intervalos de moeda/data, `DateSkeleton`, `Collator` (`sv`, numérico, `contains`), maiúsculas/minúsculas (`tr`/`el`/`nl`/`de`), `WordSegmenter` e `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negociação de requisição `i18n.http` (prefixo URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tags HTML `hreflang` e `Localizer` por requisição em `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` do `i18n.time` carregando TZif via `MemFs`, resolução civil de saltos DST, nomes localizados de fuso, cidades de exemplo e MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Fluxo completo de geração `i18n.gen` + formatos TMS ARB / XLIFF 2.0 / Gettext `.po` com `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + espelhamento RTL `ui.View` + links interativos) e `i18n.tui` (ANSI SGR/OSC 8 endurecido + `tui.TestApp` + limpeza de riscos de terminal). |

---

<a id="benchmarks"></a>
## Desempenho medido

Medido em Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Benchmark | Carga de trabalho | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Caminho rápido ASCII SIMD `u8x16` em `Collator.compare` (0 alocações) | `10.51` | `10.76` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alocações) | `25.19` | `28.21` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + intervalo + moeda + mês | `60.04` | `62.65` |
| `i18n.bench_format_number_indian` | `format_decimal_into` agrupamento indiano `3,2` (0 alocações) | `73.54` | `75.98` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` em `"1.234.567,89"` em `de-DE` (0 alocações) | `77.42` | `79.27` |
| `i18n.bench_plural_arabic_slovenian` | Plurais de 6 formas em árabe + esloveno + lituano (0 alocações) | `77.74` | `83.86` |
| `i18n.bench_parse_decimal_arab` | Normalização de dígitos árabes (`ar-SA`) + `parse_decimal` | `78.37` | `79.52` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alocações) | `86.59` | `91.89` |
| `i18n.bench_plural_cardinal` | Plurais cardinais em polonês + russo + francês (0 alocações) | `92.10` | `94.91` |
| `i18n.bench_compiled_message_plural_html` | Plural ICU1 pré-compilado + HTML `*_into` seguro contra XSS (0 alocações) | `125.6` | `127.1` |
| `i18n.bench_locale_parse` | Canonicalização de 3 tags BCP 47 (subtags `Copy`) | `132.5` | `136.1` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `141.4` | `142.5` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` sem clonagem + `html_into` | `145.3` | `146.5` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` pré-compilado + `<bdi>` automático em `html_into` | `162.6` | `166.5` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` para `es`) + `html_into` | `170.1` | `175.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `175.1` | `182.2` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `260.1` | `269.8` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 pré-compilado `.input` + `.match` + `{#bold}` + `:bytes` | `270.9` | `284.4` |
| `i18n.bench_format_measure_into` | `format_measure_into` unidades simples + compostas `Per` (0 alocações) | `325.1` | `332.3` |
| `i18n.bench_format_message_plural_html` | Plural ICU1 interpretado + `html.Html` seguro contra XSS | `369.8` | `384.3` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` com 5 entradas entre 15 idiomas | `377.3` | `384.3` |
| `i18n.bench_format_ranges_into` | Intervalos localizados `*_range_into` de moeda, data e unidade (0 alocações) | `394.8` | `401.8` |
| `i18n.bench_format_duration_into` | `format_duration_into` estilos `Long` + `Digital` (0 alocações) | `441.4` | `451.6` |
| `i18n.bench_catalog_from_json` | Parsing JSON aninhado e achatamento em `SecureMap` | `683.4` | `694.7` |
| `i18n.bench_catalog_from_arb` | Parsing de catálogo ARB + extração de metadados `@key` | `945.9` | `957.6` |
| `i18n.bench_mf2_match_markup` | MF2 interpretado `.input` + `.match` + `{#bold}` + `:bytes` | `1,301.1` | `1,342.4` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + adaptação, 0 alocações) | `1,303.8` | `1,315.3` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR zero-copy | `1,442.2` | `1,487.5` |
| `i18n.bench_catalog_from_xliff_po` | Parsing de catálogos XLIFF 2.0 + Gettext `.po` | `1,547.9` | `1,620.6` |
| `i18n.bench_i18n_gen_codegen` | Análise e emissão `i18n.gen` ponta a ponta (ARB/XLIFF/PO) | `13,525` | `13,655` |

---

<a id="used-in-production"></a>
## Em produção

O [**Tiny Blood**](https://tinyblood.com/) executa o `blood-i18n` em produção para alimentar um estúdio de compressão de imagens e uma CLI sem armazenamento e com foco em privacidade em **15 idiomas** e **180 rotas HTML renderizadas no servidor**, tratando negociação HTTP `Accept-Language`, respostas de erro da API localizadas, dicionários de cliente, plurais CLDR e formatação de bytes, números e moedas a partir de uma única base de código em Blood puro.

---

<a id="compatibility"></a>
## Compatibilidade e verificação

- **Toolchain e alvos:** Construído para Blood `0.0.26`; verificado nativamente no macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), na VM do Blood e verificado mecanicamente com 0 imports para `wasm32-unknown-unknown` (`330,901` (`80,706` core) B / orçamento de `360,000` B via `./scripts/verify-wasm.sh`).
- **Conformidade com padrões:** Verificado mecanicamente offline nas suítes oficiais Unicode MF2 WG (`LDML48.2`, **450/450** testes não-NFC aprovados; 11 casos NFC documentados), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinais, **1,174/1,174** ordinais, **441/441** intervalos plurais, **166/166** moedas ISO 4217, **37/37** símbolos numéricos principais, **452/452** `likelySubtags` principais), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) e CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted em `blood test`, `434,107/434,107` completo); consulte [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Segurança e limites contra DoS:** Impõe limites estritos de bytes de entrada, profundidade de aninhamento, ramificações, declarações, chaves de catálogo, TMS/codegen, `MAX_DATA_BLOB_BYTES` e `capacity_bytes` de `std.SecureMap` com aritmética protegida contra overflow (`a > limit || b > limit - a`), além de parsing XLIFF 2.0 imune a XXE e controles reforçados nos pacotes complementares; consulte [SECURITY.md](../../SECURITY.md).
- **Suíte de verificação:**

```sh
./scripts/gate.sh                      # Harness, arquitetura, sensores, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 exemplos, codegen, wasm32 0 imports
blood test --fuzz 10s --tag fuzz       # Fuzzing em VM guiado por cobertura em 33 alvos
blood test --asan --skip-tag fuzz      # Suíte nativa com AddressSanitizer
blood test --ubsan --skip-tag fuzz     # Suíte nativa com UndefinedBehaviorSanitizer (188/188)
blood bench --samples 10               # Microbenchmarks estatísticos (-O3)
```

---

<a id="roadmap"></a>
## Estabilidade e roteiro (`v1.1.0`)

`blood-i18n` `v1.1.0` entrega **qualidade oficial de primeira classe para `pkg/i18n` do Blood**: APIs públicas SemVer `1.0` congeladas com contratos `ensures`, 100% de cobertura de docstrings `///` (`747/747` `blood map --docs`), `0` alertas de `lexicon: true` e `--dead`, conformidade offline CLDR v48 + MF2 WG fixada por SHA-256, geração de código `i18n.gen`, interoperabilidade TMS ARB/XLIFF 2.0/PO e 4 pacotes complementares (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`), mantendo o núcleo `pkg/i18n` estritamente `caps: []` e WASM com 0 imports.

> [!NOTE]
> **Compromisso de estabilidade SemVer `1.0.0`:** As APIs públicas de `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` e `i18n.tui` seguem [Semantic Versioning](https://semver.org/) em toda a série `1.x`, enquanto as fixações de toolchain acompanham o Blood `0.0.x`. Veja os planos pós-`1.0` em [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contribuições e licença

Contribuições são bem-vindas. Leia [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) e [CHANGELOG.md](../../CHANGELOG.md) antes de abrir um pull request.

Se o `blood-i18n` ajudar seu projeto em Blood, considere dar uma estrela no repositório ou [patrocinar o desenvolvimento no GitHub](https://github.com/sponsors/FernandoX7).

Licenciado sob a [Licença MIT](../../LICENSE).
