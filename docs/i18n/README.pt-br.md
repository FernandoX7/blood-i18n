<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Emblema do blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Internacionalização e Unicode MessageFormat 2.0 em Blood puro para nativo e WebAssembly</b><br>
  <i>Zero FFI · Zero <code>std.Unsafe</code> · <code>caps: []</code> · Decimal exato de 96 bits · CLDR v48 · MF2 WG 450/450 · Plurais 11,2 ns</i>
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
    <td align="center" width="25%"><b>0 imports WASM</b><br><sub><code>341,523</code> B / orçamento <code>360,000</code> B</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 cardinais · 108 ordinais · 166 moedas</sub></td>
    <td align="center" width="25%"><b>MF2 WG · 450/450</b><br><sub>LDML Parte 9 · BiDi automático &lt;bdi&gt;</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>) é uma biblioteca de internacionalização autocontida para Blood <code>0.0.26</code>. Ela reúne tags BCP 47 inline <code>Copy</code>, detecção e isolamento BiDi Unicode 18.0.0, dados CLDR v48 offline fixados por SHA-256 com <code>service i18n.DataProvider</code> plugável, Unicode MessageFormat 2.0 completo (LDML Parte 9) com <code>service i18n.Mf2Functions</code>, <code>CompiledCatalog</code> pré-compilado, o efeito algébrico puro <code>service i18n.Localizer</code>, pseudolocalização e renderização HTML segura contra XSS dentro de um pacote <code>caps: []</code> limitado e protegido contra HashDoS.</sub></p>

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
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.4.1" }
        }
    ]
}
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
| **Dados CLDR v48 e `DataProvider`** | Tabelas CLDR `48.2.3` offline fixadas por SHA-256 (núcleo enxuto `BakedProvider` + pacotes binários `.bdat` v1 zero-copy `BlobProvider.from_bytes`) e efeito puro `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob.blood`, `data/cldr_*.blood` |
| **BCP 47, RTL e BiDi** | Subtags inline `Copy` (`Language`, `Script`, `Region`), extensões `-u-` canônicas (`ca`, `co`, `hc`, `ms`, `nu`), cadeias de fallback `NonEmptyVec`, subtags prováveis e aliases CLDR, RTL para 37 escritas, `TextDirection.detect` Unicode 18.0.0 com zero alocação. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Negociação HTTP e POSIX** | Analisador limitado de `Accept-Language` segundo RFC 9110 (`q` em milésimos exatos, exclusões `;q=0`), Lookup e Filtering segundo RFC 4647, detecção de `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **Plurais CLDR de 6 formas e intervalos** | Regras exatas cardinais (224 idiomas), ordinais (108 idiomas) e de intervalos plurais (91 idiomas) em `Zero`, `One`, `Two`, `Few`, `Many`, `Other` sobre `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **MF2 completo, IR compilado e `<bdi>` HTML** | LDML Parte 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, `:ns:func` personalizadas (`FunctionRegistry` e `service Mf2Functions`), `@attr`, `FormatResult` diagnóstico, isolamento `FSI`..`PDI` e `<bdi>`, `CompiledMessage` pré-compilado, `html.Html` seguro contra XSS (17 tags permitidas). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Números exatos e 166 moedas** | Formatação `decimal.Decimal` de 96 bits (agrupamento ocidental `3,3` e indiano `3,2`), 5 sistemas numéricos (`latn`, `arab`, `arabext`, `deva`, `beng`), `*_into` zero-alocação e `parse_decimal`, todas as 166 moedas ativas ISO 4217 + 255 regiões padrão, estilos `Standard` e `Accounting`. | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Unidades, datas, listas e nomes** | Bytes SI/IEC, `MP`, `px`, `ms`, `dB`, datas civis `std.time` com `CalendarForm` (`Format` vs `Standalone`), `RelativeStyle.Auto`, listas CLDR, `Intl.DisplayNames` (`language`, `script`, `region`, `currency`). | `units.blood`, `datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`, `Catalog` e Audit v2** | Efeito puro `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + orçamento `capacity_bytes`, `CompiledCatalog`, `Translator` sem clonagem e `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, JSON e SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## Desempenho medido

Medido em Apple Silicon (`blood bench --samples 5`, Blood `0.0.26`, `-O3`):

| Benchmark | Carga de trabalho | Mediana (ns/iter) | p95 (ns/iter) | RSS de pico |
|---|---|---:|---:|---:|
| `i18n.bench_plural_arabic_slovenian` | Plurais de 6 formas em árabe + esloveno + lituano (0 alocações) | `11.23` | `11.31` | `2.4 MiB` |
| `i18n.bench_plural_cardinal` | Plurais cardinais em polonês + russo + francês (0 alocações) | `11.39` | `11.40` | `2.4 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` plural + intervalo + moeda + mês | `28.54` | `29.67` | `2.5 MiB` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 alocações) | `29.56` | `29.63` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` agrupamento indiano `3,2` (0 alocações) | `32.32` | `33.58` | `2.4 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 alocações) | `37.15` | `38.16` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` em `"1.234.567,89"` em `de-DE` (0 alocações) | `38.43` | `38.85` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | Normalização de dígitos árabes (`ar-SA`) + `parse_decimal` | `43.62` | `45.36` | `2.4 MiB` |
| `i18n.bench_compiled_message_plural_html` | Plural ICU1 pré-compilado + HTML `*_into` seguro contra XSS (0 alocações) | `67.24` | `67.90` | `2.6 MiB` |
| `i18n.bench_locale_parse` | Canonicalização de 3 tags BCP 47 (subtags `Copy`) | `72.75` | `73.37` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | `Translator.from_compiled` sem clonagem + `html_into` | `87.75` | `88.06` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | MF2 `:datetime` pré-compilado + `<bdi>` automático em `html_into` | `136.3` | `137.5` | `2.7 MiB` |
| `i18n.bench_compiled_catalog_format_into` | Fallback `CompiledCatalog` (`es-MX` para `es`) + `html_into` | `142.0` | `142.3` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | MF2 pré-compilado `.input` + `.match` + `{#bold}` + `:bytes` | `146.7` | `149.8` | `2.7 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `148.2` | `148.7` | `2.7 MiB` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` com 5 entradas entre 15 idiomas | `289.1` | `295.1` | `2.5 MiB` |
| `i18n.bench_format_message_plural_html` | Plural ICU1 interpretado + `html.Html` seguro contra XSS | `321.8` | `327.8` | `2.6 MiB` |
| `i18n.bench_catalog_from_json` | Parsing JSON aninhado e achatamento em `SecureMap` | `529.7` | `603.6` | `2.5 MiB` |
| `i18n.bench_mf2_match_markup` | MF2 interpretado `.input` + `.match` + `{#bold}` + `:bytes` | `1,164.9` | `1,166.4` | `2.7 MiB` |

---

<a id="used-in-production"></a>
## Em produção

O [**Tiny Blood**](https://tinyblood.com/) executa o `blood-i18n` em produção para alimentar um estúdio de compressão de imagens e uma CLI sem armazenamento e com foco em privacidade em **15 idiomas** e **180 rotas HTML renderizadas no servidor**, tratando negociação HTTP `Accept-Language`, respostas de erro da API localizadas, dicionários de cliente, plurais CLDR e formatação de bytes, números e moedas a partir de uma única base de código em Blood puro.

---

<a id="compatibility"></a>
## Compatibilidade e verificação

- **Toolchain e alvos:** Construído para Blood `0.0.26`; verificado nativamente no macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), na VM do Blood e verificado mecanicamente com 0 imports para `wasm32-unknown-unknown` (`341,523` B / orçamento de `360,000` B via `./scripts/verify-wasm.sh`).
- **Conformidade com padrões:** Verificado mecanicamente offline nas suítes oficiais Unicode MF2 WG (`LDML48.2`, **450/450** testes não-NFC aprovados; 11 casos NFC documentados) e Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** cardinais, **1,174/1,174** ordinais, **441/441** intervalos plurais, **166/166** moedas ISO 4217, **37/37** símbolos numéricos principais, **452/452** `likelySubtags` principais); consulte [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Segurança e limites contra DoS:** Impõe limites estritos de bytes de entrada, profundidade de aninhamento, ramificações, declarações, chaves de catálogo, `MAX_DATA_BLOB_BYTES` e `capacity_bytes` de `std.SecureMap` com aritmética protegida contra overflow (`a > limit || b > limit - a`); consulte [SECURITY.md](../../SECURITY.md).
- **Suíte de verificação:**

```sh
./scripts/gate.sh                      # Harness, arquitetura, sensores, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 7 exemplos, wasm32 0 imports
blood test --fuzz 10s --tag fuzz       # Fuzzing em VM guiado por cobertura em 16 alvos
blood test --asan --skip-tag fuzz      # Suíte nativa com AddressSanitizer
blood bench --samples 5                # Microbenchmarks estatísticos (-O3)
```

---

<a id="roadmap"></a>
## Roteiro e status pré-1.0

`blood-i18n` está sendo evoluído ativamente para atingir **qualidade oficial de primeira classe (`pkg/i18n`) do Blood** (`v1.0.0`): partindo do pipeline offline CLDR v48, `service i18n.DataProvider`, conformidade completa Unicode MF2 e isolamento BiDi automático da `v0.4.0`, os próximos lançamentos trarão formatação universal CLDR `MeasureUnit` e intervalos, ordenação Unicode UCA (`Collator`), geração de código com segurança de tipos em tempo de compilação (`i18n.gen`) e pontes para o ecossistema (`i18n.http`, `i18n.time`, `i18n.ui`, `i18n.tui`).

> [!NOTE]
> Tanto Blood (`0.0.x`) quanto `blood-i18n` (`0.x`) são pré-1.0 e evoluem rapidamente. As próximas versões menores podem incluir mudanças incompatíveis de API no caminho até a `v1.0.0`. Acompanhe os próximos marcos e objetivos de arquitetura em [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Contribuições e licença

Contribuições são bem-vindas. Leia [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) e [CHANGELOG.md](../../CHANGELOG.md) antes de abrir um pull request.

Se o `blood-i18n` ajudar seu projeto em Blood, considere dar uma estrela no repositório ou [patrocinar o desenvolvimento no GitHub](https://github.com/sponsors/FernandoX7).

Licenciado sob a [Licença MIT](../../LICENSE).
