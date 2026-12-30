<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="blood-i18n 엠블럼" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>네이티브 및 0-임포트 WebAssembly를 위한 순수 Blood 국제화 &amp; Unicode MessageFormat 2.0</b><br>
  <i>제로 FFI · 제로 <code>std.Unsafe</code> · <code>caps: []</code> · 정확한 96비트 Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · 10.97 ns SIMD Collator</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · 제로 FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 임포트"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="MIT 라이선스"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="HOL Blood 스캔"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 & MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="정확한 96비트 Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="프로덕션 · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">왜 blood-i18n인가?</a> ·
  <a href="#quick-start">빠른 시작</a> ·
  <a href="#features">기능</a> ·
  <a href="../GUIDE.md">가이드</a> ·
  <a href="../ARCHITECTURE.md">아키텍처</a> ·
  <a href="#examples">예제</a> ·
  <a href="#benchmarks">벤치마크</a> ·
  <a href="../CONFORMANCE.md">표준 준수</a> ·
  <a href="#used-in-production">프로덕션</a> ·
  <a href="#compatibility">호환성</a> ·
  <a href="#roadmap">안정성</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>순수 Blood 0.0.28 · 제로 <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 WASM 임포트</b><br><sub><code>73 KB</code> 코어 (<code>73,188</code> B) · <code>333 KB</code> 풀</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 복수형 · 166 통화 · 48 단위</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/대소문자/분할/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Blood <code>0.0.28</code>을 위한 자체 완결형·프로덕션 검증 국제화 워크스페이스: 순수 <code>caps: []</code> 코어 <code>pkg/i18n</code>(BCP 47, CLDR v48, 정확한 <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/대소문자/UAX #29, 완전한 MF2, 대수적 효과, XSS 안전 HTML, TMS 상호운용, 컴파일 타임 타입 안전 <code>i18n.gen</code> 코드 생성)과 격리된 4개의 공식 확장 패키지(<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>)로 구성됩니다.</sub></p>

---

<a id="why-blood-i18n"></a>
## 왜 `blood-i18n`인가요?

| 핵심 차별점 | 검증된 엔지니어링 근거 |
|---|---|
| **순수 Blood `caps: []` &amp; 0-임포트 WASM** | 수 MB의 C++ ICU4C 바인딩 없음, 제로 FFI, 제로 `std.Unsafe`. LTO 트리 셰이킹으로 최소 코어 **`73,188` B**(macOS) / **`75,669` B**(Ubuntu CI, 예산 `<= 90 KB`), 전체 대화형 프로브 **`333,313` B**(macOS) / **`342,277` B**(Ubuntu CI, 예산 `<= 360 KB`)로 **호스트 임포트 `0`** 달성. |
| **정확한 96비트 `Decimal` 연산** | 모든 숫자, 백분율, 측정 단위 및 ISO 4217 통화(활성 **166**개 전 통화, 소수점 0/2/3/4자리)를 정확한 `decimal.Decimal`과 `std.i64.unsigned_abs`로 처리하여 IEEE-754 부동소수점 오차 제거. |
| **Blood 네이티브 대수적 효과(Effects)** | 비즈니스 로직(Blood `0.0.28` `service` 기본 매개변수 지원 `needs { i18n.Localizer }`)을 데이터 계층(`DataProvider.Baked` / 제로카피 `DataProvider.Blob`), 커스텀 `:ns:func`(`service Mf2Functions`), QA 의사현지화(`Localizer.Pseudo(.EnXa \| .ArXb)`)와 카탈로그 복제 없이 분리. |
| **컴파일 타임 타입 안전성 (`i18n.gen`)** | JSON, ARB, XXE 방어 XLIFF 2.0, Gettext `.po` 카탈로그를 무오류 Blood 함수로 컴파일하여 `blood check`가 누락 키·잘못된 인자 타입을 차단하고 `blood lint --dead`가 미사용 키를 자동 탐지. |
| **100.0% 공식 Unicode 표준 준수** | 공식 Unicode MF2 WG `LDML48.2` **461/461 (100.0%, 제외 `0`)**, `std.text` 기반 Unicode 18.0.0 NFC **100.0%**(`blood test` `1,452/1,452`, 전체 업스트림 `20,171/20,171`, `900.3 ns`), CLDR v48 복수형/통화, `SpecialCasing`, UAX #29 단어/문장 분할, UCA 17.0.0 `CollationTest`(`434,107/434,107`) 모두 **100.0%**. |
| **15 ns 미만 핫패스 &amp; 제로 할당 라이터** | **`10.97 ns`** SIMD ASCII `Collator`, **`12.65-14.44 ns`** 6형식/기수 복수형, **`27.56 ns`** 독일어 `parse_decimal`, **`34.19-37.85 ns`** 인도식 숫자, `DataProvider.Baked` 및 ISO 4217 통화(`-O3`), **`29`**개 `@budget(max_heap_allocs: 0)` 가드로 보장. |
| **사전 빌드된 GitHub Release `.bdat` 팩** | 기본적으로 경량 내장 코어를 사용하거나 [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases)에서 SHA-256 검증된 `cldr48-core.bdat`(`3.9 MiB`)·`cldr48-full.bdat`(`5.9 MiB`, 459개 숫자 로케일 &amp; 7,788개 추정 서브태그) + `SHA256SUMS.txt`를 받아 `BlobProvider.from_bytes`로 제로카피 마운트. |
| **프로덕션 규모 실증** | 단일 순수 Blood 코드베이스로 [**Tiny Blood**](https://tinyblood.com/)의 **15개 언어**와 **180개 서버 렌더링 현지화 라우트**를 운영 중. |

---

<a id="quick-start"></a>
## 30초 빠른 시작

`package.blood`에 `blood-i18n`을 추가하고 `blood pkg lock`으로 의존성을 잠급니다:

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

선택형 공식 확장 패키지는 같은 워크스페이스의 `pkg/i18n_*`에 있습니다. `.Git`을 통해 `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`를 가져오는 경우 루트 `grants:`에 명시적 `source: .Blood`와 함께 전이적 권한과 FFI 엣지를 승인해야 합니다(`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`). 반면 코어 `i18n`은 `caps`와 `grants`가 전혀 필요 없습니다:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

`Catalog`를 한 번 컴파일하고 `Localizer.Catalog`로 `service i18n.Localizer`를 제공(또는 `Translator.from_compiled`로 대여)하면 카탈로그 복제 없이 Blood `0.0.28` `service` 기본 매개변수와 함께 자동 `<bdi>` 격리 MF2 HTML, 정확한 통화, 바이트 단위, RTL 검사를 수행할 수 있습니다:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // 기본 매개변수 CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // de-DE는 false, ar-SA / he는 true
}
```

전체 459개 CLDR 숫자 로케일과 7,788개 추정 서브태그가 필요하다면 GitHub Releases에서 `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt`를 내려받아 `BlobProvider.from_bytes`로 제로카피 마운트하세요. 자세한 내용은 [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning)를 참조하세요.

---

<a id="features"></a>
## 주요 기능

| 영역 | 기능 | 모듈 |
|---|---|---|
| **CLDR v48 데이터 &amp; `DataProvider`** | 오프라인 SHA-256 고정 CLDR `48.2.3` 테이블(경량 코어 `BakedProvider` + GitHub Releases 배포 제로카피 16섹션 `BlobProvider.from_bytes` `.bdat` v1 팩) 및 순수 `service i18n.DataProvider`(`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL &amp; BiDi** | 인라인 `Copy` 서브태그(`Language`, `Script`, `Region`), 정규 `-u-` 확장(`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), `NonEmptyVec` 폴백 체인, CLDR 추정 서브태그 &amp; 별칭, 37개 문자 RTL, 제로 할당 Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP &amp; POSIX 협상** | 크기 제한 RFC 9110 `Accept-Language` 파서(정확한 천분율 `q`, `;q=0` 제외), RFC 4647 Lookup &amp; Filtering, `LC_ALL` / `LC_MESSAGES` / `LANG` 감지. | `locale/negotiate.blood`, `i18n.blood` |
| **6형식 CLDR 복수형 &amp; 범위** | `PluralOperands`(`i`, `v`, `w`, `f`, `t`, `c`) 기반 정확한 기수(224 언어), 서수(108 언어), 복수형 범위(91 언어) 규칙(`Zero`, `One`, `Two`, `Few`, `Many`, `Other`). | `plural.blood`, `plural_operands.blood` |
| **완전한 MF2, 컴파일 IR &amp; `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, 커스텀 `:ns:func`(`FunctionRegistry` &amp; `service Mf2Functions`), `@attr`, 진단 `FormatResult`, 자동 `FSI`..`PDI` &amp; `<bdi>` 격리, 사전 컴파일 `CompiledMessage`, XSS 안전 `html.Html`(허용 17태그). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **정확한 숫자, 166 통화 &amp; 범위** | 96비트 `decimal.Decimal` 서식(서구 `3,3` &amp; 인도 `3,2` 그룹화), 5개 숫자 체계(`latn`, `arab`, `arabext`, `deva`, `beng`), 제로 할당 `*_into` &amp; `parse_decimal`, 활성 166개 ISO 4217 통화 + 255 지역 기본값, `Standard`/`Accounting` 스타일, 현지화 범위 및 `format_*_to_parts`(`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **단위, 기간, 날짜, 스켈레톤 &amp; 이름** | 8개 도메인 CLDR `MeasureUnit`(48 단위 + 복합 `Per`, `Short`/`Narrow`/`Long`), `DurationFormat`(`Long`/`Short`/`Narrow`/`Digital`), SI/IEC 바이트, `CalendarForm` 지원 `std.time` 날짜, CLDR `DateSkeleton`(`yMMMd`, `MMMEd`, `yQQQ`, `jm` 등), 날짜/시간 범위, `DatePart`/`ListPart`, `RelativeStyle.Auto`, CLDR 목록, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **정렬, NFC, 대소문자 &amp; 분할** | 순수 Blood UCA 17.0.0 / CLDR 48.2 `Collator`(4단계 강도, 언어별 테일러링, 숫자 정렬, `sort_key_into`, `contains`, `std.simd.u8x16` ASCII 패스트 패스), `std.text` 기반 Unicode 18.0.0 NFC(`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, 제로 할당 ASCII/`< U+0300` 패스트 패스, `900.3 ns`, 100% `NormalizationTest.txt`), 로케일 인식 `to_upper`/`to_lower`/`to_title`(`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), 제로카피 UAX #29 `WordSegmenter`(`is_word_like`) + CLDR 약어 억제 `SentenceSegmenter`. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS &amp; Audit v2** | 기본 매개변수 지원 순수 `service i18n.Localizer`(`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + `capacity_bytes` 예산, `CompiledCatalog`, 제로클론 `Translator`, ARB / XXE 방어 XLIFF 2.0 / Gettext `.po` 로더·내보내기(`KeyMetadata`, `PlaceholderType`), `CatalogAudit` v2(`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON &amp; SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **컴파일 타임 `i18n.gen` 코드 생성** | 순수 Blood(`caps: []`) 타입 안전 메시지 코드 생성기(`generate_from_catalog`, `generate_from_sources`)로 `lexicon: true` 준수 무오류 함수를 생성하고 `blood lint --dead`로 미사용 키를 검출. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### 확장 패키지 (`pkg/i18n_*`)

| 패키지 | 경로 &amp; `caps` | 기능 |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime`(`from_timestamp`, DST 갭/중복용 `Disambiguation` 지원 `from_civil`), `load_zone` / `load_zone_from_dir` TZif 로딩, 현지화 시간대 이름(`ZoneNameStyle`), MF2 `:time:zoned`(`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions`(`//` 및 `/\` 오픈 리다이렉트 방어 URL 접두사, 쿠키, `Accept-Language`), `Content-Language` &amp; `Vary` 헤더 병합, `HreflangLink` 태그, `with_request_translator` / `with_static_translator` / `handle_localized`, `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, 제로 C/FFI) | `MessagePart`에서 `ui.tokens.RichDoc`(`RichStylePalette`) 변환, `ui.View` RTL 레이아웃 미러링(`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), 강화된 현지화 `ui.Alert`(`localized_alert`, `localizer_alert`), `safe_link_href`, `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | 강화된 ANSI SGR + OSC 8 렌더링(`parts_to_ansi`), `std.text.escape_term_hazards` 터미널 정화(`sanitize_terminal_text`), 엄격한 `sanitize_link_url`, `tui.View` RTL 헬퍼(`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## 실행 가능한 예제

모든 예제는 독립 실행형 Blood `0.0.28` 코드로 `./scripts/verify-examples.sh`가 격리된 워크스페이스에서 검증합니다:

```sh
./scripts/verify-examples.sh
```

| 예제 | 데모 내용 |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | 스코프 `Translator`, JSON 카탈로그 로딩, 현지화 메시지, `.EUR` 소단위, 바이트 크기, RTL 확인. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + 다중 셀렉터 `.match`, `{#bold}` / `{#link}` `MessagePart` 스팬, `javascript:` XSS URL 제거. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | 인도식 `3,2` 그룹화, `parse_decimal`(`de-DE`), `.Accounting` `USD`, 상대 시간 `yesterday`, 날짜, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | 중첩 `Catalog.from_json` + `CatalogAudit`로 폴란드어 `MissingPluralBranch` 탐지 vs 완전한 4형식 카탈로그. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `Localizer.Catalog`, Blood `0.0.28` `service` 기본 매개변수, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)`, `Localizer.Keys`와 함께하는 `service i18n.Localizer`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, `FunctionRegistry` 기반 `:acme:badge`, 자동 `<bdi>` 격리. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit`(`Per` 및 복수형), `DurationFormat`, 통화/날짜 범위, `DateSkeleton`, `Collator`(`sv`, 숫자, `contains`), `tr`/`el`/`nl`/`de` 대소문자, `WordSegmenter` &amp; `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | `i18n.http` 요청 협상(URL 접두사 + 쿠키 + `Accept-Language`), `Content-Language` / `Vary`, `hreflang` HTML 태그, `http.Router` 요청별 `Localizer`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` `MemFs` TZif 로딩, DST 갭 해석, 현지화 시간대 이름, 대표 도시, MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | 엔드투엔드 `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` TMS 워크플로 및 `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui`(`RichDoc` + `ui.View` RTL 미러링 + 강화된 현지화 `ui.Alert` + 인터랙티브 링크) 및 `i18n.tui`(강화 ANSI SGR/OSC 8 + `tui.TestApp` + 터미널 위험 문자 정화). |

---

<a id="benchmarks"></a>
## 측정 성능

Apple Silicon에서 측정(`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, 피크 RSS `2.5-3.1 MiB`):

| 벤치마크 | 워크로드 | 중앙값 (ns/iter) | p95 (ns/iter) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` SIMD `u8x16` ASCII 패스트 패스 (0 할당) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6형식 아랍어 + 슬로베니아어 + 리투아니아어 복수형 (0 할당) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | 폴란드어 + 러시아어 + 프랑스어 기수 복수형 (0 할당) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `de-DE`에서 `"1.234.567,89"` `parse_decimal` (0 할당) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 할당) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` 인도식 `3,2` 그룹화 (0 할당) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` 복수형 + 범위 + 통화 + 월 | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | 동아랍 숫자(`ar-SA`) 정규화 + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` ISO 4217 `Decimal` (0 할당) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | 사전 컴파일 ICU1 복수형 + XSS 안전 HTML `*_into` (0 할당) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | 제로클론 `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | 3개 BCP 47 로케일 태그 정규화(`Copy` 서브태그) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | `CompiledCatalog` 폴백(`es-MX` -> `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` `Short` + `Digital` 스타일 (0 할당) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into`(`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | 사전 컴파일 MF2 `:datetime` + 자동 `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` 단일 + 복합 `Per` 단위 (0 할당) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | 사전 컴파일 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | 현지화 통화 + 날짜 + 단위 `*_range_into` (0 할당) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | 로케일 인식 `to_upper_into`/`to_lower_into`/`to_title_into`(`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | 인터프리트 ICU1 복수형 + XSS 안전 `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | 15개 로케일 대상 5항목 `Accept-Language` 매칭 | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | 중첩 JSON 카탈로그 파싱 &amp; `SecureMap` 평탄화 | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into`(`std.text` UAX #15, 0 할당) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | ARB 카탈로그 파싱 + `@key` 메타데이터 추출 | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | 인터프리트 MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into`(NFD + 테일러링, 0 할당) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | 제로카피 UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | XLIFF 2.0 + Gettext `.po` 카탈로그 파싱 | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | 엔드투엔드 `i18n.gen` ARB/XLIFF/PO 분석 &amp; 코드 생성 | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## 프로덕션 사용 사례

[**Tiny Blood**](https://tinyblood.com/)는 프로덕션 환경에서 `blood-i18n`을 사용하여 개인정보 중심의 무저장 이미지 압축 스튜디오 및 CLI를 **15개 언어**와 **180개 서버 렌더링 현지화 HTML 라우트**로 운영하며, 단일 순수 Blood 코드베이스에서 HTTP `Accept-Language` 협상, 현지화 API 오류, 클라이언트 사전, CLDR 복수형, 바이트/숫자/통화 포맷팅을 처리합니다.

---

<a id="compatibility"></a>
## 호환성 및 검증

- **툴체인 및 타깃:** Blood `0.0.28`용으로 빌드; 네이티브 macOS(Apple Silicon), Linux(`x86_64` / `aarch64`), Blood VM 및 기계 검증된 0-임포트 `wasm32-unknown-unknown`(최소 코어 `73,188` B macOS / `75,669` B Ubuntu CI vs `90,000` B 예산, 전체 프로브 `333,313` B macOS / `342,277` B Ubuntu CI vs `360,000` B 예산, `./scripts/verify-wasm.sh`)에서 검증 완료.
- **표준 준수:** 공식 Unicode MessageFormat 2.0 WG(`LDML48.2`, **461/461** = **100.0%**, 제외 `0`), Unicode 18.0.0 `NormalizationTest.txt` NFC(`blood test` **1,452/1,452**, 전체 `20,171/20,171`), Unicode CLDR v48(`48.2.3` / `release-48-2`: **6,153/6,153** 기수, **1,174/1,174** 서수, **441/441** 복수형 범위, **166/166** ISO 4217 통화, **37/37** 핵심 숫자 기호, **452/452** 핵심 `likelySubtags`), Unicode 18.0.0(`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`), CLDR 48.2 / UCA 17.0.0 `CollationTest`(`blood test` `3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted, 전체 `434,107/434,107`) 오프라인 기계 검증 완료. [docs/CONFORMANCE.md](../CONFORMANCE.md) 참조.
- **보안 및 DoS 상한:** 오버플로 안전 산술(`a > limit || b > limit - a`)로 입력 바이트, 중첩 깊이, 분기, 선언, 키, TMS/codegen, `MAX_DATA_BLOB_BYTES`, `std.SecureMap` `capacity_bytes` 상한을 적용하며 XXE 방어 XLIFF 2.0 파서와 강화된 확장 패키지(`ui.Window.show_alert` 불변식을 만족하는 `localized_alert`/`localizer_alert` 포함)를 제공. **35/35** 10초 VM 퍼저(`837,930` 케이스, `0` 트랩), `229/229` dev 테스트, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29`개 `@budget(max_heap_allocs: 0)` 가드, `752/752` `pub` 항목 + `708/708` 필드/변형/연산(`scripts/arch_docs.py`), `35/35` 센서 테스트 통과. [SECURITY.md](../../SECURITY.md) 참조.
- **문서 및 검증 스위트:** [docs/GUIDE.md](../GUIDE.md)와 [docs/ARCHITECTURE.md](../ARCHITECTURE.md)를 읽거나 로컬에서 재현하세요:

```sh
./scripts/gate.sh                      # 8단계 게이트: 하네스, 아키텍처, 센서, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 예제 + core/full/subset BDAT E2E, codegen, 듀얼 0-임포트 wasm32
blood test --fuzz 10s --tag fuzz       # 35개 대상 커버리지 기반 VM 퍼징
blood test --asan --skip-tag fuzz      # 네이티브 AddressSanitizer 스위트 (194/194)
blood test --ubsan --skip-tag fuzz     # 네이티브 UndefinedBehaviorSanitizer 스위트 (194/194)
blood bench --samples 10               # 통계 마이크로벤치마크 (-O3, 31개)
```

---

<a id="roadmap"></a>
## 안정성 및 로드맵 (`v1.3.1`)

`blood-i18n` `v1.3.1`은 완전한 **Blood `0.0.28`** 지원(`v1.0.0`--`v1.3.0`과 100% SemVer 하위 호환) 위에 `scripts/markdown_links.py`의 강화된 URL 호스트 검증(`35/35` 센서 테스트, CodeQL CWE-20 해결)을 더했습니다: `Localizer`·`localizer_*`·`Translator`·`DataProvider`의 `service` 기본 매개변수, `i18n.ui`의 순수 `caps: []` 강화 현지화 `ui.Alert` 빌더, `std.text` 기반 Unicode 18.0.0 UAX #15 완전 통합으로 중복 테이블 `30,069` B 제거 및 `normalize_nfc_into` **3.34배 가속**(`900.3 ns`), 0-임포트 WASM 축소(**`73,188` B** macOS / **`75,669` B** Linux 최소 코어, **`333,313` B** macOS / **`342,277` B** Linux 풀 [`17,723` B Linux 여유]), 공식 MF2 WG **461/461 (100.0%, 제외 `0`)**, GitHub Releases 자동 `.bdat` + `SHA256SUMS.txt` 배포, `752/752` `pub` 항목 + `708/708` 필드/변형/연산(`scripts/arch_docs.py`), `0` `lexicon: true` &amp; `--dead` 경고, `35/35` 퍼저 및 4개 확장 패키지(`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`)를 순수 `pkg/i18n` `caps: []`로 유지합니다.

> [!NOTE]
> **SemVer `1.0.0` 안정성 약속:** `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`의 공개 API는 모든 `1.x` 릴리스에서 [Semantic Versioning](https://semver.org/)을 따르며, 툴체인 핀은 업스트림 Blood `0.0.x` 릴리스를 추적합니다. `1.0` 이후 방향은 [docs/ROADMAP.md](../ROADMAP.md)를 참조하세요.

---

<a id="license"></a>
## 기여 및 라이선스

기여를 환영합니다. Pull Request를 열기 전에 [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md), [CHANGELOG.md](../../CHANGELOG.md)를 읽어주세요.

`blood-i18n`이 Blood 프로젝트에 도움이 되었다면 저장소에 스타를 누르거나 [GitHub Sponsors에서 개발 후원](https://github.com/sponsors/FernandoX7)을 고려해 주세요.

[MIT 라이선스](../../LICENSE)로 배포됩니다.
