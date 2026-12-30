<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n 엠블럼" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>네이티브 및 WebAssembly를 위한 순수 Blood 국제화 및 Unicode MessageFormat 2.0</b><br>
  <i>FFI 없음 · <code>std.Unsafe</code> 없음 · <code>caps: []</code> · 정확한 96비트 Decimal · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10.22 ns</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · FFI 없음"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 임포트 0개"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT 라이선스"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood 스캔"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 및 MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="정확한 96비트 Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="표준 준수 검증 완료"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="프로덕션 · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">빠른 시작</a> ·
  <a href="#features">기능</a> ·
  <a href="../GUIDE.md">가이드</a> ·
  <a href="../ARCHITECTURE.md">아키텍처</a> ·
  <a href="#examples">예제</a> ·
  <a href="#benchmarks">벤치마크</a> ·
  <a href="../CONFORMANCE.md">표준 준수</a> ·
  <a href="#used-in-production">프로덕션</a> ·
  <a href="#compatibility">호환성</a> ·
  <a href="#roadmap">로드맵</a> ·
  <a href="#license">라이선스</a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="./README.es.md">Español</a> ·
  <a href="./README.zh-hans.md">简体中文</a> ·
  <a href="./README.hi.md">हिन्दी</a> ·
  <a href="./README.fr.md">Français</a> ·
  <a href="./README.de.md">Deutsch</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.pt-br.md">Português (Brasil)</a> ·
  <a href="./README.nl.md">Nederlands</a> ·
  <b>한국어</b> ·
  <a href="./README.pl.md">Polski</a> ·
  <a href="./README.it.md">Italiano</a> ·
  <a href="./README.ru.md">Русский</a> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>순수 Blood 0.0.26 · <code>std.Unsafe</code> 없음</sub></td>
    <td align="center" width="25%"><b>0 WASM 임포트</b><br><sub><code>338,190</code> B 전체 · <code>76,261</code> B 코어</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>복수형 224 · 166 통화 · 48 단위</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code>(<code>namespace i18n</code>)은 Blood <code>0.0.26</code>용 독립형 국제화 워크스페이스입니다. 코어 <code>pkg/i18n</code>은 인라인 <code>Copy</code> BCP 47 로캘, Unicode 18.0.0 BiDi 감지·격리, SHA-256 고정 오프라인 CLDR v48 데이터와 플러그형 <code>service i18n.DataProvider</code>, 범용 <code>MeasureUnit</code> / <code>DurationFormat</code> / 범위 / <code>DateSkeleton</code> / <code>*_to_parts</code>, SIMD ASCII 가속 순수 Blood UCA/CLDR <code>Collator</code>, 로캘별 대소문자 변환, 제로카피 UAX #29 단어·문장 세그멘터, 완전한 Unicode MessageFormat 2.0(LDML Part 9) 및 사용자 지정 <code>service i18n.Mf2Functions</code>, 사전 컴파일된 <code>CompiledCatalog</code>, 순수 대수적 이펙트 <code>service i18n.Localizer</code>, 의사 지역화, XSS 안전 HTML 렌더링, ARB/XLIFF 2.0/PO TMS 상호 운용 및 컴파일 타임 타입 안전 코드 생성 <code>i18n.gen</code>을 경계가 제한되고 HashDoS에 강한 <code>caps: []</code> 패키지에 담았으며, 4개의 선택적 동반 패키지(<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>)를 함께 제공합니다.</sub></p>

---

<a id="quick-start"></a>
## 30초 빠른 시작

`package.blood`에 `blood-i18n`을 추가하고 `blood pkg lock`으로 의존성을 잠급니다:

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

선택적 공식 동반 패키지는 동일한 워크스페이스 내 `pkg/i18n_*`에 위치합니다. `.Git`으로 `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`를 가져오는 하위 소비자는 루트 `grants:`에서 동반 및 전이적 권한·FFI 경계를 승인해야 합니다(`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`). 반면 코어 `i18n`은 `caps`와 `grants`가 모두 불필요합니다:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

`Catalog`를 한 번 컴파일하고 `Localizer.Catalog`로 `service i18n.Localizer`를 제공(또는 `Translator.from_compiled`로 대여)하여 카탈로그 복제 없이 자동 `<bdi>` 격리가 포함된 MF2 리치 HTML, 정확한 통화, 바이트 단위, RTL 검사를 수행하세요:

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
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE는 false, ar-SA / he는 true
}
```

---

<a id="features"></a>
## 주요 기능

| 영역 | 기능 | 모듈 |
|---|---|---|
| **CLDR v48 데이터 및 `DataProvider`** | SHA-256 고정 오프라인 CLDR `48.2.3` 테이블(경량 코어 `BakedProvider` + 제로카피 16섹션 `.bdat` v1 `BlobProvider.from_bytes`) 및 순수 `service i18n.DataProvider`(`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL 및 BiDi** | 인라인 `Copy` 하위 태그(`Language`, `Script`, `Region`), 정규 `-u-` 확장(`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` 폴백 체인, CLDR 예상 하위 태그·별칭, 37문자 RTL, 무할당 Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP 및 POSIX 협상** | 경계가 제한된 RFC 9110 `Accept-Language` 파서(정확한 1/1000 단위 `q`, `;q=0` 제외), RFC 4647 Lookup 및 Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` 감지. | `locale/negotiate.blood`, `i18n.blood` |
| **6형태 CLDR 복수형 및 범위** | 224개 기수, 108개 서수, 91개 복수형 범위 로캘에 대해 `PluralOperands`(`i`, `v`, `w`, `f`, `t`, `c`) 기반 `Zero`, `One`, `Two`, `Few`, `Many`, `Other` 규칙 제공. | `plural.blood`, `plural_operands.blood` |
| **완전한 MF2, 컴파일된 IR 및 `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, 사용자 지정 `:ns:func`(`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, 진단 `FormatResult`, 자동 `FSI`..`PDI` 및 `<bdi>` 격리, 사전 컴파일 `CompiledMessage`, XSS 안전 `html.Html`(17개 허용 태그). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **정확한 숫자, 166개 통화 및 범위** | 96비트 `decimal.Decimal` 서식(서구식 `3,3` 및 인도식 `3,2`), 5개 숫자 체계(`latn`, `arab`, `arabext`, `deva`, `beng`), 무할당 `*_into` 및 `parse_decimal`, 활성 ISO 4217 166개 통화 전체 + 255개 지역 기본값, `Standard`/`Accounting` 스타일, 현지화 범위 및 `format_*_to_parts`(`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **단위, 기간, 날짜, 스켈레톤 및 이름** | 8개 영역 CLDR `MeasureUnit`(48단위 + 복합 `Per`, `Short`/`Narrow`/`Long`), `DurationFormat`(`Long`/`Short`/`Narrow`/`Digital`), SI/IEC 바이트, `CalendarForm` 지원 `std.time` 날짜, CLDR `DateSkeleton`(`yMMMd`, `MMMEd`, `yQQQ`, `jm` 등), 날짜/시간 범위, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR 목록, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **정렬, 대소문자 변환 및 세그멘테이션** | 순수 Blood UCA 17.0.0 / CLDR 48.2 `Collator`(4단계 강도, 언어별 테일러링, 숫자 자연 정렬, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII 고속 경로), 로캘별 `to_upper`/`to_lower`/`to_title`(`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), 제로카피 UAX #29 `WordSegmenter`(`is_word_like`) + CLDR 억제 `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS 및 Audit v2** | 순수 `service i18n.Localizer`(`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` 예산 제한, `CompiledCatalog`, 제로-클론 `Translator`, ARB / XXE 안전 XLIFF 2.0 / Gettext `.po` 로더 및 내보내기(`KeyMetadata`, `PlaceholderType`), 그리고 `CatalogAudit` v2(`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON 및 SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **컴파일 타임 `i18n.gen` 코드 생성** | 순수 Blood(`caps: []`) 타입 안전 메시지 코드 생성기(`generate_from_catalog`, `generate_from_sources`)로 컴파일 타임에 키·인자 타입을 검증하는 무오류 `lexicon: true` 준수 함수를 생성하고 `blood lint --dead`로 미사용 키를 탐지합니다. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### 동반 패키지(`pkg/i18n_*`)

| 패키지 | 경로 및 `caps` | 기능 |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime`(`from_timestamp`, `Disambiguation` 규칙 지원 `from_civil`), `load_zone` / `load_zone_from_dir` TZif 로딩, 현지화된 시간대 표시 이름(`ZoneNameStyle`), MF2 `:time:zoned`(`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions`(`//` 오픈 리다이렉트 방지 URL 접두사, 쿠키, `Accept-Language`), `Content-Language` 및 `Vary` 병합, `HreflangLink` 태그, `with_request_translator` / `with_static_translator` / `handle_localized`(`RequestLocale` + `i18n.Translator` 전달) 및 `layer LocalizedHeadersApp`(라우트 핸들러 내 직접 `provide { i18n.Localizer.Catalog(...) }` 포함). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, C/FFI 없음) | `MessagePart` -> `ui.tokens.RichDoc` 변환(`RichStylePalette`), `ui.View` RTL 레이아웃 미러링(`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href`, `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | 강화된 ANSI SGR + OSC 8 렌더링(`parts_to_ansi`), `std.text.escape_term_hazards` 정화(`sanitize_terminal_text`), 엄격한 `sanitize_link_url`, `tui.View` RTL 도우미(`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## 실행 가능한 예제

모든 예제는 `./scripts/verify-examples.sh`를 통해 격리된 워크스페이스에서 검증되는 독립 실행형 Blood `0.0.26` 코드입니다:

```sh
./scripts/verify-examples.sh
```

| 예제 | 설명 |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | 범위가 지정된 `Translator`, JSON 카탈로그 로딩, 현지화된 메시지, `.EUR` 보조 단위, 바이트 크기, RTL 확인. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + 다중 선택자 `.match`, `{#bold}` / `{#link}` `MessagePart` 스팬, XSS `javascript:` URL 제거. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | 인도식 `3,2` 그룹화, `parse_decimal`(`de-DE`), `.Accounting` `USD`, 상대 시간 `yesterday`, 달력 날짜, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | 중첩 `Catalog.from_json` + 폴란드어 `MissingPluralBranch`를 탐지하는 `CatalogAudit`와 정상 4형태 카탈로그 비교. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`, `Localizer.Keys`를 활용한 `service i18n.Localizer`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `FunctionRegistry` 기반 사용자 지정 `:acme:badge` 및 자동 `<bdi>` 격리. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit`(`Per` 및 복수형 너비), `DurationFormat`, 통화/날짜 범위, `DateSkeleton`, `Collator`(`sv`, 숫자 정렬, `contains`), `tr`/`el`/`nl`/`de` 대소문자 변환, `WordSegmenter` 및 `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` 요청 협상(URL 접두사 + 쿠키 + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML 태그 및 `http.Router` 내 요청별 `Localizer`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `MemFs` 기반 `ZonedDateTime` TZif 로딩, DST 갭 현지 시각 해석, 현지화된 시간대 이름, 대표 도시 및 MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | `strict_audit_options`를 적용한 종단 간 `i18n.gen` 컴파일 타임 코드 생성 + ARB / XLIFF 2.0 / Gettext `.po` TMS 워크플로우. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui`(`RichDoc` + `ui.View` RTL 미러링 + 대화형 링크) 및 `i18n.tui`(강화된 ANSI SGR/OSC 8 + `tui.TestApp` + 터미널 위험 시퀀스 제거). |

---

<a id="benchmarks"></a>
## 측정된 성능

Apple Silicon에서 측정됨 (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| 벤치마크 | 워크로드 | 중앙값 (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII 고속 경로 (할당 0회) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 6형태 아랍어 + 슬로베니아어 + 리투아니아어 복수형 (할당 0회) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | 폴란드어 + 러시아어 + 프랑스어 기수 복수형 (할당 0회) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (할당 0회) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 복수형 + 범위 + 통화 + 월 | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` 인도식 `3,2` 그룹화 (할당 0회) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (할당 0회) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `de-DE`에서 `"1.234.567,89"` 대상 `parse_decimal` (할당 0회) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | 동아랍 숫자(`ar-SA`) 정규화 + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | 사전 컴파일 ICU1 복수형 + XSS 안전 HTML `*_into` (할당 0회) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | 제로-클론 `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` 폴백 (`es-MX` -> `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | 3개 BCP 47 로캘 태그 정규화 (`Copy` 하위 태그) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Long` + `Digital` 스타일 (할당 0회) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 사전 컴파일 MF2 `:datetime` + 자동 `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` 단순 + 복합 `Per` 단위 (할당 0회) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | 사전 컴파일 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | 현지화 통화 + 날짜 + 단위 `*_range_into` (할당 0회) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | 로캘별 `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | 인터프리트 ICU1 복수형 + XSS 안전 `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | 15개 로캘 대상 5개 항목 `Accept-Language` 협상 | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | 중첩 JSON 파싱 및 `SecureMap` 평탄화 | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | ARB 카탈로그 파싱 및 `@key` 메타데이터 추출 | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | 인터프리트 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + 테일러링, 할당 0회) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | 제로카피 UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` 카탈로그 파싱 | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 할당) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | 종단 간 `i18n.gen` ARB/XLIFF/PO 카탈로그 분석 및 코드 생성 | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## 프로덕션 사용 사례

[**Tiny Blood**](https://tinyblood.com/)는 프로덕션 환경에서 `blood-i18n`을 사용하여 **15개 언어**와 **180개 현지화된 서버 렌더링 HTML 라우트**에 걸쳐 무저장(zero-storage), 프라이버시 우선 이미지 압축 스튜디오 및 CLI를 구동합니다. HTTP `Accept-Language` 협상, 현지화된 API 오류 응답, 클라이언트 사전, CLDR 복수형, 바이트/숫자/통화 서식 지정을 단일 순수 Blood 코드베이스로 처리합니다.

---

<a id="compatibility"></a>
## 호환성 및 검증

- **툴체인 및 타겟:** Blood `0.0.26`용으로 빌드되었으며, 네이티브 macOS(Apple Silicon), Linux(`x86_64` / `aarch64`), Blood VM 및 기계적으로 검증된 0-임포트 `wasm32-unknown-unknown`(`338,190` (`76,261` core) B / `360,000` B 예산, `./scripts/verify-wasm.sh`)에서 검증되었습니다.
- **표준 준수:** 공식 Unicode MF2 WG 스위트(`LDML48.2`, **461/461** = **100.0%**, `0` 제외; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48(`48.2.3` / `release-48-2`: 기수 **6,153/6,153**, 서수 **1,174/1,174**, 범위 **441/441**, ISO 4217 **166/166**, 코어 숫자 기호 **37/37**, 코어 `likelySubtags` **452/452**), Unicode 18.0.0(`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`), 및 CLDR 48.2 / UCA 17.0.0 `CollationTest`(`blood test` 계층 표본 `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted, 업스트림 전체 `434,107/434,107`)에 대해 오프라인 기계 검증을 통과했습니다. [docs/CONFORMANCE.md](../CONFORMANCE.md)를 참고하세요.
- **보안 및 DoS 경계:** 오버플로 안전 연산(`a > limit || b > limit - a`)으로 입력 바이트, 중첩 깊이, 분기, 선언, 카탈로그 키, TMS/코드 생성 한도, `MAX_DATA_BLOB_BYTES`, 및 `std.SecureMap` `capacity_bytes`에 엄격한 상한을 적용하며, XXE 면역 XLIFF 2.0 파서와 동반 패키지 보안 제어로 보호됩니다. 자세한 내용은 [SECURITY.md](../../SECURITY.md)를 참고하세요.
- **검증 스위트:**

```sh
./scripts/gate.sh                      # 하네스, 아키텍처, 센서, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12개 예제, codegen, 0-임포트 wasm32
blood test --fuzz 10s --tag fuzz       # 34개 퍼징 대상에 대한 커버리지 기반 VM 퍼징
blood test --asan --skip-tag fuzz      # 네이티브 AddressSanitizer 스위트
blood test --ubsan --skip-tag fuzz     # 네이티브 UndefinedBehaviorSanitizer 스위트 (191/191)
blood bench --samples 10               # 통계적 마이크로벤치마크 (-O3)
```

---

<a id="roadmap"></a>
## 안정성 및 로드맵 (`v1.2.0`)

`blood-i18n` `v1.2.0`은 **Blood 공식 일급 표준 패키지 `pkg/i18n` 품질**을 제공합니다: `ensures` 계약이 적용된 동결된 SemVer `1.0` API, 100% `///` 문서화 커버리지(`750/750` `blood map --docs`), `lexicon: true` 및 `--dead` 경고 `0`건, SHA-256 고정 오프라인 CLDR v48 + MF2 WG 표준 준수, `i18n.gen` 컴파일 타임 타입 안전 코드 생성, ARB/XLIFF 2.0/PO TMS 상호 운용, 그리고 핵심 `pkg/i18n`을 엄격한 `caps: []`·0 임포트 WASM으로 유지하는 4개 동반 패키지(`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`)를 제공합니다.

> [!NOTE]
> **SemVer `1.0.0` 안정성 약속:** `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`의 공개 API는 모든 `1.x` 릴리스에서 [Semantic Versioning](https://semver.org/)을 따르며, 툴체인 고정은 Blood `0.0.x` 릴리스를 추적합니다. `1.0` 이후 방향은 [docs/ROADMAP.md](../ROADMAP.md)에서 확인하세요.

---

<a id="license"></a>
## 기여 및 라이선스

기여를 환영합니다. 풀 리퀘스트를 열기 전에 [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) 및 [CHANGELOG.md](../../CHANGELOG.md)를 읽어 주세요.

`blood-i18n`이 Blood 프로젝트에 도움이 되었다면 저장소에 스타를 누르거나 [GitHub에서 개발을 후원](https://github.com/sponsors/FernandoX7)해 주세요.

[MIT 라이선스](../../LICENSE)에 따라 배포됩니다.
