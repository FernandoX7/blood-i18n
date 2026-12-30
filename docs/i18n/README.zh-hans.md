<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n 标志" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>面向原生平台与 WebAssembly 的纯 Blood 国际化与 Unicode MessageFormat 2.0 库</b><br>
  <i>零 FFI · 零 <code>std.Unsafe</code> · <code>caps: []</code> · 96 位精确 Decimal · CLDR v48 · UCA 排序 · MF2 WG 461/461 (100%) · SIMD 排序 10.22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · 零 FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 导入"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT 许可证"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood 扫描"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 与 MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="96 位精确 Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="已通过标准一致性验证"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="生产应用 · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">快速开始</a> ·
  <a href="#features">核心特性</a> ·
  <a href="../GUIDE.md">开发指南</a> ·
  <a href="../ARCHITECTURE.md">架构设计</a> ·
  <a href="#examples">运行示例</a> ·
  <a href="#benchmarks">性能基准</a> ·
  <a href="../CONFORMANCE.md">标准一致性</a> ·
  <a href="#used-in-production">生产实践</a> ·
  <a href="#compatibility">兼容性</a> ·
  <a href="#roadmap">路线图</a> ·
  <a href="#license">许可证</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <b>简体中文</b> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>纯 Blood 0.0.26 · 零 <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM 导入</b><br><sub><code>338,190</code> B 完整 · <code>76,261</code> B 核心</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 复数 · 166 货币 · 48 单位</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/大小写/分词/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code>（<code>namespace i18n</code>）是专为 Blood <code>0.0.26</code> 打造的独立国际化工作区。核心包 <code>pkg/i18n</code> 在有界且防 HashDoS 的 <code>caps: []</code> 包中集成了内联 <code>Copy</code> BCP 47 语言标签、Unicode 18.0.0 双向文本检测与隔离、SHA-256 锁定离线 CLDR v48 数据与可插拔 <code>service i18n.DataProvider</code>、通用 <code>MeasureUnit</code> / <code>DurationFormat</code> / 范围 / <code>DateSkeleton</code> / <code>*_to_parts</code>、带 SIMD ASCII 加速的纯 Blood UCA/CLDR <code>Collator</code>、区域敏感大小写转换、零拷贝 UAX #29 词句分词器、完整 Unicode MessageFormat 2.0（LDML 第 9 部分）与自定义 <code>service i18n.Mf2Functions</code>、预编译 <code>CompiledCatalog</code>、纯代数效应 <code>service i18n.Localizer</code>、伪本地化、防 XSS HTML 渲染、ARB/XLIFF 2.0/PO TMS 互操作以及编译期类型安全代码生成 <code>i18n.gen</code>，并配套 4 个可选生态伴随包（<code>i18n.time</code>、<code>i18n.http</code>、<code>i18n.ui</code>、<code>i18n.tui</code>）。</sub></p>

---

<a id="quick-start"></a>
## 30 秒快速上手

在 `package.blood` 中添加 `blood-i18n`，并通过 `blood pkg lock` 锁定依赖：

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

可选的第一方伴随包位于同一工作区的 `pkg/i18n_*` 下。通过 `.Git` 引入 `i18n.time`、`i18n.http`、`i18n.ui` 或 `i18n.tui` 的下游消费者需在根 `grants:` 中授权伴随及传递能力与 FFI 边界（`i18n.time` -> `time`，`i18n.http` -> `http`/`schedule`/`tls`/`tls.io`，`i18n.ui` -> `ui`，`i18n.tui` -> `tui`/`terminal`），而核心 `i18n` 无需任何 `caps` 和 `grants`：

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

一次性编译 `Catalog` 并通过 `Localizer.Catalog` 注入 `service i18n.Localizer`（或通过 `Translator.from_compiled` 零拷贝借用），即可零克隆格式化带自动 `<bdi>` 隔离的 MF2 富文本 HTML、精确货币、字节单位以及检查 RTL 书写方向：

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
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE 为 false，ar-SA / he 为 true
}
```

---

<a id="features"></a>
## 核心功能

| 领域 | 能力说明 | 模块 |
|---|---|---|
| **CLDR v48 数据与 `DataProvider`** | 离线 SHA-256 锁定 CLDR `48.2.3` 数据表（轻量核心 `BakedProvider` + 零拷贝 16 段 `.bdat` v1 数据包 `BlobProvider.from_bytes`）以及纯 `service i18n.DataProvider`（`caps: []`）。 | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47、RTL 与 BiDi** | 内联 `Copy` 子标签（`Language`、`Script`、`Region`）、规范 `-u-` 扩展（`ca`、`co`、`hc`、`kb`、`kf`、`kn`、`ms`、`nu`）、`NonEmptyVec` 回退链、CLDR 潜在子标签与别名、37 种 RTL 文字以及零分配 Unicode 18.0.0 `TextDirection.detect`。 | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP 与 POSIX 协商** | 有界 RFC 9110 `Accept-Language` 解析器（精确千分比 `q` 权重与 `;q=0` 排除）、RFC 4647 查找与过滤、`LC_ALL` / `LC_MESSAGES` / `LANG` 检测。 | `locale/negotiate.blood`, `i18n.blood` |
| **6 形式 CLDR 复数与范围** | 基于 `PluralOperands`（`i`, `v`, `w`, `f`, `t`, `c`）覆盖 224 种基数、108 种序数及 91 种复数范围规则的 `Zero`、`One`、`Two`、`Few`、`Many`、`Other`。 | `plural.blood`, `plural_operands.blood` |
| **完整 MF2、编译 IR 与 `<bdi>` HTML** | LDML 第 9 部分 `.input`/`.local`/`.match`、`:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`、自定义 `:ns:func`（`FunctionRegistry` 与 `service Mf2Functions`）、`@attr`、诊断 `FormatResult`、自动 `FSI`..`PDI` 与 `<bdi>` 隔离、预编译 `CompiledMessage`、防 XSS `html.Html`（17 个允许标签）。 | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **精确数字、166 种货币与范围** | 96 位 `decimal.Decimal` 格式化（西方 `3,3` 与印度 `3,2` 分组）、5 种数字系统（`latn`, `arab`, `arabext`, `deva`, `beng`）、零分配 `*_into` 与 `parse_decimal`、全部 166 种现行 ISO 4217 货币 + 255 个地区默认值、`Standard`/`Accounting` 样式、本地化数字/货币/百分比/单位范围与 `format_*_to_parts`（`NumberPart`）。 | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **单位、时长、日期、骨架与名称** | 8 大领域 CLDR `MeasureUnit`（48 种单位 + 复合 `Per`、`Short`/`Narrow`/`Long`）、`DurationFormat`（`Long`/`Short`/`Narrow`/`Digital`）、SI/IEC 字节、带 `CalendarForm` 的 `std.time` 日期、CLDR `DateSkeleton`（`yMMMd`、`MMMEd`、`yQQQ`、`jm` 等）、日期/时间范围、`DatePart`/`ListPart`、`RelativeStyle.Auto`、CLDR 列表、`Intl.DisplayNames`。 | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **排序规则、大小写与分词** | 纯 Blood UCA 17.0.0 / CLDR 48.2 `Collator`（4 级强度、多语种裁剪、数字自然排序、`sort_key_into`、`contains`、`std.simd.u8x16` ASCII 快速路径）、区域敏感 `to_upper`/`to_lower`/`to_title`（`tr`/`az`、`de`、`el`、`nl`、`lt`；120/120 `SpecialCasing.txt`），以及零拷贝 UAX #29 `WordSegmenter`（`is_word_like`）与带 CLDR 抑制规则的 `SentenceSegmenter`。 | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`、`Catalog`、TMS 与 Audit v2** | 纯 `service i18n.Localizer`（`Catalog`、`CatalogWithProviders`、`CatalogWithFunctions`、`Static`、`StaticWithData`、`Keys`、`Pseudo` `en-XA`/`ar-XB`）、`std.SecureMap` + `capacity_bytes` 预算、`CompiledCatalog`、零克隆 `Translator`、ARB / 防 XXE XLIFF 2.0 / Gettext `.po` 加载与导出（`KeyMetadata`、`PlaceholderType`），以及 `CatalogAudit` v2（`MarkupMismatch`、`DisallowedHtmlTag`、`TerminalHazard`、`ExcessiveExpansion`、`PlaceholderTypeMismatch`、JSON 与 SARIF `2.1.0`）。 | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **编译期 `i18n.gen` 代码生成** | 纯 Blood（`caps: []`）类型安全消息代码生成器（`generate_from_catalog`、`generate_from_sources`），生成符合 `lexicon: true` 的无错函数，并在编译期校验键名/参数类型，支持 `blood lint --dead` 死键检测。 | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### 伴随包（`pkg/i18n_*`）

| 包名 | 路径与 `caps` | 能力说明 |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/`（`[.Fs]`） | `ZonedDateTime`（`from_timestamp`、带 `Disambiguation` 间隙/折叠规则的 `from_civil`）、`load_zone` / `load_zone_from_dir` TZif 加载、本地化时区名称（`ZoneNameStyle`）与 MF2 `:time:zoned`（`layer ZonedFunctions`）。 |
| **`i18n.http`** | `pkg/i18n_http/`（`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`） | `NegotiateOptions`（带 `//` 开放重定向防护的 URL 前缀、Cookie、`Accept-Language`）、`Content-Language` 与 `Vary` 合并、`HreflangLink` 标签、`with_request_translator` / `with_static_translator` / `handle_localized`（传入 `RequestLocale` + `i18n.Translator`）以及 `layer LocalizedHeadersApp`（也可在路由处理中直接使用 `provide { i18n.Localizer.Catalog(...) }`）。 |
| **`i18n.ui`** | `pkg/i18n_ui/`（`[]`，零 C/FFI） | `MessagePart` 转 `ui.tokens.RichDoc`（`RichStylePalette`）、`ui.View` RTL 布局镜像（`mirror_insets`、`mirror_justify`、`apply_locale_a11y`）、`safe_link_href` 与 `render_parts_interactive`。 |
| **`i18n.tui`** | `pkg/i18n_tui/`（`[.Env]`） | 加固的 ANSI SGR + OSC 8 渲染（`parts_to_ansi`）、`std.text.escape_term_hazards` 清洗（`sanitize_terminal_text`）、严格 `sanitize_link_url` 与 `tui.View` RTL 辅助（`RichTheme`、`rtl_box`、`render_parts`）。 |

---

<a id="examples"></a>
## 可运行示例

每个示例都是独立的 Blood `0.0.26` 代码，并通过 `./scripts/verify-examples.sh` 在隔离工作区中验证：

```sh
./scripts/verify-examples.sh
```

| 示例 | 演示内容 |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | 作用域 `Translator`、JSON 目录加载、本地化消息、`.EUR` 辅币单位、字节大小及 RTL 检测。 |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`、`negotiate_lookup`、`negotiate_filter`、`parse_posix_locale`、`detect_locale_from_vars`。 |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + 多选择器 `.match`、`{#bold}` / `{#link}` `MessagePart` 片段以及 `javascript:` URL 的 XSS 清理。 |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | 印度 `3,2` 数字分组、`parse_decimal`（`de-DE`）、`.Accounting` 格式 `USD`、相对时间 `yesterday`、公历日期与 `DisplayNames`。 |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | 嵌套 `Catalog.from_json` + `CatalogAudit` 捕获波兰语 `MissingPluralBranch` 对比通过审计的 4 形式目录。 |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` 搭配 `Localizer.Catalog`、`Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` 与 `Localizer.Keys`。 |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`、MF2 `:datetime` / `:unit` / `:list`、通过 `FunctionRegistry` 注册自定义 `:acme:badge` 以及自动 `<bdi>` 隔离。 |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit`（`Per` 与复数宽度）、`DurationFormat`、货币/日期范围、`DateSkeleton`、`Collator`（`sv`、数字排序、`contains`）、`tr`/`el`/`nl`/`de` 大小写转换、`WordSegmenter` 与 `SentenceSegmenter`。 |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` 请求协商（URL 前缀 + Cookie + `Accept-Language`）、`Content-Language` / `Vary`、`hreflang` HTML 标签以及 `http.Router` 中的按请求 `Localizer`。 |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` 通过 `MemFs` 加载 TZif 的 `ZonedDateTime`、夏令时间隙解析、本地化时区名、代表城市及 MF2 `:time:zoned`。 |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | 端到端 `i18n.gen` 编译期代码生成 + ARB / XLIFF 2.0 / Gettext `.po` TMS 工作流与 `strict_audit_options`。 |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui`（`RichDoc` + `ui.View` RTL 镜像 + 交互链接）与 `i18n.tui`（加固 ANSI SGR/OSC 8 + `tui.TestApp` + 终端危险序列清洗）。 |

---

<a id="benchmarks"></a>
## 实测性能

在 Apple Silicon 上测得（`blood bench --samples 10`，Blood `0.0.26`，`-O3`）：

| 基准测试 | 工作负载 | 中位数 (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII 快速路径（0 次分配） | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 阿拉伯语 + 斯洛文尼亚语 + 立陶宛语 6 形式复数（0 次分配） | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | 波兰语 + 俄语 + 法语基数复数（0 次分配） | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect`（0 次分配） | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 复数 + 范围 + 货币 + 月份 | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` 印度 `3,2` 分组（0 次分配） | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal`（0 次分配） | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | 在 `de-DE` 下对 `"1.234.567,89"` 执行 `parse_decimal`（0 次分配） | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | 东阿拉伯数字（`ar-SA`）归一化 + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | 预编译 ICU1 复数 + 防 XSS HTML `*_into`（0 次分配） | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | 零克隆 `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` 回退（`es-MX` 到 `es`）+ `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | 规范化 3 个 BCP 47 语言标签（`Copy` 子标签） | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Long` + `Digital` 样式（0 次分配） | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into`（`yMMMd`、`MMMEd`、`yQQQ`、`jm`） | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 预编译 MF2 `:datetime` + 自动 `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` 简单与复合 `Per` 单位（0 次分配） | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | 预编译 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | 本地化货币 + 日期 + 单位 `*_range_into`（0 次分配） | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | 区域敏感 `to_upper_into`/`to_lower_into`/`to_title_into`（`tr`/`el`/`nl`） | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | 解释执行 ICU1 复数 + 防 XSS `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 5 项 `Accept-Language` 匹配 15 种语言 | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | 嵌套 JSON 解析与 `SecureMap` 扁平化 | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | ARB 目录解析与 `@key` 元数据提取 | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | 解释执行 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into`（NFD + 裁剪，0 次分配） | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | 零拷贝 UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` 目录解析 | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into`（ASCII/QC + NFD + CCC + Hangul，0 次分配） | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | 端到端 `i18n.gen` ARB/XLIFF/PO 分析与代码生成 | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## 生产环境应用

[**Tiny Blood**](https://tinyblood.com/) 在生产环境中采用 `blood-i18n`，为其零存储、隐私优先的图像压缩工作台和 CLI 提供多语言支持，覆盖 **15 种语言**与 **180 条服务端渲染的本地化 HTML 路由**，在单一纯 Blood 代码库中统一处理 HTTP `Accept-Language` 协商、本地化 API 错误响应、客户端词典、CLDR 复数规则以及字节/数字/货币格式化。

---

<a id="compatibility"></a>
## 兼容性与验证

- **工具链与目标平台：** 专为 Blood `0.0.26` 构建；已在原生 macOS（Apple Silicon）、Linux（`x86_64` / `aarch64`）、Blood VM 上通过验证，并通过机械校验确保 `wasm32-unknown-unknown` 零导入（`338,190` (`76,261` core) B / `360,000` B 预算，见 `./scripts/verify-wasm.sh`）。
- **标准一致性：** 已离线机械验证官方 Unicode MF2 WG 测试套件（`LDML48.2`，**461/461** = **100.0%**，`0` 项排除；Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`）、Unicode CLDR v48（`48.2.3` / `release-48-2`：**6,153/6,153** 基数、**1,174/1,174** 序数、**441/441** 复数范围、**166/166** ISO 4217 货币、**37/37** 核心数字符号、**452/452** 核心 `likelySubtags`）、Unicode 18.0.0（`120/120` `SpecialCasing.txt`、`1,944/1,944` `WordBreakTest.txt`、`512/512` `SentenceBreakTest.txt`）与 CLDR 48.2 / UCA 17.0.0 `CollationTest`（`blood test` 分层样本 `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted，上游全量 `434,107/434,107`）；详见 [docs/CONFORMANCE.md](../CONFORMANCE.md)。
- **安全性与 DoS 防护边界：** 使用防溢出算术（`a > limit || b > limit - a`）强制限制输入字节数、嵌套深度、分支数、声明数、目录键数量、TMS/代码生成上限、`MAX_DATA_BLOB_BYTES` 以及 `std.SecureMap` `capacity_bytes`，并具备防 XXE XLIFF 2.0 解析与伴随包安全防护；详见 [SECURITY.md](../../SECURITY.md)。
- **验证套件：**

```sh
./scripts/gate.sh                      # 规则检查、架构、传感器、cldrgen+conformancegen --check、check、lint --dead + lexicon、test、guard、12 个示例、codegen、0 导入 wasm32
blood test --fuzz 10s --tag fuzz       # 针对 34 个模糊测试目标的覆盖率引导 VM 模糊测试
blood test --asan --skip-tag fuzz      # 原生 AddressSanitizer 测试套件
blood test --ubsan --skip-tag fuzz     # 原生 UndefinedBehaviorSanitizer 测试套件 (191/191)
blood bench --samples 10               # 统计微基准测试 (-O3)
```

---

<a id="roadmap"></a>
## 稳定性与路线图 (`v1.2.0`)

`blood-i18n` `v1.2.0` 达到 **Blood 官方一等标准包 `pkg/i18n` 品质**：冻结 SemVer `1.0` 公共 API 并附带 `ensures` 契约、100% `///` 文档注释覆盖（`750/750` `blood map --docs`）、`lexicon: true` 与 `--dead` 零告警、SHA-256 固定的离线 CLDR v48 与 MF2 WG 标准一致性、`i18n.gen` 编译期类型安全代码生成、ARB/XLIFF 2.0/PO TMS 互操作，以及 4 个可选伴随包（`i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui`），同时保持核心 `pkg/i18n` 严格 `caps: []` 且 0 导入 WASM。

> [!NOTE]
> **SemVer `1.0.0` 稳定性承诺：** `i18n`、`i18n.gen`、`i18n.time`、`i18n.http`、`i18n.ui` 和 `i18n.tui` 的公共 API 在整个 `1.x` 系列中严格遵循 [Semantic Versioning](https://semver.org/)，工具链固定则随 Blood `0.0.x` 更新。`1.0` 之后的演进方向请参阅 [docs/ROADMAP.md](../ROADMAP.md)。

---

<a id="license"></a>
## 参与贡献与许可证

欢迎贡献代码。在提交 Pull Request 之前，请先阅读 [CONTRIBUTING.md](../../CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md)、[SECURITY.md](../../SECURITY.md)、[docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) 和 [CHANGELOG.md](../../CHANGELOG.md)。

如果 `blood-i18n` 帮助了你的 Blood 项目，欢迎为仓库点亮 Star 或在 [GitHub 上赞助开发](https://github.com/sponsors/FernandoX7)。

基于 [MIT 许可证](../../LICENSE) 开源。
