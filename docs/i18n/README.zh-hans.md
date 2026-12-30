<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n 徽标" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>面向原生平台与零导入 WebAssembly 的纯 Blood 国际化与 Unicode MessageFormat 2.0 库</b><br>
  <i>零 FFI · 零 <code>std.Unsafe</code> · <code>caps: []</code> · 精确 96 位 Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · 10.97 ns SIMD 排序器</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · 零 FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 导入"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT 许可证"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood 扫描"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 与 MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="精确 96 位 Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="生产环境 · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">为何选择 blood-i18n</a> ·
  <a href="#quick-start">快速开始</a> ·
  <a href="#features">功能特性</a> ·
  <a href="../GUIDE.md">指南</a> ·
  <a href="../ARCHITECTURE.md">架构</a> ·
  <a href="#examples">示例</a> ·
  <a href="#benchmarks">性能基准</a> ·
  <a href="../CONFORMANCE.md">标准一致性</a> ·
  <a href="#used-in-production">生产案例</a> ·
  <a href="#compatibility">兼容性</a> ·
  <a href="#roadmap">稳定性</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>纯 Blood 0.0.28 · 零 <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM 导入</b><br><sub><code>73 KB</code> 核心 (<code>73,188</code> B) · <code>333 KB</code> 完整</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 复数规则 · 166 货币 · 48 单位</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/大小写/分词/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>面向 Blood <code>0.0.28</code> 的自包含、生产验证国际化工作区：纯 <code>caps: []</code> 核心库 <code>pkg/i18n</code>（BCP 47、CLDR v48、精确 <code>Decimal</code>、UCA/CLDR <code>Collator</code>、Unicode 18.0.0 NFC/BiDi/大小写/UAX #29、完整 MF2、代数效应、防 XSS HTML、TMS 互操作与 <code>i18n.gen</code> 类型安全代码生成）配合 4 个能力隔离的官方生态桥接包（<code>i18n.time</code>、<code>i18n.http</code>、<code>i18n.ui</code>、<code>i18n.tui</code>）。</sub></p>

---

<a id="why-blood-i18n"></a>
## 为什么选择 `blood-i18n`？

| 核心优势 | 已验证工程数据 |
|---|---|
| **纯 Blood `caps: []` 与零导入 WASM** | 无需数 MB 的 C++ ICU4C 绑定，零 FFI，零 `std.Unsafe`。经 LTO 裁剪后，最小核心仅 **`73,188` B**（macOS）/ **`75,669` B**（Ubuntu CI，预算 `<= 90 KB`），完整交互探针仅 **`333,313` B**（macOS）/ **`342,277` B**（Ubuntu CI，预算 `<= 360 KB`），均为 **`0` 宿主导入**。 |
| **精确 96 位 `Decimal` 运算** | 所有数字、百分比、计量单位和 ISO 4217 货币（全部 **166** 种现行货币，0/2/3/4 位小数）均基于精确 `decimal.Decimal` 与 `std.i64.unsigned_abs`，彻底杜绝 IEEE-754 浮点误差。 |
| **Blood 原生代数效应** | 将业务逻辑（支持 Blood `0.0.28` `service` 默认参数的 `needs { i18n.Localizer }`）与数据源（`DataProvider.Baked` / 零拷贝 `DataProvider.Blob`）、自定义 `:ns:func`（`service Mf2Functions`）及 QA 伪本地化（`Localizer.Pseudo(.EnXa \| .ArXb)`）彻底解耦，零词条目录克隆。 |
| **编译期类型安全与死键检测 (`i18n.gen`)** | 将 JSON、ARB、防 XXE 的 XLIFF 2.0 和 Gettext `.po` 编译为不可失败的 Blood 函数，由 `blood check` 在编译期拦截缺失键或参数类型错误，并由 `blood lint --dead` 自动检出未使用翻译键。 |
| **100.0% 官方 Unicode 标准一致性** | 官方 Unicode MF2 WG `LDML48.2` 测试套件 **461/461 (100.0%，`0` 排除)**、基于 `std.text` 的 Unicode 18.0.0 NFC **100.0%**（`blood test` 中 `1,452/1,452`，上游全量 `20,171/20,171`，`900.3 ns`）、CLDR v48 复数/货币、`SpecialCasing`、UAX #29 分词/分句及 UCA 17.0.0 `CollationTest`（`434,107/434,107`）全部 **100.0%** 通过。 |
| **低于 15 ns 的热路径与零分配写入** | **`10.97 ns`** SIMD ASCII 排序器、**`12.65-14.44 ns`** 6 形态/基数复数、**`27.56 ns`** 德语 `parse_decimal` 及 **`34.19-37.85 ns`** 印度数字、`DataProvider.Baked` 与 ISO 4217 货币格式化（`-O3`），由 **`29`** 个 `@budget(max_heap_allocs: 0)` 守卫机械验证。 |
| **开箱即用的 GitHub Release `.bdat` 数据包** | 默认内置精简核心表，或直接从 [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) 下载经 SHA-256 校验的 `cldr48-core.bdat`（`3.9 MiB`）与 `cldr48-full.bdat`（`5.9 MiB`，含 459 个数字区域与 7,788 条可能子标签）+ `SHA256SUMS.txt`，通过 `BlobProvider.from_bytes` 零拷贝挂载。 |
| **大规模生产环境验证** | 支撑 [**Tiny Blood**](https://tinyblood.com/) 在单一纯 Blood 代码库中运行 **15 种语言**与 **180 条服务端渲染本地化路由**。 |

---

<a id="quick-start"></a>
## 30 秒快速开始

在 `package.blood` 中添加 `blood-i18n`，并运行 `blood pkg lock` 锁定依赖：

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

可选的官方配套包位于同一工作区的 `pkg/i18n_*`。通过 `.Git` 引入 `i18n.time`、`i18n.http`、`i18n.ui` 或 `i18n.tui` 的下游项目需在根 `grants:` 中显式声明 `source: .Blood` 授权相应的传递能力与 FFI 边（`i18n.time` -> `time`、`i18n.http` -> `http`/`schedule`/`tls`/`tls.io`、`i18n.ui` -> `ui`、`i18n.tui` -> `tui`/`terminal`），而核心 `i18n` 无需任何 `caps` 或 `grants`：

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

一次性编译 `Catalog`，并通过 `Localizer.Catalog` 提供 `service i18n.Localizer`（或通过 `Translator.from_compiled` 借用），零克隆地结合 Blood `0.0.28` `service` 默认参数格式化带自动 `<bdi>` 隔离的 MF2 富文本 HTML、精确货币、字节单位和 RTL 检测：

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // 默认参数 CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE 为 false，ar-SA / he 为 true
}
```

需要全部 459 个 CLDR 数字区域与 7,788 条可能子标签？从 GitHub Releases 下载预构建的 `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt`，并通过 `BlobProvider.from_bytes` 零拷贝加载，详见 [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning)。

---

<a id="features"></a>
## 核心功能

| 领域 | 功能能力 | 模块 |
|---|---|---|
| **CLDR v48 数据与 `DataProvider`** | 离线 SHA-256 锁定 CLDR `48.2.3` 数据表（精简内置 `BakedProvider` + GitHub Releases 发布的零拷贝 16 段 `BlobProvider.from_bytes` `.bdat` v1 数据包）与纯 `service i18n.DataProvider`（`caps: []`）。 | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47、RTL 与 BiDi** | 内联 `Copy` 子标签（`Language`、`Script`、`Region`）、规范 `-u-` 扩展（`ca`、`co`、`hc`、`kb`、`kf`、`kn`、`ms`、`nu`）、`NonEmptyVec` 回退链、CLDR 可能子标签与别名、37 种 RTL 文字、零分配 Unicode 18.0.0 `TextDirection.detect`。 | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP 与 POSIX 语言协商** | 有界 RFC 9110 `Accept-Language` 解析器（精确千分位权重 `q`、`;q=0` 排除）、RFC 4647 Lookup 与 Filtering、`LC_ALL` / `LC_MESSAGES` / `LANG` 检测。 | `locale/negotiate.blood`, `i18n.blood` |
| **CLDR 6 形态复数与范围** | 基于 `PluralOperands`（`i`、`v`、`w`、`f`、`t`、`c`）的精确基数（224 语言）、序数（108 语言）与复数范围（91 语言）规则，覆盖 `Zero`、`One`、`Two`、`Few`、`Many`、`Other`。 | `plural.blood`, `plural_operands.blood` |
| **完整 MF2、预编译 IR 与 `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`、`:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`、自定义 `:ns:func`（`FunctionRegistry` 与 `service Mf2Functions`）、`@attr`、诊断模式 `FormatResult`、自动 `FSI`..`PDI` 与 `<bdi>` 隔离、预编译 `CompiledMessage`、防 XSS `html.Html`（17 个白名单标签）。 | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **精确数字、166 种货币与范围** | 96 位 `decimal.Decimal` 格式化（西方 `3,3` 与印度 `3,2` 分组）、5 套数字系统（`latn`、`arab`、`arabext`、`deva`、`beng`）、零分配 `*_into` 与 `parse_decimal`、全部 166 种现行 ISO 4217 货币 + 255 区域默认货币、`Standard`/`Accounting` 样式、本地化范围与 `format_*_to_parts`（`NumberPart`）。 | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **单位、时长、日期、骨架与名称** | 8 大领域 CLDR `MeasureUnit`（48 种单位 + 复合 `Per`，`Short`/`Narrow`/`Long`）、`DurationFormat`（`Long`/`Short`/`Narrow`/`Digital`）、SI/IEC 字节、带 `CalendarForm` 的 `std.time` 日期、CLDR `DateSkeleton`（`yMMMd`、`MMMEd`、`yQQQ`、`jm` 等）、日期/时间范围、`DatePart`/`ListPart`、`RelativeStyle.Auto`、CLDR 列表、`Intl.DisplayNames`。 | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **排序、NFC、大小写与分词断句** | 纯 Blood UCA 17.0.0 / CLDR 48.2 `Collator`（4 级强度、语言定制、自然数字排序、`sort_key_into`、`contains`、`std.simd.u8x16` ASCII 快速路径）、基于 `std.text` 的 Unicode 18.0.0 NFC（`is_nfc`/`normalize_nfc`/`normalize_nfc_into`，零分配 ASCII/`< U+0300` 快速路径，`900.3 ns`，100% `NormalizationTest.txt`）、区域敏感 `to_upper`/`to_lower`/`to_title`（`tr`/`az`、`de`、`el`、`nl`、`lt`；120/120 `SpecialCasing.txt`）以及零拷贝 UAX #29 `WordSegmenter`（`is_word_like`）与 CLDR 缩写抑制 `SentenceSegmenter`。 | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`、`Catalog`、TMS 与 Audit v2** | 带默认参数的纯 `service i18n.Localizer`（`Catalog`、`CatalogWithProviders`、`CatalogWithFunctions`、`Static`、`StaticWithData`、`Keys`、`Pseudo` `en-XA`/`ar-XB`）、`std.SecureMap` + `capacity_bytes` 内存预算、`CompiledCatalog`、零克隆 `Translator`、ARB / 防 XXE XLIFF 2.0 / Gettext `.po` 读写器（`KeyMetadata`、`PlaceholderType`）以及 `CatalogAudit` v2（`MarkupMismatch`、`DisallowedHtmlTag`、`TerminalHazard`、`ExcessiveExpansion`、`PlaceholderTypeMismatch`、JSON 与 SARIF `2.1.0`）。 | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **编译期 `i18n.gen` 代码生成** | 纯 Blood（`caps: []`）类型安全消息代码生成器（`generate_from_catalog`、`generate_from_sources`），生成符合 `lexicon: true` 的不可失败函数，编译期校验键与参数类型，并通过 `blood lint --dead` 检测死键。 | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### 配套生态包 (`pkg/i18n_*`)

| 包名 | 路径与 `caps` | 功能能力 |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime`（`from_timestamp`、支持夏令时跳变/重叠 `Disambiguation` 的 `from_civil`）、`load_zone` / `load_zone_from_dir` TZif 加载、本地化时区名（`ZoneNameStyle`）及 MF2 `:time:zoned`（`layer ZonedFunctions`）。 |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions`（含 `//` 与 `/\` 开放重定向防护的 URL 前缀、Cookie、`Accept-Language`）、`Content-Language` 与 `Vary` 响应头合并、`HreflangLink` 标签、`with_request_translator` / `with_static_translator` / `handle_localized` 与 `layer LocalizedHeadersApp`（以及路由处理器中直接使用 `provide { i18n.Localizer.Catalog(...) }`）。 |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`，零 C/FFI) | `MessagePart` 转 `ui.tokens.RichDoc`（`RichStylePalette`）、`ui.View` RTL 布局镜像（`mirror_insets`、`mirror_justify`、`apply_locale_a11y`）、加固的本地化 `ui.Alert`（`localized_alert`、`localizer_alert`）、`safe_link_href` 与 `render_parts_interactive`。 |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | 加固的 ANSI SGR + OSC 8 渲染（`parts_to_ansi`）、`std.text.escape_term_hazards` 终端净化（`sanitize_terminal_text`）、严格 `sanitize_link_url` 以及 `tui.View` RTL 辅助器（`RichTheme`、`rtl_box`、`render_parts`）。 |

---

<a id="examples"></a>
## 可运行示例

每个示例均为独立 Blood `0.0.28` 程序，通过 `./scripts/verify-examples.sh` 在隔离工作区中编译并验证输出：

```sh
./scripts/verify-examples.sh
```

| 示例 | 演示内容 |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | 作用域 `Translator`、JSON 目录加载、本地化消息、`.EUR` 最小货币单位、字节大小与 RTL 检测。 |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`、`negotiate_lookup`、`negotiate_filter`、`parse_posix_locale`、`detect_locale_from_vars`。 |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + 多选择器 `.match`、`{#bold}` / `{#link}` `MessagePart` 片段与 `javascript:` XSS URL 过滤。 |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | 印度 `3,2` 分组、`parse_decimal`（`de-DE`）、`.Accounting` 美元、相对时间 `yesterday`、公历日期与 `DisplayNames`。 |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | 嵌套 `Catalog.from_json` + `CatalogAudit` 捕获波兰语 `MissingPluralBranch` 对比完整 4 形态目录。 |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` 搭配 `Localizer.Catalog`、Blood `0.0.28` `service` 默认参数、`Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` 与 `Localizer.Keys`。 |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`、MF2 `:datetime` / `:unit` / `:list`、通过 `FunctionRegistry` 注册 `:acme:badge` 以及自动 `<bdi>` 隔离。 |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit`（`Per` 与复数宽度）、`DurationFormat`、货币/日期范围、`DateSkeleton`、`Collator`（`sv`、数字排序、`contains`）、`tr`/`el`/`nl`/`de` 大小写及 `WordSegmenter` / `SentenceSegmenter`。 |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` 请求协商（URL 前缀 + Cookie + `Accept-Language`）、`Content-Language` / `Vary`、`hreflang` HTML 标签及 `http.Router` 逐请求 `Localizer`。 |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` 通过 `MemFs` 加载 TZif、夏令时跳变解析、本地化时区名、代表城市及 MF2 `:time:zoned`。 |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | 端到端 `i18n.gen` 编译期代码生成 + ARB / XLIFF 2.0 / Gettext `.po` TMS 工作流与 `strict_audit_options`。 |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui`（`RichDoc` + `ui.View` RTL 镜像 + 加固本地化 `ui.Alert` + 交互链接）与 `i18n.tui`（加固 ANSI SGR/OSC 8 + `tui.TestApp` + 终端危险字符净化）。 |

---

<a id="benchmarks"></a>
## 实测性能

在 Apple Silicon 上使用 `blood bench --samples 10`（`v1.3.0`，Blood `0.0.28`，`-O3`，峰值 RSS `2.5-3.1 MiB`）实测：

| 基准测试 | 工作负载 | 中位数 (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII 快速路径（0 分配） | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 阿拉伯语 + 斯洛文尼亚语 + 立陶宛语 6 形态复数（0 分配） | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | 波兰语 + 俄语 + 法语基数复数（0 分配） | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `de-DE` 环境下解析 `"1.234.567,89"`（0 分配） | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect`（0 分配） | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` 印度 `3,2` 分组（0 分配） | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 复数 + 范围 + 货币 + 月份 | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | 东阿拉伯数字（`ar-SA`）归一化 + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal`（0 分配） | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | 预编译 ICU1 复数 + 防 XSS HTML `*_into`（0 分配） | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | 零克隆 `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3 个 BCP 47 区域标签规范化（`Copy` 子标签） | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` 回退查找（`es-MX` -> `es`）+ `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short` + `Digital` 样式（0 分配） | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into`（`yMMMdjm` + `yMMMM`） | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 预编译 MF2 `:datetime` + 自动 `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` 简单 + 复合 `Per` 单位（0 分配） | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | 预编译 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | 本地化货币 + 日期 + 单位 `*_range_into`（0 分配） | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | 区域敏感 `to_upper_into`/`to_lower_into`/`to_title_into`（`tr`/`el`/`nl`） | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | 解释执行 ICU1 复数 + 防 XSS `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | 5 项 `Accept-Language` 匹配 15 种支持语言 | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | 嵌套 JSON 目录解析与 `SecureMap` 扁平化 | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | 基于 `std.text` UAX #15 的 Unicode 18.0.0 `normalize_nfc_into`（0 分配） | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB 目录解析 + `@key` 元数据提取 | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | 解释执行 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into`（NFD + 定制，0 分配） | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | 零拷贝 UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` 目录解析 | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | 端到端 `i18n.gen` ARB/XLIFF/PO 分析与代码生成 | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## 生产环境案例

[**Tiny Blood**](https://tinyblood.com/) 在生产环境中采用 `blood-i18n`，为注重隐私的零存储图像压缩工作台与 CLI 驱动 **15 种语言**和 **180 条服务端渲染本地化 HTML 路由**，在单一纯 Blood 代码库中统一处理 HTTP `Accept-Language` 协商、本地化 API 错误响应、客户端词典、CLDR 复数以及字节、数字与货币格式化。

---

<a id="compatibility"></a>
## 兼容性与验证

- **工具链与目标平台：** 面向 Blood `0.0.28` 构建；已在原生 macOS（Apple Silicon）、Linux（`x86_64` / `aarch64`）、Blood 虚拟机以及经机械验证的 0 导入 `wasm32-unknown-unknown` 上全面验证（最小核心 `73,188` B macOS / `75,669` B Ubuntu CI，预算 `90,000` B；完整探针 `333,313` B macOS / `342,277` B Ubuntu CI，预算 `360,000` B，通过 `./scripts/verify-wasm.sh`）。
- **标准一致性：** 离线机械验证官方 Unicode MessageFormat 2.0 WG（`LDML48.2`，**461/461** = **100.0%**，`0` 排除）、Unicode 18.0.0 `NormalizationTest.txt` NFC（`blood test` 分层 **1,452/1,452**，上游全量 `20,171/20,171`）、Unicode CLDR v48（`48.2.3` / `release-48-2`：**6,153/6,153** 基数、**1,174/1,174** 序数、**441/441** 复数范围、**166/166** ISO 4217 货币、**37/37** 核心数字符号、**452/452** 核心 `likelySubtags`）、Unicode 18.0.0（`120/120` `SpecialCasing.txt`、`1,944/1,944` `WordBreakTest.txt`、`512/512` `SentenceBreakTest.txt`）及 CLDR 48.2 / UCA 17.0.0 `CollationTest`（`blood test` 中 `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted，上游全量 `434,107/434,107`）；详见 [docs/CONFORMANCE.md](../CONFORMANCE.md)。
- **安全加固与 DoS 上界：** 使用防溢出算术（`a > limit || b > limit - a`）强制执行输入字节、嵌套深度、分支数、声明数、目录键、TMS/codegen、`MAX_DATA_BLOB_BYTES` 及 `std.SecureMap` `capacity_bytes` 上限，并内置防 XXE 的 XLIFF 2.0 解析器与配套包安全防护（含满足 `ui.Window.show_alert` 不变式的 `localized_alert`/`localizer_alert`）；已通过 **35/35** 10s 覆盖率引导 VM 模糊测试（`837,930` 用例，`0` 陷阱）、`229/229` dev 测试、`194/194` `--release --guard` / `--asan` / `--ubsan`、`29` 项 `@budget(max_heap_allocs: 0)` 守卫、`752/752` `pub` 项 + `708/708` 字段/变体/操作文档覆盖（`scripts/arch_docs.py`）与 `35/35` 传感器测试；详见 [SECURITY.md](../../SECURITY.md)。
- **文档与本地复现验证：** 阅读 [docs/GUIDE.md](../GUIDE.md) 与 [docs/ARCHITECTURE.md](../ARCHITECTURE.md)，或在本地复现：

```sh
./scripts/gate.sh                      # 8 阶段门禁：harness、架构、传感器、cldrgen+conformancegen --check、check、lint --dead + lexicon、arch_docs、test、guard、12 示例 + core/full/subset BDAT E2E、codegen、双探针 0 导入 wasm32
blood test --fuzz 10s --tag fuzz       # 35 个目标的覆盖率引导 VM 模糊测试
blood test --asan --skip-tag fuzz      # 原生 AddressSanitizer 测试套件 (194/194)
blood test --ubsan --skip-tag fuzz     # 原生 UndefinedBehaviorSanitizer 测试套件 (194/194)
blood bench --samples 10               # 统计微基准测试 (-O3，31 项基准)
```

---

<a id="roadmap"></a>
## 稳定性与路线图 (`v1.3.1`)

`blood-i18n` `v1.3.1` 在完整的 **Blood `0.0.28`** 支持（与 `v1.0.0`--`v1.3.0` 100% SemVer 向后兼容）之上新增 `scripts/markdown_links.py` 严格 URL 主机校验（`35/35` 传感器测试，解决 CodeQL CWE-20）：覆盖 `Localizer`、`localizer_*`、`Translator` 与 `DataProvider` 的 `service` 默认参数、`i18n.ui` 中纯 `caps: []` 加固本地化 `ui.Alert` 构建器，以及全面整合至 `std.text` 的 Unicode 18.0.0 UAX #15（消除 `30,069` B 重复数据表，使 `normalize_nfc_into` 提速 **3.34x** 至 `900.3 ns`，并将 0 导入 WASM 缩小至 **`73,188` B** macOS / **`75,669` B** Linux 最小核心与 **`333,313` B** macOS / **`342,277` B** Linux 完整探针 [`17,723` B Linux 余量]），配合 **461/461 (100.0%，`0` 排除)** MF2 WG 一致性、GitHub Releases 自动化 `.bdat` + `SHA256SUMS.txt` 发布、`752/752` 项 + `708/708` 字段/变体/操作文档覆盖（`scripts/arch_docs.py`）、`0` `lexicon: true` 与 `--dead` 警告、`35/35` 模糊测试目标以及 4 个加固配套包（`i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui`），同时保持核心 `pkg/i18n` 严格 `caps: []`。

> [!NOTE]
> **SemVer `1.0.0` 稳定性承诺：** `i18n`、`i18n.gen`、`i18n.time`、`i18n.http`、`i18n.ui` 和 `i18n.tui` 的公共 API 在整个 `1.x` 系列中严格遵循 [语义化版本](https://semver.org/)，工具链固定版本同步跟踪上游 Blood `0.0.x` 发布。查看 `1.0` 之后的方向请见 [docs/ROADMAP.md](../ROADMAP.md)。

---

<a id="license"></a>
## 参与贡献与许可证

欢迎贡献代码。提交 Pull Request 前请阅读 [CONTRIBUTING.md](../../CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md)、[SECURITY.md](../../SECURITY.md)、[docs/GUIDE.md](../GUIDE.md)、[docs/ARCHITECTURE.md](../ARCHITECTURE.md)、[docs/CONFORMANCE.md](../CONFORMANCE.md) 和 [CHANGELOG.md](../../CHANGELOG.md)。

如果 `blood-i18n` 帮助了你的 Blood 项目，欢迎点亮 Star 或在 [GitHub Sponsors](https://github.com/sponsors/FernandoX7) 上赞助开发。

基于 [MIT 许可证](../../LICENSE) 开源发布。
