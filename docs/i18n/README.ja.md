<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n エンブレム" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>ネイティブおよび WebAssembly 向けの純 Blood 国際化・Unicode MessageFormat 2.0 ライブラリ</b><br>
  <i>FFI ゼロ · <code>std.Unsafe</code> ゼロ · <code>caps: []</code> · 厳密な 96-bit Decimal · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10.22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · FFI ゼロ"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · インポート 0"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT ライセンス"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood スキャン"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 と MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="厳密な 96-bit Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="適合性検証済み"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="本番稼働 · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">クイックスタート</a> ·
  <a href="#features">機能</a> ·
  <a href="../GUIDE.md">ガイド</a> ·
  <a href="../ARCHITECTURE.md">アーキテクチャ</a> ·
  <a href="#examples">サンプル</a> ·
  <a href="#benchmarks">ベンチマーク</a> ·
  <a href="../CONFORMANCE.md">適合性</a> ·
  <a href="#used-in-production">本番導入実績</a> ·
  <a href="#compatibility">互換性</a> ·
  <a href="#roadmap">ロードマップ</a> ·
  <a href="#license">ライセンス</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <a href="./README.de.md">Deutsch</a> ·
  <b>日本語</b> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>純 Blood 0.0.26 · <code>std.Unsafe</code> ゼロ</sub></td>
    <td align="center" width="25%"><b>WASM インポート 0</b><br><sub><code>338,190</code> B フル · <code>76,261</code> B コア</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>複数形 224 · 166 通貨 · 48 単位</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code>（<code>namespace i18n</code>）は、Blood <code>0.0.26</code> 向けの自己完結型国際化ワークスペースです。コア <code>pkg/i18n</code> は、インライン <code>Copy</code> BCP 47 ロケール、Unicode 18.0.0 BiDi 判定・分離、SHA-256 固定オフライン CLDR v48 データとプラグイン可能な <code>service i18n.DataProvider</code>、汎用 <code>MeasureUnit</code> / <code>DurationFormat</code> / 範囲 / <code>DateSkeleton</code> / <code>*_to_parts</code>、SIMD ASCII 高速化を備えた純 Blood UCA/CLDR <code>Collator</code>、ロケール対応ケース変換、ゼロコピー UAX #29 単語・文セグメンタ、完全 Unicode MessageFormat 2.0（LDML Part 9）とカスタム <code>service i18n.Mf2Functions</code>、事前コンパイル済み <code>CompiledCatalog</code>、純粋代数的エフェクト <code>service i18n.Localizer</code>、疑似ローカライズ、XSS 安全な HTML レンダリング、ARB/XLIFF 2.0/PO TMS 連携、コンパイル時型安全コード生成 <code>i18n.gen</code> を、上限管理と HashDoS 対策を施した <code>caps: []</code> パッケージに収め、さらに 4 つのオプションコンパニオンパッケージ（<code>i18n.time</code>、<code>i18n.http</code>、<code>i18n.ui</code>、<code>i18n.tui</code>）を提供します。</sub></p>

---

<a id="quick-start"></a>
## 30 秒クイックスタート

`package.blood` に `blood-i18n` を追加し、`blood pkg lock` で依存関係を固定します:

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

オプションの公式コンパニオンパッケージは同じワークスペース内の `pkg/i18n_*` にあります。`.Git` 経由で `i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui` を利用する下流プロジェクトはルートの `grants:` でコンパニオンと推移的な権限・FFI エッジを認可してください（`i18n.time` -> `time`、`i18n.http` -> `http`/`schedule`/`tls`/`tls.io`、`i18n.ui` -> `ui`、`i18n.tui` -> `tui`/`terminal`）。コア `i18n` は `caps` も `grants` も一切不要です:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

`Catalog` を一度コンパイルし、`Localizer.Catalog` で `service i18n.Localizer` を提供（または `Translator.from_compiled` で借用）することで、クローンなしで自動 `<bdi>` 分離付き MF2 リッチ HTML、厳密な通貨、バイト単位、RTL 判定を書式化できます:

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
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE では false、ar-SA / he では true
}
```

---

<a id="features"></a>
## 主な機能

| 分野 | 機能 | モジュール |
|---|---|---|
| **CLDR v48 データと `DataProvider`** | SHA-256 固定オフライン CLDR `48.2.3` テーブル（軽量コア `BakedProvider` + ゼロコピー 16 セクション `.bdat` v1 `BlobProvider.from_bytes`）および純粋 `service i18n.DataProvider`（`caps: []`）。 | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47、RTL と BiDi** | インライン <code>Copy</code> サブタグ（`Language`、`Script`、`Region`）、正規 `-u-` 拡張（`ca`、`co`、`hc`、`kb`、`kf`、`kn`、`ms`、`nu`）、`NonEmptyVec` フォールバック連鎖、CLDR 推定サブタグ・エイリアス、37 文字体系 RTL、割り当てゼロ Unicode 18.0.0 `TextDirection.detect`。 | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP と POSIX ネゴシエーション** | 上限付き RFC 9110 `Accept-Language` パーサ（1/1000 単位の厳密な `q`、`;q=0` 除外）、RFC 4647 Lookup と Filtering、`LC_ALL` / `LC_MESSAGES` / `LANG` 検出。 | `locale/negotiate.blood`, `i18n.blood` |
| **6 形態 CLDR 複数形と範囲** | 224 ロケールの基数、108 ロケールの序数、91 ロケールの複数形範囲ルールを `PluralOperands`（`i`, `v`, `w`, `f`, `t`, `c`）上の `Zero`, `One`, `Two`, `Few`, `Many`, `Other` で厳密判定。 | `plural.blood`, `plural_operands.blood` |
| **完全 MF2、コンパイル済み IR と `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`、`:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`、カスタム `:ns:func`（`FunctionRegistry` / `service Mf2Functions`）、`@attr`、診断 `FormatResult`、自動 `FSI`..`PDI`・`<bdi>` 分離、事前コンパイル済み `CompiledMessage`、XSS 安全な `html.Html`（17 許可タグ）。 | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **厳密な数値・166 通貨・範囲** | 96-bit `decimal.Decimal` フォーマット（欧米式 `3,3` / インド式 `3,2`）、5 つの記数法（`latn`, `arab`, `arabext`, `deva`, `beng`）、割り当てゼロの `*_into` と `parse_decimal`、全 166 アクティブ ISO 4217 通貨 + 255 地域デフォルト、`Standard`/`Accounting` スタイル、ローカライズ範囲、および `format_*_to_parts`（`NumberPart`）。 | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **単位、期間、日時、スケルトンと表示名** | 8 ドメイン CLDR `MeasureUnit`（48 単位 + 複合 `Per`、`Short`/`Narrow`/`Long`）、`DurationFormat`（`Long`/`Short`/`Narrow`/`Digital`）、SI/IEC バイト、`CalendarForm` 付き `std.time` 暦日、CLDR `DateSkeleton`（`yMMMd`、`MMMEd`、`yQQQ`、`jm` 等）、日時範囲、`DatePart`/`ListPart`、`RelativeStyle.Auto`、CLDR リスト、`Intl.DisplayNames`。 | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **照合順序・ケース変換・セグメンテーション** | 純 Blood UCA 17.0.0 / CLDR 48.2 `Collator`（4 段階強度、言語別テーラリング、数値自然順、`sort_key_into`、`contains`、`std.simd.u8x16` ASCII 高速パス）、ロケール対応 `to_upper`/`to_lower`/`to_title`（`tr`/`az`、`de`、`el`、`nl`、`lt`；120/120 `SpecialCasing.txt`）、ゼロコピー UAX #29 `WordSegmenter`（`is_word_like`）+ CLDR 抑制ルール付き `SentenceSegmenter`。 | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`、`Catalog`、TMS と Audit v2** | 純粋 `service i18n.Localizer`（`Catalog`、`CatalogWithProviders`、`CatalogWithFunctions`、`Static`、`StaticWithData`、`Keys`、`Pseudo` `en-XA`/`ar-XB`）、`std.SecureMap` + `capacity_bytes` 予算、`CompiledCatalog`、ゼロクローン `Translator`、ARB / XXE 耐性 XLIFF 2.0 / Gettext `.po` ローダ・エクスポータ（`KeyMetadata`、`PlaceholderType`）、および `CatalogAudit` v2（`MarkupMismatch`、`DisallowedHtmlTag`、`TerminalHazard`、`ExcessiveExpansion`、`PlaceholderTypeMismatch`、JSON と SARIF `2.1.0`）。 | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **コンパイル時 `i18n.gen` コード生成** | 純 Blood（`caps: []`）の型安全メッセージコード生成器（`generate_from_catalog`、`generate_from_sources`）。コンパイル時にキーと引数型を検証する失敗しない `lexicon: true` 準拠関数を生成し、`blood lint --dead` で未使用キーを検出します。 | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### コンパニオンパッケージ（`pkg/i18n_*`）

| パッケージ | パスと `caps` | 機能 |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime`（`from_timestamp`、`Disambiguation` 規則付き `from_civil`）、`load_zone` / `load_zone_from_dir` TZif 読み込み、ローカライズ済みタイムゾーン表示名（`ZoneNameStyle`）、MF2 `:time:zoned`（`layer ZonedFunctions`）。 |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions`（`//` オープンリダイレクト対策済み URL プレフィックス、Cookie、`Accept-Language`）、`Content-Language` と `Vary` マージ、`HreflangLink` タグ、`with_request_translator` / `with_static_translator` / `handle_localized`（`RequestLocale` + `i18n.Translator` を渡す）、および `layer LocalizedHeadersApp`（ルートハンドラ内での直接的な `provide { i18n.Localizer.Catalog(...) }` も可）。 |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, C/FFI ゼロ) | `MessagePart` から `ui.tokens.RichDoc` への変換（`RichStylePalette`）、`ui.View` RTL レイアウト反転（`mirror_insets`、`mirror_justify`、`apply_locale_a11y`）、`safe_link_href`、`render_parts_interactive`。 |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | 堅牢化された ANSI SGR + OSC 8 レンダリング（`parts_to_ansi`）、`std.text.escape_term_hazards` 無害化（`sanitize_terminal_text`）、厳格な `sanitize_link_url`、`tui.View` RTL ヘルパー（`RichTheme`、`rtl_box`、`render_parts`）。 |

---

<a id="examples"></a>
## 実行可能なサンプル

各サンプルは独立した Blood `0.0.26` コードであり、`./scripts/verify-examples.sh` によって隔離されたワークスペースで検証されています:

```sh
./scripts/verify-examples.sh
```

| サンプル | 内容 |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | スコープ付き `Translator`、JSON カタログ読み込み、ローカライズ済みメッセージ、`.EUR` 補助通貨単位、バイトサイズ、RTL 判定。 |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`、`negotiate_lookup`、`negotiate_filter`、`parse_posix_locale`、`detect_locale_from_vars`。 |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + 複数セレクタ `.match`、`{#bold}` / `{#link}` `MessagePart` スパン、XSS `javascript:` URL のサニタイズ。 |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | インド式 `3,2` 区切り、`parse_decimal`（`de-DE`）、`.Accounting` 形式の `USD`、相対時間 `yesterday`、暦日、`DisplayNames`。 |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | ネストされた `Catalog.from_json` + `CatalogAudit` によるポーランド語 `MissingPluralBranch` の検出と、完全な 4 形態カタログとの比較。 |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`、`Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`、`Localizer.Keys` を備えた `service i18n.Localizer`。 |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`、MF2 `:datetime` / `:unit` / `:list`、`FunctionRegistry` によるカスタム `:acme:badge`、自動 `<bdi>` BiDi 分離。 |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit`（`Per`・複数形幅）、`DurationFormat`、通貨/日付範囲、`DateSkeleton`、`Collator`（`sv`・数値順・`contains`）、`tr`/`el`/`nl`/`de` ケース変換、`WordSegmenter` と `SentenceSegmenter`。 |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` リクエストネゴシエーション（URL プレフィックス + Cookie + `Accept-Language`）、`Content-Language` / `Vary`、`hreflang` HTML タグ、`http.Router` 内でのリクエスト毎 `Localizer`。 |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `MemFs` 経由の `ZonedDateTime` TZif 読み込み、DST ギャップの現地時刻解決、ローカライズ済みゾーン名、代表都市、MF2 `:time:zoned`。 |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | `strict_audit_options` を用いたエンドツーエンドの `i18n.gen` コンパイル時コード生成 + ARB / XLIFF 2.0 / Gettext `.po` TMS ワークフロー。 |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui`（`RichDoc` + `ui.View` RTL 反転 + インタラクティブリンク）と `i18n.tui`（堅牢化 ANSI SGR/OSC 8 + `tui.TestApp` + 端末危険シーケンス除去）。 |

---

<a id="benchmarks"></a>
## 実測ベンチマーク

Apple Silicon 上での計測値（`blood bench --samples 10`、Blood `0.0.26`、`-O3`）:

| ベンチマーク | ワークロード | 中央値 (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII 高速パス (割り当て 0) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | アラビア語 + スロベニア語 + リトアニア語 6 形態複数形 (割り当て 0) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | ポーランド語 + ロシア語 + フランス語基数複数形 (割り当て 0) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (割り当て 0) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 複数形 + 範囲 + 通貨 + 月名 | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` インド式 `3,2` 区切り (割り当て 0) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (割り当て 0) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `de-DE` での `"1.234.567,89"` に対する `parse_decimal` (割り当て 0) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | 東アラビア数字 (`ar-SA`) 正規化 + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | 事前コンパイル済み ICU1 複数形 + XSS 安全 HTML `*_into` (割り当て 0) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | ゼロクローン `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` フォールバック (`es-MX` -> `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | 3 つの BCP 47 ロケールタグの正規化 (`Copy` サブタグ) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Long` + `Digital` スタイル (割り当て 0) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 事前コンパイル済み MF2 `:datetime` + 自動 `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` 単純 + 複合 `Per` 単位 (割り当て 0) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | 事前コンパイル済み MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | 通貨 + 日付 + 単位 `*_range_into` (割り当て 0) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | ロケール対応 `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | インタプリタ実行 ICU1 複数形 + XSS 安全 `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 15 ロケールに対する 5 件の `Accept-Language` | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | ネストされた JSON 解析と `SecureMap` フラット化 | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | ARB カタログ解析と `@key` メタデータ抽出 | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | インタプリタ実行 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + テーラリング、割り当て 0) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | ゼロコピー UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` カタログ解析 | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul、割り当て 0) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | エンドツーエンド `i18n.gen` ARB/XLIFF/PO 解析とコード生成 | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## 本番環境での利用

[**Tiny Blood**](https://tinyblood.com/) は本番環境で `blood-i18n` を採用し、ゼロストレージかつプライバシー重視の画像圧縮スタジオおよび CLI を **15 言語**・**180 のサーバーサイドレンダリング済み HTML ルート**で運用しています。HTTP `Accept-Language` ネゴシエーション、ローカライズされた API エラー応答、クライアント辞書、CLDR 複数形、バイト・数値・通貨フォーマットまでを単一の純 Blood コードベースで処理しています。

---

<a id="compatibility"></a>
## 互換性と検証

- **ツールチェーンとターゲット:** Blood `0.0.26` 向けにビルド。ネイティブ macOS (Apple Silicon)、Linux (`x86_64` / `aarch64`)、Blood VM、および機械検証済みインポート 0 の `wasm32-unknown-unknown` (`338,190` (`76,261` core) B / `360,000` B 予算、`./scripts/verify-wasm.sh`) で動作確認済み。
- **標準適合性:** 公式 Unicode MF2 WG スイート (`LDML48.2`、**461/461** = **100.0%**、`0` 除外；Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`)、Unicode CLDR v48 (`48.2.3` / `release-48-2`: 基数 **6,153/6,153**、序数 **1,174/1,174**、範囲 **441/441**、ISO 4217 **166/166**、コア数値記号 **37/37**、コア `likelySubtags` **452/452**)、Unicode 18.0.0 (`120/120` `SpecialCasing.txt`、`1,944/1,944` `WordBreakTest.txt`、`512/512` `SentenceBreakTest.txt`)、および CLDR 48.2 / UCA 17.0.0 `CollationTest` (`blood test` 層化抽出 `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted、上流全件 `434,107/434,107`) でオフライン機械検証済み。詳細は [docs/CONFORMANCE.md](../CONFORMANCE.md) を参照してください。
- **セキュリティと DoS 上限:** オーバーフロー安全な演算 (`a > limit || b > limit - a`) により、入力バイト数、ネスト深度、分岐数、宣言数、カタログキー数、TMS/コード生成上限、`MAX_DATA_BLOB_BYTES`、および `std.SecureMap` `capacity_bytes` に厳格な上限を強制し、XXE 耐性 XLIFF 2.0 パーサとコンパニオンパッケージの安全制御も備えています。詳細は [SECURITY.md](../../SECURITY.md) を参照してください。
- **検証スイート:**

```sh
./scripts/gate.sh                      # ハーネス、アーキテクチャ、センサー、cldrgen+conformancegen --check、check、lint --dead + lexicon、test、guard、12 サンプル、codegen、0-import wasm32
blood test --fuzz 10s --tag fuzz       # 34 個のファズターゲットに対するカバレッジ誘導型 VM ファジング
blood test --asan --skip-tag fuzz      # ネイティブ AddressSanitizer スイート
blood test --ubsan --skip-tag fuzz     # ネイティブ UndefinedBehaviorSanitizer スイート (191/191)
blood bench --samples 10               # 統計的マイクロベンチマーク (-O3)
```

---

<a id="roadmap"></a>
## 安定性とロードマップ (`v1.2.0`)

`blood-i18n` `v1.2.0` は **Blood 公式ファーストクラス標準パッケージ `pkg/i18n` 品質** を実現します: `ensures` 契約を備えた凍結済み SemVer `1.0` API、100% の `///` ドキュメント網羅率（`750/750` `blood map --docs`）、`lexicon: true` と `--dead` の検出 `0` 件、SHA-256 固定オフライン CLDR v48 + MF2 WG 適合性、型安全コード生成 `i18n.gen`、ARB/XLIFF 2.0/PO TMS 連携、および 4 つのコンパニオンパッケージ（`i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui`）を、コア `pkg/i18n` の厳格な `caps: []`・0 インポート WASM のまま提供します。

> [!NOTE]
> **SemVer `1.0.0` 安定性保証:** `i18n`、`i18n.gen`、`i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui` の公開 API はすべての `1.x` リリースで [Semantic Versioning](https://semver.org/) に準拠し、ツールチェーン固定は Blood `0.0.x` に追従します。`1.0` 以降の方針は [docs/ROADMAP.md](../ROADMAP.md) をご覧ください。

---

<a id="license"></a>
## コントリビュートとライセンス

コントリビュートを歓迎します。プルリクエストを送る前に [CONTRIBUTING.md](../../CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md)、[SECURITY.md](../../SECURITY.md)、[docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md)、[CHANGELOG.md](../../CHANGELOG.md) をお読みください。

`blood-i18n` があなたの Blood プロジェクトに役立ったら、リポジトリへのスターや [GitHub での開発スポンサー](https://github.com/sponsors/FernandoX7)をご検討ください。

[MIT ライセンス](../../LICENSE) のもとで公開されています。
