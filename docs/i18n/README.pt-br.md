<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacionalização e Unicode MessageFormat 2.0 em Blood puro para nativo e WebAssembly com 0 imports</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exato de 96 bits · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · Collator SIMD 10.97 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Zero FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 imports"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Licença MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Scan HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 e MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Decimal exato de 96 bits"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Produção · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Por que blood-i18n?</a> ·
  <a href="#quick-start">Início rápido</a> ·
  <a href="#features">Recursos</a> ·
  <a href="../GUIDE.md">Guia</a> ·
  <a href="../ARCHITECTURE.md">Arquitetura</a> ·
  <a href="#examples">Exemplos</a> ·
  <a href="#benchmarks">Desempenho</a> ·
  <a href="../CONFORMANCE.md">Conformidade</a> ·
  <a href="#used-in-production">Produção</a> ·
  <a href="#compatibility">Compatibilidade</a> ·
  <a href="#roadmap">Estabilidade</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Blood 0.0.28 puro · Zero <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 imports WASM</b><br><sub><code>73 KB</code> núcleo (<code>73,188</code> B) · <code>333 KB</code> completo</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 plurais · 166 moedas · 48 unidades</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Um workspace autossuficiente e comprovado em produção para internacionalização em Blood <code>0.0.28</code>: núcleo puro <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, <code>Decimal</code> exato, <code>Collator</code> UCA/CLDR, Unicode 18.0.0 NFC/BiDi/caixa/UAX #29, MF2 completo, efeitos algébricos, HTML seguro contra XSS, interoperabilidade TMS e geração de código tipada <code>i18n.gen</code>) junto a 4 pacotes complementares isolados (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Por que escolher `blood-i18n`?

| Diferencial | Prova de engenharia verificada |
|---|---|
| **Blood puro `caps: []` e WASM 0 imports** | Zero bindings C++ ICU4C, zero FFI e zero `std.Unsafe`. Compila com LTO tree-shaking para **`73,188` B** macOS / **`75,669` B** Ubuntu CI no núcleo mínimo (`<= 90 KB`) e **`333,313` B** macOS / **`342,277` B** Ubuntu CI na sonda completa (`<= 360 KB`) com **`0` imports do host**. |
| **Aritmética `Decimal` exata de 96 bits** | Todo número, percentual, unidade de medida e moeda ISO 4217 (todas as **166** moedas ativas, 0/2/3/4 casas decimais) usa `decimal.Decimal` exato e `std.i64.unsigned_abs`, sem desvio de ponto flutuante IEEE-754. |
| **Efeitos algébricos nativos do Blood** | Separe lógica de negócio (`needs { i18n.Localizer }` com parâmetros padrão de `service` no Blood `0.0.28`) de dados (`DataProvider.Baked` / `DataProvider.Blob` zero-copy), formatadores `:ns:func` (`service Mf2Functions`) e pseudolocalização QA (`Localizer.Pseudo(.EnXa \| .ArXb)`) sem clonar catálogos. |
| **Segurança de tipos em compilação (`i18n.gen`)** | Compile catálogos JSON, ARB, XLIFF 2.0 imune a XXE e Gettext `.po` em funções Blood infalíveis para que `blood check` rejeite chaves ausentes ou tipos errados e `blood lint --dead` aponte chaves não usadas automaticamente. |
| **100.0% de conformidade Unicode oficial** | **461/461 (100.0%, `0` exclusões)** na suíte oficial Unicode MF2 WG `LDML48.2`, **100.0%** em Unicode 18.0.0 NFC apoiado em `std.text` (`1,452/1,452` em `blood test`, `20,171/20,171` completa, `900.3 ns`), **100.0%** em plurais/moedas CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break e UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Hot paths abaixo de 15 ns e zero alocações** | **`10.97 ns`** no `Collator` ASCII SIMD, **`12.65-14.44 ns`** em plurais 6 formas/cardinais, **`27.56 ns`** em `parse_decimal` alemão e **`34.19-37.85 ns`** em números indianos, `DataProvider.Baked` e moedas ISO 4217 (`-O3`), protegidos por **`29`** guardas `@budget(max_heap_allocs: 0)`. |
| **Pacotes `.bdat` prontos no GitHub Releases** | Envie tabelas enxutas integradas por padrão ou baixe `cldr48-core.bdat` (`3.9 MiB`) e `cldr48-full.bdat` (`5.9 MiB`, 459 locales numéricos e 7.788 subtags prováveis) + `SHA256SUMS.txt` verificados por SHA-256 nos [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) e monte zero-copy com `BlobProvider.from_bytes`. |
| **Comprovado em produção em escala** | Impulsiona o [**Tiny Blood**](https://tinyblood.com/) em **15 idiomas** e **180 rotas renderizadas no servidor** a partir de uma única base em Blood puro. |

---

<a id="quick-start"></a>
## Início rápido em 30 segundos

Adicione `blood-i18n` ao `package.blood` e fixe as dependências com `blood pkg lock`:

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

Pacotes complementares oficiais opcionais vivem em `pkg/i18n_*` no mesmo workspace. Consumidores `.Git` que importam `i18n.time`, `i18n.http`, `i18n.ui` ou `i18n.tui` autorizam capacidades e arestas FFI transitivas no `grants:` raiz com `source: .Blood` explícito (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), enquanto o núcleo `i18n` requer zero `caps` e zero `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Compile um `Catalog` uma vez e forneça `service i18n.Localizer` com `Localizer.Catalog` (ou empreste via `Translator.from_compiled`) para formatar HTML rico MF2 com isolamento `<bdi>` automático, moedas exatas, unidades em bytes e checagem RTL sem clonar o catálogo e com parâmetros padrão de `service` no Blood `0.0.28`:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // parâmetro padrão CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false para de-DE, true para ar-SA / he
}
```

Precisa de todos os 459 locales numéricos CLDR e 7.788 subtags prováveis? Baixe `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` nos GitHub Releases e monte zero-copy com `BlobProvider.from_bytes` -- veja [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## O que ele faz

| Área | Recursos | Módulos |
|---|---|---|
| **Dados CLDR v48 e `DataProvider`** | Tabelas CLDR `48.2.3` offline fixadas por SHA-256 (núcleo compacto `BakedProvider` + pacotes binários `.bdat` v1 de 16 seções zero-copy `BlobProvider.from_bytes` publicados no GitHub Releases) e efeito puro `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL e BiDi** | Subtags inline `Copy` (`Language`, `Script`, `Region`), extensões `-u-` canônicas (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), cadeias de fallback `NonEmptyVec`, subtags prováveis e aliases CLDR, RTL de 37 escritas, `TextDirection.detect` Unicode 18.0.0 sem alocações. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negociação HTTP e POSIX** | Parser limitado RFC 9110 `Accept-Language` (`q` em milésimos exatos, exclusões `;q=0`), Lookup e Filtering RFC 4647, detecção de `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurais CLDR de 6 formas e faixas** | Regras exatas de cardinais (224 locales), ordinais (108 locales) e faixas plurais (91 locales) em `Zero`, `One`, `Two`, `Few`, `Many`, `Other` sobre `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilado e `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizados (`FunctionRegistry` e `service Mf2Functions`), `@attr`, `FormatResult` diagnóstico, isolamento `FSI`..`PDI` e `<bdi>`, `CompiledMessage` pré-compilado, `html.Html` seguro contra XSS (17 tags permitidas). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Números exatos, 166 moedas e faixas** | Formatação `decimal.Decimal` de 96 bits (agrupamento ocidental `3,3` e indiano `3,2`), 5 sistemas numéricos (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` zero-alloc e `parse_decimal`, todas as 166 moedas ativas ISO 4217 + 255 regiões padrão, estilos `Standard`/`Accounting`, faixas localizadas e `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Unidades, durações, datas e esqueletos** | `MeasureUnit` CLDR de 8 domínios (48 unidades + composto `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), bytes SI/IEC, datas `std.time` com `CalendarForm`, `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` etc.), faixas de data/hora, `DatePart`/`ListPart`, `RelativeStyle.Auto`, listas CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Ordenação, NFC, caixa e segmentação** | `Collator` UCA 17.0.0 / CLDR 48.2 em Blood puro (4 níveis, adaptações por idioma, ordenação numérica, `sort_key_into`, `contains`, fast path SIMD `std.simd.u8x16`), Unicode 18.0.0 NFC apoiado em `std.text` (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, fast path zero-alloc ASCII/`< U+0300`, `900.3 ns`, 100% `NormalizationTest.txt`), `to_upper`/`to_lower`/`to_title` sensíveis ao locale (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), e `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` UAX #29 zero-copy com supressões CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS e Audit v2** | Efeito puro `service i18n.Localizer` com parâmetros padrão (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + orçamento `capacity_bytes`, `CompiledCatalog`, `Translator` zero-clone, leitores/exportadores ARB / XLIFF 2.0 imune a XXE / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) e `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON e SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Geração em compilação `i18n.gen`** | Gerador de código Blood tipado em Blood puro (`caps: []`) (`generate_from_catalog`, `generate_from_sources`) emitindo funções infalíveis limpas para `lexicon: true` com chaves/tipos verificados na compilação e detecção de chaves mortas via `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Pacotes complementares (`pkg/i18n_*`)

| Pacote | Caminho e `caps` | Recursos |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` com `Disambiguation` para lacunas/dobras DST), carregamento TZif `load_zone` / `load_zone_from_dir`, nomes de fuso localizados (`ZoneNameStyle`) e MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (prefixo URL com proteção anti-open-redirect `//` e `/\`, cookie, `Accept-Language`), mesclagem de `Content-Language` e `Vary`, tags `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` e `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, zero C/FFI) | `MessagePart` para `ui.tokens.RichDoc` (`RichStylePalette`), espelhamento RTL em `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), alertas `ui.Alert` localizados endurecidos (`localized_alert`, `localizer_alert`), `safe_link_href` e `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Renderização ANSI SGR + OSC 8 endurecida (`parts_to_ansi`), sanitização `std.text.escape_term_hazards` (`sanitize_terminal_text`), `sanitize_link_url` rigoroso e helpers RTL para `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Exemplos executáveis

Cada exemplo é código Blood `0.0.28` independente verificado em workspace isolado por `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Exemplo | O que demonstra |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator` com escopo, catálogo JSON, mensagens localizadas, centavos `.EUR`, tamanhos em bytes e checagem RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + `.match` multisseletor, spans `MessagePart` `{#bold}` / `{#link}` e remoção XSS de URLs `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Agrupamento indiano `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, relativo `yesterday`, data civil e `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | `Catalog.from_json` aninhado + `CatalogAudit` detectando `MissingPluralBranch` em polonês vs catálogo limpo de 4 formas. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` com `Localizer.Catalog`, parâmetros padrão de `service` Blood `0.0.28`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` e `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `:acme:badge` personalizado via `FunctionRegistry` e isolamento `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | `MeasureUnit` CLDR (`Per` e plurais), `DurationFormat`, faixas moeda/data, `DateSkeleton`, `Collator` (`sv`, numérico, `contains`), caixa `tr`/`el`/`nl`/`de`, `WordSegmenter` e `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Negociação `i18n.http` (prefixo URL + cookie + `Accept-Language`), `Content-Language` / `Vary`, tags HTML `hreflang` e `Localizer` por requisição no `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` do `i18n.time` carregando TZif via `MemFs`, resolução civil de salto DST, nomes de fuso, cidades exemplares e MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Fluxo ponta a ponta `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` com `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + espelhamento RTL em `ui.View` + `ui.Alert` localizado endurecido + links interativos) e `i18n.tui` (ANSI SGR/OSC 8 endurecido + `tui.TestApp` + sanitização de terminal). |

---

<a id="benchmarks"></a>
## Desempenho medido

Medido em Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, pico RSS `2.5-3.1 MiB`):

| Benchmark | Carga de trabalho | Mediana (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Fast path ASCII SIMD `u8x16` do `Collator.compare` (0 alocações) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | Plurais de 6 formas em árabe, esloveno e lituano (0 alocações) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Plurais cardinais em polonês, russo e francês (0 alocações) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` em `"1.234.567,89"` em `de-DE` (0 alocações) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alocações) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` com agrupamento indiano `3,2` (0 alocações) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + faixa + moeda + mês | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Normalização de dígitos árabes (`ar-SA`) + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alocações) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Plural ICU1 pré-compilado + HTML `*_into` seguro XSS (0 alocações) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` zero-clone + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | Canonicalização de 3 tags BCP 47 (subtags `Copy`) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` para `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` estilos `Short` + `Digital` (0 alocações) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` pré-compilado + `<bdi>` automático em `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` unidades simples + compostas `Per` (0 alocações) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 pré-compilado `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Faixas localizadas `*_range_into` moeda, data e unidade (0 alocações) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Plural ICU1 interpretado + `html.Html` seguro XSS | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` com 5 entradas em 15 locales | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Parse de JSON aninhado e achatamento em `SecureMap` | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | `normalize_nfc_into` Unicode 18.0.0 via `std.text` UAX #15 (0 alocações) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | Parse de catálogo ARB + extração de metadados `@key` | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | MF2 interpretado `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | `Collator.sort_key_into` UCA/CLDR (NFD + adaptação, 0 alocações) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | `WordSegmenter` UAX #29 + `SentenceSegmenter` CLDR zero-copy | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | Parse de catálogos XLIFF 2.0 + Gettext `.po` | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Análise e geração `i18n.gen` ponta a ponta de ARB/XLIFF/PO | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Usado em produção

O [**Tiny Blood**](https://tinyblood.com/) executa o `blood-i18n` em produção para sustentar um estúdio de compressão de imagens e CLI sem armazenamento e focado em privacidade em **15 idiomas** e **180 rotas HTML renderizadas no servidor**, lidando com negociação HTTP `Accept-Language`, erros de API localizados, dicionários de cliente, plurais CLDR e formatação de bytes, números e moedas a partir de uma única base de código em Blood puro.

---

<a id="compatibility"></a>
## Compatibilidade e verificação

- **Toolchain e alvos:** Feito para Blood `0.0.28`; verificado nativamente no macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM e com verificação mecânica de 0 imports em `wasm32-unknown-unknown` (`73,188` B macOS / `75,669` B Ubuntu CI núcleo mínimo vs `90,000` B; `333,313` B macOS / `342,277` B Ubuntu CI sonda completa vs `360,000` B via `./scripts/verify-wasm.sh`).
- **Conformidade com padrões:** Verificado offline mecanicamente nas suítes oficiais Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100.0%**, `0` exclusões), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** em `blood test`, `20,171/20,171` completa), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinais, **1,174/1,174** ordinais, **441/441** faixas plurais, **166/166** moedas ISO 4217, **37/37** símbolos numéricos base, **452/452** `likelySubtags` base), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) e CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted em `blood test`, `434,107/434,107` completo); veja [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Segurança e limites anti-DoS:** Impõe limites estritos de bytes, profundidade, ramificações, declarações, chaves, TMS/codegen, `MAX_DATA_BLOB_BYTES` e `capacity_bytes` de `std.SecureMap` com aritmética segura contra overflow (`a > limit || b > limit - a`), parser XLIFF 2.0 imune a XXE e controles endurecidos nos pacotes complementares (incluindo `localized_alert`/`localizer_alert` seguros para `ui.Window.show_alert`); validado em **35/35** fuzzers VM de 10 s (`837,930` casos, `0` traps), `229/229` testes dev, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` guardas `@budget(max_heap_allocs: 0)`, `752/752` itens `pub` + `708/708` campos/variantes/ops (`scripts/arch_docs.py`) e `35/35` testes de sensores; veja [SECURITY.md](../../SECURITY.md).
- **Documentação e suíte de verificação:** Leia [docs/GUIDE.md](../GUIDE.md) e [docs/ARCHITECTURE.md](../ARCHITECTURE.md), ou reproduza localmente:

```sh
./scripts/gate.sh                      # Gate de 8 estágios: harness, arquitetura, sensores, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 exemplos + BDAT core/full/subset E2E, codegen, dual wasm32 0 imports
blood test --fuzz 10s --tag fuzz       # Fuzzing VM guiado por cobertura em 35 alvos
blood test --asan --skip-tag fuzz      # Suíte nativa AddressSanitizer (194/194)
blood test --ubsan --skip-tag fuzz     # Suíte nativa UndefinedBehaviorSanitizer (194/194)
blood bench --samples 10               # Microbenchmarks estatísticos (-O3, 31 benchmarks)
```

---

<a id="roadmap"></a>
## Estabilidade e roadmap (`v1.3.1`)

`blood-i18n` `v1.3.1` adiciona validação endurecida de hosts URL em `scripts/markdown_links.py` (`35/35` testes de sensores, resolvendo CodeQL CWE-20) sobre o suporte completo ao **Blood `0.0.28`** (100% retrocompatível SemVer com `v1.0.0`--`v1.3.0`): parâmetros padrão nas operações de `service` (`Localizer`, `localizer_*`, `Translator` e `DataProvider`), construtores puros `caps: []` de `ui.Alert` localizado endurecido em `i18n.ui`, e consolidação total de Unicode 18.0.0 UAX #15 sobre `std.text` (`-30,069` B de tabelas duplicadas, `normalize_nfc_into` **3.34x** mais rápido em `900.3 ns`, WASM 0 imports reduzido para **`73,188` B** macOS / **`75,669` B** Linux núcleo mínimo e **`333,313` B** macOS / **`342,277` B** Linux completo [`17,723` B de folga no Linux]), com **461/461 (100.0%, `0` exclusões)** no MF2 WG, publicação automática determinística de `.bdat` + `SHA256SUMS.txt` no GitHub Releases, `752/752` itens `pub` + `708/708` campos/variantes/ops (`scripts/arch_docs.py`), `0` achados `lexicon: true` e `--dead`, `35/35` alvos de fuzzing e 4 pontes complementares endurecidas (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) mantendo `pkg/i18n` estritamente `caps: []`.

> [!NOTE]
> **Compromisso de estabilidade SemVer `1.0.0`:** As APIs públicas de `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` e `i18n.tui` seguem [Semantic Versioning](https://semver.org/) em toda a série `1.x`, enquanto os pins de toolchain acompanham o Blood `0.0.x`. Veja a direção pós-`1.0` em [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contribuição e licença

Contribuições são bem-vindas. Leia [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) e [CHANGELOG.md](../../CHANGELOG.md) antes de abrir um pull request.

Se o `blood-i18n` ajudar seu projeto em Blood, considere dar uma estrela no repositório ou [patrocinar o desenvolvimento no GitHub](https://github.com/sponsors/FernandoX7).

Licenciado sob a [Licença MIT](../../LICENSE).
