<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Эмблема blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Интернационализация на чистом Blood и Unicode MessageFormat 2.0 для нативных целей и WebAssembly</b><br>
  <i>Без FFI · Без <code>std.Unsafe</code> · <code>caps: []</code> · Точный 96-битный Decimal · CLDR v48 · UCA Collator · MF2 WG 461/461 (100%) · SIMD Collator 10,22 нс</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.26-E11D48?style=flat" alt="Blood 0.0.26"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Без FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 импортов"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Лицензия MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Проверка HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 и MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Точный 96-битный Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Conformance-Verified-0284C7?style=flat" alt="Соответствие стандартам подтверждено"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="Продакшен · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#quick-start">Быстрый старт</a> ·
  <a href="#features">Возможности</a> ·
  <a href="../GUIDE.md">Руководство</a> ·
  <a href="../ARCHITECTURE.md">Архитектура</a> ·
  <a href="#examples">Примеры</a> ·
  <a href="#benchmarks">Бенчмарки</a> ·
  <a href="../CONFORMANCE.md">Соответствие</a> ·
  <a href="#used-in-production">В продакшене</a> ·
  <a href="#compatibility">Совместимость</a> ·
  <a href="#roadmap">Дорожная карта</a> ·
  <a href="#license">Лицензия</a>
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
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.pl.md">Polski</a> ·
  <a href="./README.it.md">Italiano</a> ·
  <b>Русский</b> ·
  <a href="./README.tr.md">Türkçe</a> ·
  <a href="./README.id.md">Bahasa Indonesia</a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Чистый Blood 0.0.26 · Без <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 импортов WASM</b><br><sub><code>338,190</code> Б полный · <code>76,261</code> Б ядро</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 множ. · 166 валют · 48 единиц</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Case/Break/UCA</sub></td>
  </tr>
</table>

<p align="center"><sub><code>blood-i18n</code> (<code>namespace i18n</code>): автономное рабочее пространство интернационализации для Blood <code>0.0.26</code>. Ядро <code>pkg/i18n</code> объединяет встроенные <code>Copy</code>-подтеги BCP 47, определение и изоляцию BiDi Unicode 18.0.0, офлайн-данные CLDR v48 с SHA-256 и подключаемым <code>service i18n.DataProvider</code>, универсальные <code>MeasureUnit</code> / <code>DurationFormat</code> / диапазоны / <code>DateSkeleton</code> / <code>*_to_parts</code>, чистый Blood UCA/CLDR <code>Collator</code> с SIMD ASCII-ускорением, регистровые преобразования с учетом локали, безаллокационные сегментаторы UAX #29, полный Unicode MessageFormat 2.0 (LDML Часть 9) с <code>service i18n.Mf2Functions</code>, предкомпилированный <code>CompiledCatalog</code>, чистый алгебраический эффект <code>service i18n.Localizer</code>, псевдолокализацию, защиту HTML от XSS, поддержку TMS-форматов ARB/XLIFF 2.0/PO и типобезопасную кодогенерацию <code>i18n.gen</code> на этапе компиляции в ограниченном и устойчивом к HashDoS пакете с <code>caps: []</code>, дополненном 4 опциональными пакетами-компаньонами (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="quick-start"></a>
## Быстрый старт за 30 секунд

Добавьте `blood-i18n` в `package.blood` и зафиксируйте зависимости командой `blood pkg lock`:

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

Дополнительные официальные пакеты-компаньоны находятся в `pkg/i18n_*` в том же рабочем пространстве. Потребители `.Git`, подключающие `i18n.time`, `i18n.http`, `i18n.ui` или `i18n.tui`, должны авторизовать права и транзитивные FFI-зависимости в корневом `grants:` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), тогда как ядро `i18n` не требует ни `caps`, ни `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.2.0", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Скомпилируйте `Catalog` один раз и подключите `service i18n.Localizer` через `Localizer.Catalog` (или заимствуйте через `Translator.from_compiled`), чтобы форматировать HTML на базе MF2 с автоматической `<bdi>`-изоляцией, точные суммы валют, размеры в байтах и проверять RTL без клонирования каталога:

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
    let rtl = i18n.Localizer.is_rtl()                                          // false для de-DE, true для ar-SA / he
}
```

---

<a id="features"></a>
## Возможности

| Область | Функциональность | Модули |
|---|---|---|
| **Данные CLDR v48 и `DataProvider`** | Офлайн-таблицы CLDR `48.2.3`, закрепленные по SHA-256 (компактное ядро `BakedProvider` + 16-секционные бинарные пакеты `.bdat` v1 без копирования `BlobProvider.from_bytes`), и чистый `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL и BiDi** | Встроенные `Copy`-подтеги (`Language`, `Script`, `Region`), канонические `-u-`-расширения (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), цепочки отката `NonEmptyVec`, вероятные подтеги и псевдонимы CLDR, RTL для 37 письменностей, безаллокационное `TextDirection.detect` Unicode 18.0.0. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **Согласование HTTP и POSIX** | Ограниченный парсер RFC 9110 `Accept-Language` (`q` с точностью до тысячных, исключения `;q=0`), RFC 4647 Lookup и Filtering, определение `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-формные правила и диапазоны CLDR** | Точные количественные (224 локали), порядковые (108 локалей) и диапазонные (91 локаль) правила множественного числа (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) по операндам `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Полный MF2, IR и `<bdi>` HTML** | LDML Часть 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, пользовательские `:ns:func` (`FunctionRegistry` и `service Mf2Functions`), `@attr`, диагностический `FormatResult`, автоизоляция `FSI`..`PDI` и `<bdi>`, предкомпилированный `CompiledMessage`, XSS-безопасный `html.Html` (17 разрешенных тегов). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Точные числа, 166 валют и диапазоны** | Форматирование 96-битного `decimal.Decimal` (западная `3,3` и индийская `3,2` группировка), 5 систем счисления (`latn`, `arab`, `arabext`, `deva`, `beng`), безаллокационные `*_into` и `parse_decimal`, все 166 активных валют ISO 4217 + 255 регионов по умолчанию, стили `Standard`/`Accounting`, локализованные диапазоны и `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/currency.blood`, `locale/locale_data.blood` |
| **Единицы, длительности, даты и скелеты** | 8-доменный CLDR `MeasureUnit` (48 единиц + составные `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), байты SI/IEC, даты `std.time` с `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` и др.), диапазоны дат/времени, `DatePart`/`ListPart`, `RelativeStyle.Auto`, списки CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Сопоставление, регистр и сегментация** | Чистый Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 уровня, языковые настройки, числовая сортировка, `sort_key_into`, `contains`, быстрый SIMD-путь `std.simd.u8x16`), локалезависимые `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), и zero-copy UAX #29 `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` с исключениями CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS и Audit v2** | Чистый `service i18n.Localizer` (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + бюджет `capacity_bytes`, `CompiledCatalog`, дескриптор `Translator` без клонирования, загрузчики и экспортеры ARB / XXE-устойчивого XLIFF 2.0 / Gettext `.po` (`KeyMetadata`, `PlaceholderType`), а также `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON и SARIF `2.1.0`). | `catalog/localizer.blood`, `catalog/pseudo.blood`, `catalog/catalog.blood`, `catalog/catalog_{arb,xliff*,po*,meta,types}.blood`, `catalog/compiled_catalog.blood`, `catalog/catalog_audit.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Кодогенерация `i18n.gen`** | Типобезопасный генератор кода сообщений на чистом Blood (`caps: []`) (`generate_from_catalog`, `generate_from_sources`), создающий безотказные функции, чистые для `lexicon: true`, со статической проверкой ключей/типов и выявлением неиспользуемых ключей через `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Пакеты-компаньоны (`pkg/i18n_*`)

| Пакет | Путь и `caps` | Возможности |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` с правилами `Disambiguation`), загрузка TZif `load_zone` / `load_zone_from_dir`, локализованные названия зон (`ZoneNameStyle`) и MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (URL-префикс с защитой от open-redirect `//`, cookie, `Accept-Language`), слияние `Content-Language` и `Vary`, теги `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` (передающие `RequestLocale` + `i18n.Translator`) и `layer LocalizedHeadersApp` (а также `provide { i18n.Localizer.Catalog(...) }` непосредственно в обработчиках маршрутов). |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, ноль C/FFI) | Преобразование `MessagePart` в `ui.tokens.RichDoc` (`RichStylePalette`), RTL-зеркалирование макета `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), `safe_link_href` и `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Защищенный рендеринг ANSI SGR + OSC 8 (`parts_to_ansi`), очистка `std.text.escape_term_hazards` (`sanitize_terminal_text`), строгий `sanitize_link_url` и RTL-утилиты `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Исполняемые примеры

Каждый пример представляет собой автономный код на Blood `0.0.26`, проверяемый в изолированном рабочем пространстве скриптом `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Пример | Что демонстрирует |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | Ограниченный контекст `Translator`, загрузка JSON-каталога, локализованные сообщения, минорные единицы `.EUR`, размеры в байтах, проверка RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + многоселекторный `.match`, фрагменты `{#bold}` / `{#link}` `MessagePart`, очистка XSS-ссылок `javascript:`. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Индийская группировка `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, относительное `yesterday`, календарная дата, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Вложенный `Catalog.from_json` + `CatalogAudit`, выявляющий польский `MissingPluralBranch`, в сравнении с корректным 4-формным каталогом. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` со слоями `Localizer.Catalog`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` и `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, пользовательский `:acme:badge` через `FunctionRegistry` и автоизоляция `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` и множ. число), `DurationFormat`, диапазоны валют/дат, `DateSkeleton`, `Collator` (`sv`, числовой, `contains`), регистр `tr`/`el`/`nl`/`de`, `WordSegmenter` и `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Согласование запросов `i18n.http` (URL-префикс + cookie + `Accept-Language`), `Content-Language` / `Vary`, HTML-теги `hreflang` и `Localizer` на запрос в `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `ZonedDateTime` из `i18n.time`: загрузка TZif через `MemFs`, разрешение разрывов DST, локализованные названия зон, города и MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Сквозной сценарий кодогенерации `i18n.gen` + форматов TMS ARB / XLIFF 2.0 / Gettext `.po` со `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + RTL-зеркалирование `ui.View` + интерактивные ссылки) и `i18n.tui` (защищенный ANSI SGR/OSC 8 + `tui.TestApp` + очистка угроз терминала). |

---

<a id="benchmarks"></a>
## Измеренная производительность

Измерено на Apple Silicon (`blood bench --samples 10`, Blood `0.0.26`, `-O3`):

| Бенчмарк | Нагрузка | Медиана (нс/итер) | p95 (нс/итер) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | `Collator.compare` быстрый путь ASCII SIMD `u8x16` (0 аллокаций) | `10.22` | `10.65` |
| `i18n.bench_plural_arabic_slovenian` | 6-формное множественное число: арабский + словенский + литовский (0 аллокаций) | `11.65` | `12.01` |
| `i18n.bench_plural_cardinal` | Количественное множественное число: польский + русский + французский (0 аллокаций) | `14.17` | `14.65` |
| `i18n.bench_text_direction_detect` | `TextDirection.detect` Unicode 18.0.0 UAX #9 P2/P3 (0 аллокаций) | `23.96` | `25.55` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` множественное + диапазон + валюта + месяц | `29.24` | `30.45` |
| `i18n.bench_format_number_indian` | `format_decimal_into` с индийской группировкой `3,2` (0 аллокаций) | `33.12` | `34.69` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` для ISO 4217 `Decimal` (0 аллокаций) | `37.85` | `39.14` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` для `"1.234.567,89"` в `de-DE` (0 аллокаций) | `39.46` | `39.71` |
| `i18n.bench_parse_decimal_arab` | Нормализация восточноарабских цифр (`ar-SA`) + `parse_decimal` | `47.39` | `48.89` |
| `i18n.bench_compiled_message_plural_html` | Предкомпилированное множественное число ICU1 + безопасный HTML `*_into` (0 аллокаций) | `83.08` | `94.45` |
| `i18n.bench_translator_from_compiled` | Безклоновый `Translator.from_compiled` + `html_into` | `88.47` | `89.30` |
| `i18n.bench_compiled_catalog_format_into` | Откат `CompiledCatalog` (`es-MX` к `es`) + `html_into` | `116.5` | `117.5` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `117.6` | `121.2` |
| `i18n.bench_locale_parse` | Канонизация 3 тегов локали BCP 47 (`Copy`-подтеги) | `120.4` | `128.2` |
| `i18n.bench_format_duration_into` | `format_duration_into` стили `Long` + `Digital` (0 аллокаций) | `125.9` | `133.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMd`, `MMMEd`, `yQQQ`, `jm`) | `135.9` | `139.6` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Предкомпилированный MF2 `:datetime` + автоматический `<bdi>` `html_into` | `147.4` | `149.0` |
| `i18n.bench_format_measure_into` | `format_measure_into` простые + составные `Per` единицы (0 аллокаций) | `151.6` | `153.0` |
| `i18n.bench_compiled_mf2_match_markup` | Предкомпилированный MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `165.2` | `199.1` |
| `i18n.bench_format_ranges_into` | Локализованные диапазоны валют, дат и единиц `*_range_into` (0 аллокаций) | `210.5` | `223.8` |
| `i18n.bench_case_map_locale_into` | Локалезависимые `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `262.1` | `267.7` |
| `i18n.bench_format_message_plural_html` | Интерпретируемое множественное число ICU1 + безопасный `html.Html` | `327.6` | `338.8` |
| `i18n.bench_negotiate_lookup` | Заголовок `Accept-Language` из 5 записей среди 15 локалей | `358.6` | `361.6` |
| `i18n.bench_catalog_from_json` | Разбор вложенного JSON и выравнивание в `SecureMap` | `690.5` | `716.9` |
| `i18n.bench_catalog_from_arb` | Разбор каталога ARB + извлечение метаданных `@key` | `919.3` | `939.5` |
| `i18n.bench_mf2_match_markup` | Интерпретируемый MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,106.0` | `1,114.3` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + настройки, 0 аллокаций) | `1,267.4` | `1,284.4` |
| `i18n.bench_segmenter_word_sentence` | Zero-copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,423.2` | `1,490.1` |
| `i18n.bench_catalog_from_xliff_po` | Разбор каталогов XLIFF 2.0 + Gettext `.po` | `1,497.4` | `1,514.9` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` (ASCII/QC + NFD + CCC + Hangul, 0 аллокаций) | `2,832.4` | `2,966.4` |
| `i18n.bench_i18n_gen_codegen` | Сквозной анализ и генерация кода `i18n.gen` (ARB/XLIFF/PO) | `11,976` | `12,186` |

---

<a id="used-in-production"></a>
## Используется в продакшене

[**Tiny Blood**](https://tinyblood.com/) использует `blood-i18n` в продакшене для работы студии сжатия изображений и CLI без сохранения файлов и с приоритетом приватности на **15 языках** и **180 локализованных маршрутах серверного рендеринга HTML**. Единая кодовая база на чистом Blood обеспечивает согласование HTTP `Accept-Language`, локализованные ошибки API, клиентские словари, правила множественного числа CLDR и форматирование байтов, чисел и валют.

---

<a id="compatibility"></a>
## Совместимость и проверка

- **Инструментарий и платформы:** Собрано для Blood `0.0.26`; проверено нативно на macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), в виртуальной машине Blood VM и для механически подтвержденной цели `wasm32-unknown-unknown` с 0 импортов (`338,190` (`76,261` core) Б / бюджет `360,000` Б через `./scripts/verify-wasm.sh`).
- **Соответствие стандартам:** Механически проверено офлайн по официальным наборам тестов Unicode MF2 WG (`LDML48.2`, **461/461** = **100.0%**, `0` исключений; Unicode 18.0.0 `NormalizationTest.txt` NFC `1,452/1,452` / `20,171/20,171`), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** количественных, **1,174/1,174** порядковых, **441/441** диапазонов, **166/166** валют ISO 4217, **37/37** базовых числовых символов, **452/452** базовых `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) и CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted в `blood test`, `434,107/434,107` всего); см. [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Безопасность и ограничения DoS:** Жесткие лимиты на объем входных байтов, глубину вложенности, количество ветвей, объявлений, ключей каталога, TMS/кодогенерации, `MAX_DATA_BLOB_BYTES` и `capacity_bytes` `std.SecureMap` обеспечиваются арифметикой, защищенной от переполнения (`a > limit || b > limit - a`), а также XXE-устойчивым парсером XLIFF 2.0 и средствами защиты пакетов-компаньонов; подробности в [SECURITY.md](../../SECURITY.md).
- **Набор проверок:**

```sh
./scripts/gate.sh                      # Harness, архитектура, сенсоры, cldrgen+conformancegen --check, check, lint --dead + lexicon, test, guard, 12 примеров, codegen, wasm32 с 0 импортов
blood test --fuzz 10s --tag fuzz       # Фаззинг в VM с управлением по покрытию по 34 целям
blood test --asan --skip-tag fuzz      # Нативный набор тестов AddressSanitizer
blood test --ubsan --skip-tag fuzz     # Нативный набор тестов UndefinedBehaviorSanitizer (191/191)
blood bench --samples 10               # Статистические микробенчмарки (-O3)
```

---

<a id="roadmap"></a>
## Стабильность и дорожная карта (`v1.2.0`)

`blood-i18n` `v1.2.0` обеспечивает **уровень официального стандартного пакета `pkg/i18n` для Blood**: замороженный SemVer `1.0` API с контрактами `ensures`, 100% покрытие doc-комментариями `///` (`750/750` `blood map --docs`), `0` замечаний `lexicon: true` и `--dead`, офлайн-проверку соответствия CLDR v48 и MF2 WG с SHA-256, типобезопасную кодогенерацию `i18n.gen`, поддержку TMS ARB/XLIFF 2.0/PO и 4 опциональных пакета-компаньона (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) при строго чистом ядре `pkg/i18n` (`caps: []`, 0 импортов WASM).

> [!NOTE]
> **Гарантия стабильности SemVer `1.0.0`:** Публичный API пакетов `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` и `i18n.tui` следует [Semantic Versioning](https://semver.org/) для всех релизов `1.x`, а версии инструментария отслеживают Blood `0.0.x`. Направление развития после `1.0` описано в [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Участие и лицензия

Мы рады новым участникам. Перед отправкой pull request ознакомьтесь с [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) и [CHANGELOG.md](../../CHANGELOG.md).

Если `blood-i18n` помогает вашему проекту на Blood, поставьте звезду репозиторию или [поддержите разработку на GitHub Sponsors](https://github.com/sponsors/FernandoX7).

Распространяется по [лицензии MIT](../../LICENSE).
