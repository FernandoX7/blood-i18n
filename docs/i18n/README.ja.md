<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n エンブレム" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>ネイティブおよび WebAssembly 向けの純 Blood 国際化・Unicode MessageFormat 2.0 ライブラリ</b><br>
  <i>FFI ゼロ · <code>std.Unsafe</code> ゼロ · <code>caps: []</code> · 厳密な 96-bit Decimal · CLDR v48 · MF2 WG 450/450 · 複数形 11.2 ns</i>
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
    <td align="center" width="25%"><b>WASM インポート 0</b><br><sub><code>341,523</code> B / <code>360,000</code> B 予算</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>基数 224 · 序数 108 · 166 通貨</sub></td>
    <td align="center" width="25%"><b>MF2 WG · 450/450</b><br><sub>LDML Part 9 · 自動 BiDi &lt;bdi&gt;</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code>（<code>namespace i18n</code>）は、Blood <code>0.0.26</code> 向けの自己完結型国際化ライブラリです。インライン <code>Copy</code> BCP 47 ロケール、Unicode 18.0.0 BiDi 判定・分離、SHA-256 固定オフライン CLDR v48 データとプラグイン可能な <code>service i18n.DataProvider</code>、完全 Unicode MessageFormat 2.0（LDML Part 9）とカスタム <code>service i18n.Mf2Functions</code>、事前コンパイル済み <code>CompiledCatalog</code>、純粋代数的エフェクト <code>service i18n.Localizer</code>、疑似ローカライズ、および XSS 安全な HTML レンダリングを、上限管理と HashDoS 対策を施した <code>caps: []</code> パッケージに収めています。</sub></p>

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
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.4.1" }
        }
    ]
}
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
| **CLDR v48 データと `DataProvider`** | SHA-256 固定オフライン CLDR `48.2.3` テーブル（軽量コア `BakedProvider` + ゼロコピー `.bdat` v1 `BlobProvider.from_bytes`）および純粋 `service i18n.DataProvider`（`caps: []`）。 | `data/provider.blood`, `data/blob.blood`, `data/cldr_*.blood` |
| **BCP 47、RTL と BiDi** | インライン <code>Copy</code> サブタグ（`Language`、`Script`、`Region`）、正規 `-u-` 拡張（`ca`、`co`、`hc`、`ms`、`nu`）、`NonEmptyVec` フォールバック連鎖、CLDR 推定サブタグ・エイリアス、37 文字体系 RTL、割り当てゼロ Unicode 18.0.0 `TextDirection.detect`。 | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP と POSIX ネゴシエーション** | 上限付き RFC 9110 `Accept-Language` パーサ（1/1000 単位の厳密な `q`、`;q=0` 除外）、RFC 4647 Lookup と Filtering、`LC_ALL` / `LC_MESSAGES` / `LANG` 検出。 | `locale/negotiate.blood`, `i18n.blood` |
| **6 形態 CLDR 複数形と範囲** | 224 ロケールの基数、108 ロケールの序数、91 ロケールの複数形範囲ルールを `PluralOperands`（`i`, `v`, `w`, `f`, `t`, `c`）上の `Zero`, `One`, `Two`, `Few`, `Many`, `Other` で厳密判定。 | `plural.blood`, `plural_operands.blood` |
| **完全 MF2、コンパイル済み IR と `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`、`:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`、カスタム `:ns:func`（`FunctionRegistry` / `service Mf2Functions`）、`@attr`、診断 `FormatResult`、自動 `FSI`..`PDI`・`<bdi>` 分離、事前コンパイル済み `CompiledMessage`、XSS 安全な `html.Html`（17 許可タグ）。 | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **厳密な数値と 166 通貨** | 96-bit `decimal.Decimal` フォーマット（欧米式 `3,3` / インド式 `3,2`）、5 つの記数法（`latn`, `arab`, `arabext`, `deva`, `beng`）、割り当てゼロの `*_into` と `parse_decimal`、全 166 アクティブ ISO 4217 通貨 + 255 地域デフォルト、`Standard` / `Accounting` スタイル。 | `number/number.blood`, `number/number_parse.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **単位、日時、リストと表示名** | SI/IEC バイト、`MP`、`px`、`ms`、`dB`、`CalendarForm`（`Format` / `Standalone`）付き `std.time` 暦日・四半期・紀元・時間帯、`RelativeStyle.Auto`、CLDR リスト、`Intl.DisplayNames`（言語・文字・地域・通貨）。 | `units.blood`, `datetime/datetime*.blood`, `datetime/relative_time.blood`, `list.blood`, `display_names.blood` |
| **`Localizer`、`Catalog` と Audit v2** | 純粋 `service i18n.Localizer`（`Catalog`、`CatalogWithProviders`、`CatalogWithFunctions`、`Static`、`StaticWithData`、`Keys`、`Pseudo` `en-XA`/`ar-XB`）、`std.SecureMap` + `capacity_bytes` 予算、`CompiledCatalog`、ゼロクローン `Translator`、および `CatalogAudit` v2（`MarkupMismatch`、`DisallowedHtmlTag`、`TerminalHazard`、`ExcessiveExpansion`、JSON と SARIF `2.1.0`）。 | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |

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

---

<a id="benchmarks"></a>
## 実測ベンチマーク

Apple Silicon 上での計測値（`blood bench --samples 5`、Blood `0.0.26`、`-O3`）:

| ベンチマーク | ワークロード | 中央値 (ns/iter) | p95 (ns/iter) | 最大 RSS |
|---|---|---:|---:|---:|
| `i18n.bench_plural_arabic_slovenian` | アラビア語 + スロベニア語 + リトアニア語 6 形態複数形 (割り当て 0) | `11.23` | `11.31` | `2.4 MiB` |
| `i18n.bench_plural_cardinal` | ポーランド語 + ロシア語 + フランス語基数複数形 (割り当て 0) | `11.39` | `11.40` | `2.4 MiB` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 複数形 + 範囲 + 通貨 + 月名 | `28.54` | `29.67` | `2.5 MiB` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (割り当て 0) | `29.56` | `29.63` | `2.3 MiB` |
| `i18n.bench_format_number_indian` | `format_decimal_into` インド式 `3,2` 区切り (割り当て 0) | `32.32` | `33.58` | `2.4 MiB` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (割り当て 0) | `37.15` | `38.16` | `2.5 MiB` |
| `i18n.bench_parse_decimal_de` | `de-DE` での `"1.234.567,89"` に対する `parse_decimal` (割り当て 0) | `38.43` | `38.85` | `2.5 MiB` |
| `i18n.bench_parse_decimal_arab` | 東アラビア数字 (`ar-SA`) 正規化 + `parse_decimal` | `43.62` | `45.36` | `2.4 MiB` |
| `i18n.bench_compiled_message_plural_html` | 事前コンパイル済み ICU1 複数形 + XSS 安全 HTML `*_into` (割り当て 0) | `67.24` | `67.90` | `2.6 MiB` |
| `i18n.bench_locale_parse` | 3 つの BCP 47 ロケールタグの正規化 (`Copy` サブタグ) | `72.75` | `73.37` | `2.4 MiB` |
| `i18n.bench_translator_from_compiled` | ゼロクローン `Translator.from_compiled` + `html_into` | `87.75` | `88.06` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 事前コンパイル済み MF2 `:datetime` + 自動 `<bdi>` `html_into` | `136.3` | `137.5` | `2.7 MiB` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` フォールバック (`es-MX` -> `es`) + `html_into` | `142.0` | `142.3` | `2.7 MiB` |
| `i18n.bench_compiled_mf2_match_markup` | 事前コンパイル済み MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `146.7` | `149.8` | `2.7 MiB` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `148.2` | `148.7` | `2.7 MiB` |
| `i18n.bench_negotiate_lookup` | 15 ロケールに対する 5 件の `Accept-Language` | `289.1` | `295.1` | `2.5 MiB` |
| `i18n.bench_format_message_plural_html` | インタプリタ実行 ICU1 複数形 + XSS 安全 `html.Html` | `321.8` | `327.8` | `2.6 MiB` |
| `i18n.bench_catalog_from_json` | ネストされた JSON 解析と `SecureMap` フラット化 | `529.7` | `603.6` | `2.5 MiB` |
| `i18n.bench_mf2_match_markup` | インタプリタ実行 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,164.9` | `1,166.4` | `2.7 MiB` |

---

<a id="used-in-production"></a>
## 本番環境での利用

[**Tiny Blood**](https://tinyblood.com/) は本番環境で `blood-i18n` を採用し、ゼロストレージかつプライバシー重視の画像圧縮スタジオおよび CLI を **15 言語**・**180 のサーバーサイドレンダリング済み HTML ルート**で運用しています。HTTP `Accept-Language` ネゴシエーション、ローカライズされた API エラー応答、クライアント辞書、CLDR 複数形、バイト・数値・通貨フォーマットまでを単一の純 Blood コードベースで処理しています。

---

<a id="compatibility"></a>
## 互換性と検証

- **ツールチェーンとターゲット:** Blood `0.0.26` 向けにビルド。ネイティブ macOS (Apple Silicon)、Linux (`x86_64` / `aarch64`)、Blood VM、および機械検証済みインポート 0 の `wasm32-unknown-unknown` (`341,523` B / `360,000` B 予算、`./scripts/verify-wasm.sh`) で動作確認済み。
- **標準適合性:** 公式 Unicode MF2 WG スイート (`LDML48.2`、非 NFC テスト **450/450** 合格、NFC 11 件を明記) および Unicode CLDR v48 (`48.2.3` / `release-48-2`: 基数 **6,153/6,153**、序数 **1,174/1,174**、範囲 **441/441**、ISO 4217 **166/166**、コア数値記号 **37/37**、コア `likelySubtags` **452/452**) でオフライン機械検証済み。詳細は [docs/CONFORMANCE.md](../CONFORMANCE.md) を参照してください。
- **セキュリティと DoS 上限:** オーバーフロー安全な演算 (`a > limit || b > limit - a`) により、入力バイト数、ネスト深度、分岐数、宣言数、カタログキー数、`MAX_DATA_BLOB_BYTES`、および `std.SecureMap` `capacity_bytes` に厳格な上限を強制します。詳細は [SECURITY.md](../../SECURITY.md) を参照してください。
- **検証スイート:**

```sh
./scripts/gate.sh                      # ハーネス、アーキテクチャ、センサー、cldrgen+conformancegen --check、check、lint --dead + lexicon、test、guard、7 サンプル、0-import wasm32
blood test --fuzz 10s --tag fuzz       # 16 個のファズターゲットに対するカバレッジ誘導型 VM ファジング
blood test --asan --skip-tag fuzz      # ネイティブ AddressSanitizer スイート
blood bench --samples 5                # 統計的マイクロベンチマーク (-O3)
```

---

<a id="roadmap"></a>
## ロードマップと 1.0 前のステータス

`blood-i18n` は **Blood 公式ファーストクラス標準パッケージ `pkg/i18n` 品質**（`v1.0.0`）に向けて積極的に開発が進められています: `v0.4.0` のオフライン CLDR v48 パイプライン、プラグイン可能な `service i18n.DataProvider`、完全 Unicode MF2 準拠、および自動 BiDi 分離を基盤に、今後は汎用 CLDR `MeasureUnit`・範囲フォーマット、Unicode UCA 照合順序（`Collator`）、コンパイル時型安全コード生成（`i18n.gen`）、エコシステム連携（`i18n.http`、`i18n.time`、`i18n.ui`、`i18n.tui`）を追加していきます。

> [!NOTE]
> Blood（`0.0.x`）および `blood-i18n`（`0.x`）はいずれも 1.0 前の段階にあり、急速に進化しています。`v1.0.0` に向けた今後のマイナーリリースでは、意図的な破壊的 API 変更が含まれる場合があります。今後のマイルストーンと設計目標は [docs/ROADMAP.md](../ROADMAP.md) をご覧ください。

---

<a id="license"></a>
## コントリビュートとライセンス

コントリビュートを歓迎します。プルリクエストを送る前に [CONTRIBUTING.md](../../CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md)、[SECURITY.md](../../SECURITY.md)、[docs/CONFORMANCE.md](../CONFORMANCE.md)、[CHANGELOG.md](../../CHANGELOG.md) をお読みください。

`blood-i18n` があなたの Blood プロジェクトに役立ったら、リポジトリへのスターや [GitHub での開発スポンサー](https://github.com/sponsors/FernandoX7)をご検討ください。

[MIT ライセンス](../../LICENSE) のもとで公開されています。
