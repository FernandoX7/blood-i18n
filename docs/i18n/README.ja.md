<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n エンブレム" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>ネイティブおよび 0 インポート WebAssembly 向け純 Blood 国際化・Unicode MessageFormat 2.0 ライブラリ</b><br>
  <i>FFI ゼロ · <code>std.Unsafe</code> ゼロ · <code>caps: []</code> · 正確な 96 ビット Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · 10.97 ns SIMD Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · FFI ゼロ"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 インポート"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT ライセンス"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood スキャン"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="正確な 96 ビット Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="本番運用 · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">選ばれる理由</a> ·
  <a href="#quick-start">クイックスタート</a> ·
  <a href="#features">機能一覧</a> ·
  <a href="../GUIDE.md">ガイド</a> ·
  <a href="../ARCHITECTURE.md">アーキテクチャ</a> ·
  <a href="#examples">サンプル</a> ·
  <a href="#benchmarks">ベンチマーク</a> ·
  <a href="../CONFORMANCE.md">準拠性</a> ·
  <a href="#used-in-production">本番事例</a> ·
  <a href="#compatibility">互換性</a> ·
  <a href="#roadmap">安定性</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>純 Blood 0.0.28 · <code>std.Unsafe</code> ゼロ</sub></td>
    <td align="center" width="25%"><b>WASM インポート 0</b><br><sub>コア <code>73 KB</code> (<code>73,188</code> B) · フル <code>333 KB</code></sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 複数形 · 166 通貨 · 48 単位</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>MF2 461/461 (100%) · NFC/大文字小文字/分割/UCA 100%</sub></td>
  </tr>
</table>

<p align="center"><sub>Blood <code>0.0.28</code> 向けの自己完結型・本番実証済み国際化ワークスペース。純粋な <code>caps: []</code> コア <code>pkg/i18n</code>（BCP 47、CLDR v48、正確な <code>Decimal</code>、UCA/CLDR <code>Collator</code>、Unicode 18.0.0 NFC/BiDi/ケース変換/UAX #29、完全 MF2、代数的エフェクト、XSS 安全な HTML、TMS 相互運用、型安全な <code>i18n.gen</code> コード生成）と、権限分離された 4 つのコンパニオンパッケージ（<code>i18n.time</code>、<code>i18n.http</code>、<code>i18n.ui</code>、<code>i18n.tui</code>）で構成されます。</sub></p>

---

<a id="why-blood-i18n"></a>
## なぜ `blood-i18n` なのか？

| 特徴 | 実測・機械検証された根拠 |
|---|---|
| **純 Blood `caps: []` &amp; 0 インポート WASM** | 数 MB の C++ ICU4C バインディング不要、FFI ゼロ、`std.Unsafe` ゼロ。LTO ツリーシェイキングにより、最小コアは **`73,188` B**（macOS）/ **`75,669` B**（Ubuntu CI、予算 `<= 90 KB`）、フルプローブは **`333,313` B**（macOS）/ **`342,277` B**（Ubuntu CI、予算 `<= 360 KB`）で **ホストインポート `0`**。 |
| **正確な 96 ビット `Decimal` 演算** | 数値、パーセント、単位、ISO 4217 通貨（現行全 **166** 通貨、小数桁 0/2/3/4）すべてに正確な `decimal.Decimal` と `std.i64.unsigned_abs` を使用し、IEEE-754 浮動小数点誤差を排除。 |
| **Blood ネイティブの代数的エフェクト** | ビジネスロジック（Blood `0.0.28` デフォルト引数対応の `needs { i18n.Localizer }`）をデータ提供（`DataProvider.Baked` / ゼロコピー `DataProvider.Blob`）、カスタム `:ns:func`（`service Mf2Functions`）、QA 疑似ローカライズ（`Localizer.Pseudo(.EnXa \| .ArXb)`）からカタログ複製ゼロで分離。 |
| **コンパイル時型安全と未使用キー検出 (`i18n.gen`)** | JSON・ARB・XXE 耐性 XLIFF 2.0・Gettext `.po` をエラー不能な Blood 関数へコンパイル。`blood check` が欠落キーや引数型不一致を拒否し、`blood lint --dead` が未使用キーを自動検出。 |
| **公式 Unicode 準拠率 100.0%** | 公式 Unicode MF2 WG `LDML48.2` **461/461 (100.0%、除外 `0`)**、`std.text` 統合 Unicode 18.0.0 NFC **100.0%**（`blood test` `1,452/1,452`、全量 `20,171/20,171`、`900.3 ns`）、CLDR v48 複数形/通貨、`SpecialCasing`、UAX #29 単語/文分割、UCA 17.0.0 `CollationTest`（`434,107/434,107`）すべて **100.0%**。 |
| **15 ns 未満のホットパス &amp; ゼロアロケーション** | SIMD ASCII `Collator` **`10.97 ns`**、6 形態/基数複数形 **`12.65-14.44 ns`**、ドイツ語 `parse_decimal` **`27.56 ns`**、インド式数値・`DataProvider.Baked`・ISO 4217 通貨 **`34.19-37.85 ns`**（`-O3`）。**`29`** 件の `@budget(max_heap_allocs: 0)` ガードで保証。 |
| **GitHub Releases 配布の `.bdat` パック** | 標準は軽量ビルトインコア、全世界対応が必要な場合は [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) から SHA-256 検証済み `cldr48-core.bdat`（`3.9 MiB`）・`cldr48-full.bdat`（`5.9 MiB`、459 数値ロケール・7,788 推定サブタグ）+ `SHA256SUMS.txt` を取得し `BlobProvider.from_bytes` でゼロコピー利用。 |
| **本番環境での稼働実績** | 単一の純 Blood コードベースで [**Tiny Blood**](https://tinyblood.com/) の **15 言語**・**180 サーバーレンダリングルート**を支えています。 |

---

<a id="quick-start"></a>
## 30 秒クイックスタート

`package.blood` に `blood-i18n` を追加し、`blood pkg lock` で依存関係を固定します：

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

オプションの公式コンパニオンパッケージは同一ワークスペース内の `pkg/i18n_*` にあります。`.Git` 経由で `i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui` を利用する場合はルートの `grants:` で `source: .Blood` を明示して必要な推移的能力・FFI を許可します（`i18n.time` -> `time`、`i18n.http` -> `http`/`schedule`/`tls`/`tls.io`、`i18n.ui` -> `ui`、`i18n.tui` -> `tui`/`terminal`）。コア `i18n` は `caps` も `grants` も不要です：

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

`Catalog` を一度コンパイルし、`Localizer.Catalog` で `service i18n.Localizer` をスコープ提供（または `Translator.from_compiled` で借用）することで、複製ゼロかつ Blood `0.0.28` の `service` デフォルト引数で `<bdi>` 自動隔離付き MF2 HTML、正確な通貨、バイト単位、RTL 判定を行えます：

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // 末尾の既定値 CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE は false、ar-SA / he は true
}
```

全 459 数値ロケールと 7,788 推定サブタグが必要な場合は、GitHub Releases から `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` を取得し `BlobProvider.from_bytes` でゼロコピー読み込みできます。詳細は [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning) を参照してください。

---

<a id="features"></a>
## 機能一覧

| 領域 | 機能 | モジュール |
|---|---|---|
| **CLDR v48 データ &amp; `DataProvider`** | オフライン SHA-256 固定 CLDR `48.2.3` テーブル（軽量コア `BakedProvider` + GitHub Releases 配布のゼロコピー 16 セクション `BlobProvider.from_bytes` `.bdat` v1 パック）と純粋な `service i18n.DataProvider`（`caps: []`）。 | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47・RTL・BiDi** | インライン `Copy` サブタグ（`Language`, `Script`, `Region`）、正規 `-u-` 拡張（`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`）、`NonEmptyVec` フォールバックチェーン、CLDR 推定サブタグ・エイリアス、37 文字体系 RTL、ゼロアロケーション Unicode 18.0.0 `TextDirection.detect`。 | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP &amp; POSIX 言語ネゴシエーション** | 上限付き RFC 9110 `Accept-Language` パーサ（千分率 `q`、`;q=0` 除外）、RFC 4647 Lookup/Filtering、`LC_ALL` / `LC_MESSAGES` / `LANG` 検出。 | `locale/negotiate.blood`, `i18n.blood` |
| **6 形態 CLDR 複数形・範囲** | `PluralOperands`（`i`, `v`, `w`, `f`, `t`, `c`）に基づく厳密な基数（224 言語）、序数（108 言語）、複数形範囲（91 言語）ルール（`Zero`, `One`, `Two`, `Few`, `Many`, `Other`）。 | `plural.blood`, `plural_operands.blood` |
| **完全 MF2・コンパイル IR・`<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`、`:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`、カスタム `:ns:func`（`FunctionRegistry` &amp; `service Mf2Functions`）、`@attr`、診断 `FormatResult`、自動 `FSI`..`PDI` &amp; `<bdi>` 隔離、事前コンパイル `CompiledMessage`、XSS 安全な `html.Html`（許可 17 タグ）。 | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **正確な数値・166 通貨・範囲** | 96 ビット `decimal.Decimal` 書式（西洋 `3,3`・インド `3,2` 桁区切り）、5 記数法（`latn`, `arab`, `arabext`, `deva`, `beng`）、ゼロアロケーション `*_into` &amp; `parse_decimal`、全 166 現行 ISO 4217 通貨 + 255 地域既定、`Standard`/`Accounting`、ローカライズ範囲、`format_*_to_parts`（`NumberPart`）。 | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **単位・時間長・日時・スケルトン・表示名** | 8 領域 CLDR `MeasureUnit`（48 単位 + 複合 `Per`、`Short`/`Narrow`/`Long`）、`DurationFormat`（`Long`/`Short`/`Narrow`/`Digital`）、SI/IEC バイト、`CalendarForm` 付き `std.time` 日付、CLDR `DateSkeleton`（`yMMMd`, `MMMEd`, `yQQQ`, `jm` 等）、日付/時刻範囲、`DatePart`/`ListPart`、`RelativeStyle.Auto`、CLDR リスト、`Intl.DisplayNames`。 | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **照合・NFC・ケース変換・セグメント分割** | 純 Blood UCA 17.0.0 / CLDR 48.2 `Collator`（4 段階強度、言語別テーラリング、数値ソート、`sort_key_into`、`contains`、`std.simd.u8x16` ASCII 高速パス）、`std.text` 統合 Unicode 18.0.0 NFC（`is_nfc`/`normalize_nfc`/`normalize_nfc_into`、ゼロアロケーション ASCII/`< U+0300` 高速パス、`900.3 ns`、100% `NormalizationTest.txt`）、ロケール対応 `to_upper`/`to_lower`/`to_title`（`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`）、ゼロコピー UAX #29 `WordSegmenter`（`is_word_like`）+ CLDR 略語抑制 `SentenceSegmenter`。 | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`・`Catalog`・TMS・Audit v2** | デフォルト引数対応の純粋 `service i18n.Localizer`（`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`）、`std.SecureMap` + `capacity_bytes` 上限、`CompiledCatalog`、ゼロクローン `Translator`、ARB / XXE 耐性 XLIFF 2.0 / Gettext `.po` 読込・出力（`KeyMetadata`, `PlaceholderType`）、`CatalogAudit` v2（`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`）。 | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **コンパイル時 `i18n.gen` コード生成** | 純 Blood（`caps: []`）型安全メッセージコード生成器（`generate_from_catalog`, `generate_from_sources`）。`lexicon: true` 準拠のエラー不能関数を生成し、キー/型の静的検査と `blood lint --dead` による未使用キー検出を実現。 | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### コンパニオンパッケージ (`pkg/i18n_*`)

| パッケージ | パス &amp; `caps` | 機能 |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime`（`from_timestamp`、夏時間ギャップ/重複を扱う `Disambiguation` 付き `from_civil`）、TZif 読込 `load_zone` / `load_zone_from_dir`、ローカライズ済タイムゾーン名（`ZoneNameStyle`）、MF2 `:time:zoned`（`layer ZonedFunctions`）。 |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions`（`//` および `/\` オープンリダイレクト防御付き URL プレフィックス、Cookie、`Accept-Language`）、`Content-Language` &amp; `Vary` ヘッダ結合、`HreflangLink` タグ、`with_request_translator` / `with_static_translator` / `handle_localized`、`layer LocalizedHeadersApp`。 |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`、C/FFI ゼロ) | `MessagePart` から `ui.tokens.RichDoc`（`RichStylePalette`）への変換、`ui.View` RTL レイアウト反転（`mirror_insets`, `mirror_justify`, `apply_locale_a11y`）、強化済みローカライズ `ui.Alert`（`localized_alert`, `localizer_alert`）、`safe_link_href`、`render_parts_interactive`。 |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | 強化済み ANSI SGR + OSC 8 レンダリング（`parts_to_ansi`）、`std.text.escape_term_hazards` による端末無害化（`sanitize_terminal_text`）、厳格な `sanitize_link_url`、`tui.View` RTL ヘルパー（`RichTheme`, `rtl_box`, `render_parts`）。 |

---

<a id="examples"></a>
## 実行可能なサンプル

すべてのサンプルは独立した Blood `0.0.28` コードであり、`./scripts/verify-examples.sh` により隔離ワークスペースで検証されます：

```sh
./scripts/verify-examples.sh
```

| サンプル | 内容 |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | スコープ付き `Translator`、JSON カタログ読込、ローカライズメッセージ、`.EUR` 最小通貨単位、バイトサイズ、RTL 判定。 |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`。 |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + 複数セレクタ `.match`、`{#bold}` / `{#link}` `MessagePart` スパン、`javascript:` XSS URL 除去。 |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | インド式 `3,2` 区切り、`parse_decimal`（`de-DE`）、`.Accounting` `USD`、相対表現 `yesterday`、日付、`DisplayNames`。 |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | ネスト JSON `Catalog.from_json` + `CatalogAudit` によるポーランド語 `MissingPluralBranch` 検出と完全 4 形態カタログの比較。 |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`、Blood `0.0.28` `service` デフォルト引数、`Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`、`Localizer.Keys` による `service i18n.Localizer`。 |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`、MF2 `:datetime` / `:unit` / `:list`、`FunctionRegistry` 経由 `:acme:badge`、自動 `<bdi>` 隔離。 |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit`（`Per` と複数形）、`DurationFormat`、通貨/日付範囲、`DateSkeleton`、`Collator`（`sv`、数値、`contains`）、`tr`/`el`/`nl`/`de` ケース変換、`WordSegmenter` &amp; `SentenceSegmenter`。 |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` リクエストネゴシエーション（URL プレフィックス + Cookie + `Accept-Language`）、`Content-Language` / `Vary`、`hreflang` タグ、`http.Router` 毎リクエスト `Localizer`。 |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` の `MemFs` 経由 TZif 読込、DST ギャップ解決、ローカライズ済ゾーン名、代表都市、MF2 `:time:zoned`。 |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | `i18n.gen` コンパイル時コード生成 + ARB / XLIFF 2.0 / Gettext `.po` TMS ワークフローと `strict_audit_options`。 |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui`（`RichDoc` + `ui.View` RTL 反転 + 強化ローカライズ `ui.Alert` + インタラクティブリンク）と `i18n.tui`（強化 ANSI SGR/OSC 8 + `tui.TestApp` + 端末無害化）。 |

---

<a id="benchmarks"></a>
## 実測パフォーマンス

Apple Silicon 上での計測（`blood bench --samples 10`、`v1.3.0`、Blood `0.0.28`、`-O3`、ピーク RSS `2.5-3.1 MiB`）：

| ベンチマーク | ワークロード | 中央値 (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII 高速パス (0 alloc) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6 形態アラビア語 + スロベニア語 + リトアニア語複数形 (0 alloc) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | ポーランド語 + ロシア語 + フランス語基数複数形 (0 alloc) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `de-DE` での `"1.234.567,89"` `parse_decimal` (0 alloc) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 alloc) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` インド式 `3,2` 区切り (0 alloc) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 複数形 + 範囲 + 通貨 + 月名 | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | 東アラビア数字（`ar-SA`）正規化 + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 alloc) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | 事前コンパイル ICU1 複数形 + XSS 安全 HTML `*_into` (0 alloc) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | ゼロクローン `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3 件の BCP 47 ロケールタグ正規化（`Copy` サブタグ） | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` フォールバック（`es-MX` -> `es`）+ `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short` + `Digital` スタイル (0 alloc) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into`（`yMMMdjm` + `yMMMM`） | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 事前コンパイル MF2 `:datetime` + 自動 `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` 単純 + 複合 `Per` 単位 (0 alloc) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | 事前コンパイル MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | ローカライズ通貨 + 日付 + 単位 `*_range_into` (0 alloc) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | ロケール対応 `to_upper_into`/`to_lower_into`/`to_title_into`（`tr`/`el`/`nl`） | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | インタプリタ実行 ICU1 複数形 + XSS 安全 `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | 5 項目 `Accept-Language` と 15 ロケールの照合 | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | ネスト JSON カタログ解析 &amp; `SecureMap` フラット化 | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into`（`std.text` UAX #15、0 alloc） | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB カタログ解析 + `@key` メタデータ抽出 | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | インタプリタ実行 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into`（NFD + テーラリング, 0 alloc） | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | ゼロコピー UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` カタログ解析 | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | エンドツーエンド `i18n.gen` ARB/XLIFF/PO 解析 &amp; 生成 | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## 本番運用事例

[**Tiny Blood**](https://tinyblood.com/) は本番環境で `blood-i18n` を採用し、プライバシー重視・ゼロストレージの画像圧縮スタジオおよび CLI において **15 言語**・**180 のサーバーレンダリング HTML ルート**を単一の純 Blood コードベースで運用しています（HTTP `Accept-Language` ネゴシエーション、ローカライズ済み API エラー、クライアント辞書、CLDR 複数形、バイト/数値/通貨フォーマット）。

---

<a id="compatibility"></a>
## 互換性と検証

- **ツールチェインとターゲット:** Blood `0.0.28` 向け。ネイティブ macOS（Apple Silicon）、Linux（`x86_64` / `aarch64`）、Blood VM、および機械検証済み 0 インポート `wasm32-unknown-unknown`（最小コア `73,188` B macOS / `75,669` B Ubuntu CI vs `90,000` B 予算、フルプローブ `333,313` B macOS / `342,277` B Ubuntu CI vs `360,000` B 予算、`./scripts/verify-wasm.sh`）で動作確認済み。
- **標準準拠:** 公式 Unicode MessageFormat 2.0 WG（`LDML48.2`、**461/461** = **100.0%**、除外 `0`）、Unicode 18.0.0 `NormalizationTest.txt` NFC（`blood test` **1,452/1,452**、全量 `20,171/20,171`）、Unicode CLDR v48（`48.2.3` / `release-48-2`：**6,153/6,153** 基数、**1,174/1,174** 序数、**441/441** 複数形範囲、**166/166** ISO 4217 通貨、**37/37** コア数値記号、**452/452** コア `likelySubtags`）、Unicode 18.0.0（`120/120` `SpecialCasing.txt`、`1,944/1,944` `WordBreakTest.txt`、`512/512` `SentenceBreakTest.txt`）、CLDR 48.2 / UCA 17.0.0 `CollationTest`（`blood test` `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted、全量 `434,107/434,107`）をオフライン機械検証済み。詳細は [docs/CONFORMANCE.md](../CONFORMANCE.md) を参照。
- **セキュリティと DoS 上限:** オーバーフロー安全演算（`a > limit || b > limit - a`）による入力長・ネスト深度・分岐数・宣言数・キー数・TMS/codegen・`MAX_DATA_BLOB_BYTES`・`std.SecureMap` `capacity_bytes` 上限、XXE 耐性 XLIFF 2.0 パーサ、コンパニオン安全機構（`ui.Window.show_alert` 不変条件を満たす `localized_alert`/`localizer_alert` を含む）を実装。**35/35** 10 秒 VM ファザー（`837,930` ケース、`0` トラップ）、`229/229` dev テスト、`194/194` `--release --guard` / `--asan` / `--ubsan`、`29` 件の `@budget(max_heap_allocs: 0)` ガード、`752/752` `pub` 項目 + `708/708` フィールド/バリアント/操作（`scripts/arch_docs.py`）、`35/35` センサーテストを通過。詳細は [SECURITY.md](../../SECURITY.md) を参照。
- **ドキュメントと検証スイート:** [docs/GUIDE.md](../GUIDE.md) および [docs/ARCHITECTURE.md](../ARCHITECTURE.md) を参照するか、ローカルで再現してください:

```sh
./scripts/gate.sh                      # 8 段階ゲート：ハーネス、アーキテクチャ、センサー、cldrgen+conformancegen --check、check、lint --dead + lexicon、arch_docs、test、guard、12 サンプル + core/full/subset BDAT E2E、codegen、デュアル 0 インポート wasm32
blood test --fuzz 10s --tag fuzz       # 35 ターゲットのカバレッジ誘導 VM ファジング
blood test --asan --skip-tag fuzz      # ネイティブ AddressSanitizer スイート (194/194)
blood test --ubsan --skip-tag fuzz     # ネイティブ UndefinedBehaviorSanitizer スイート (194/194)
blood bench --samples 10               # 統計マイクロベンチマーク (-O3、31 件)
```

---

<a id="roadmap"></a>
## 安定性とロードマップ (`v1.3.1`)

`blood-i18n` `v1.3.1` は完全な **Blood `0.0.28`** 対応（`v1.0.0`--`v1.3.0` と 100% SemVer 後方互換）に、`scripts/markdown_links.py` の厳格な URL ホスト検証（`35/35` センサーテスト、CodeQL CWE-20 解消）を加えています：`Localizer` / `localizer_*` / `Translator` / `DataProvider` の `service` デフォルト引数、`i18n.ui` の純 `caps: []` 強化ローカライズ `ui.Alert` ビルダー、そして `std.text` への Unicode 18.0.0 UAX #15 完全統合により重複テーブル `30,069` B を削減しつつ `normalize_nfc_into` を **3.34 倍高速化**（`900.3 ns`）し、0 インポート WASM を最小コア **`73,188` B** macOS / **`75,669` B** Linux、フル **`333,313` B** macOS / **`342,277` B** Linux（Linux 余裕 `17,723` B）へ縮小しました。公式 MF2 WG **461/461 (100.0%、除外 `0`)**、GitHub Releases での `.bdat` + `SHA256SUMS.txt` 自動公開、`752/752` 項目 + `708/708` フィールド/バリアント/操作（`scripts/arch_docs.py`）、`lexicon: true` &amp; `--dead` 警告 `0`、`35/35` ファザー、4 つのコンパニオン（`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`）を純粋な `pkg/i18n` `caps: []` のまま維持しています。

> [!NOTE]
> **SemVer `1.0.0` 安定性保証:** `i18n`、`i18n.gen`、`i18n.time`、`i18n.http`、`i18n.ui`、`i18n.tui` の公開 API はすべての `1.x` リリースで [Semantic Versioning](https://semver.org/) に厳密準拠し、ツールチェイン固定バージョンは上流の Blood `0.0.x` に追従します。`1.0` 以降の方向性は [docs/ROADMAP.md](../ROADMAP.md) をご覧ください。

---

<a id="license"></a>
## 貢献とライセンス

貢献を歓迎します。Pull Request を作成する前に [CONTRIBUTING.md](../../CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md)、[SECURITY.md](../../SECURITY.md)、[docs/GUIDE.md](../GUIDE.md)、[docs/ARCHITECTURE.md](../ARCHITECTURE.md)、[docs/CONFORMANCE.md](../CONFORMANCE.md)、[CHANGELOG.md](../../CHANGELOG.md) をご確認ください。

`blood-i18n` があなたの Blood プロジェクトに役立った場合は、リポジトリへのスターまたは [GitHub Sponsors での支援](https://github.com/sponsors/FernandoX7) をご検討ください。

[MIT ライセンス](../../LICENSE) の下で公開されています。
