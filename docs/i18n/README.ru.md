<p align="center">
  <img src="../../assets/blood-i18n-mark.svg" alt="Эмблема blood-i18n" width="112" height="112">
</p>

<h1 align="center">blood-i18n</h1>

<p align="center">
  <b>Интернационализация и Unicode MessageFormat 2.0 на чистом Blood для нативных платформ и WebAssembly с 0 импортами</b><br>
  <i>Ноль FFI · Ноль <code>std.Unsafe</code> · <code>caps: []</code> · Точный 96-битный Decimal · CLDR v48 · Unicode 18.0.0 NFC · MF2 WG 461/461 (100%) · SIMD Collator 10.97 нс</i>
</p>

<p align="center">
  <a href="#compatibility"><img src="https://img.shields.io/badge/Blood-0.0.28-E11D48?style=flat" alt="Blood 0.0.28"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/caps%3A%20%5B%5D-Zero%20FFI-18181B?style=flat" alt="caps: [] · Ноль FFI"></a>
  <a href="#compatibility"><img src="https://img.shields.io/badge/WASM-0%20Imports-6366F1?style=flat" alt="WASM · 0 импортов"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-3B82F6?style=flat" alt="Лицензия MIT"></a>
  <a href="https://hol.org/registry/blood-lang/awesome-blood-i18n/trust?utm_source=hol_marketplace&amp;utm_medium=blood_badge&amp;utm_campaign=blood&amp;utm_content=awesome-blood-i18n&amp;utm_term=awesome_blood"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fblood%2Fawesome-blood-i18n&amp;style=flat" alt="Проверка HOL Blood"></a>
  <br>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/Unicode-CLDR%20v48%20%26%20MF2-7C3AED?style=flat" alt="Unicode CLDR v48 и MF2"></a>
  <a href="#features"><img src="https://img.shields.io/badge/Decimal-Exact%2096--bit-059669?style=flat" alt="Точный 96-битный Decimal"></a>
  <a href="../CONFORMANCE.md"><img src="https://img.shields.io/badge/MF2%20WG-461%2F461%20(100%25)-0284C7?style=flat" alt="MF2 WG 461/461 (100%)"></a>
  <a href="https://tinyblood.com/"><img src="https://img.shields.io/badge/Production-tinyblood.com-0D9488?style=flat" alt="В продакшене · tinyblood.com"></a>
</p>

<p align="center">
  <a href="#why-blood-i18n">Почему blood-i18n?</a> ·
  <a href="#quick-start">Быстрый старт</a> ·
  <a href="#features">Возможности</a> ·
  <a href="../GUIDE.md">Руководство</a> ·
  <a href="../ARCHITECTURE.md">Архитектура</a> ·
  <a href="#examples">Примеры</a> ·
  <a href="#benchmarks">Бенчмарки</a> ·
  <a href="../CONFORMANCE.md">Соответствие</a> ·
  <a href="#used-in-production">Продакшен</a> ·
  <a href="#compatibility">Совместимость</a> ·
  <a href="#roadmap">Стабильность</a> ·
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
    <td align="center" width="25%"><b>0 FFI · <code>caps: []</code></b><br><sub>Чистый Blood 0.0.28 · Ноль <code>std.Unsafe</code></sub></td>
    <td align="center" width="25%"><b>0 импортов WASM</b><br><sub><code>73 KB</code> ядро (<code>73,188</code> Б) · <code>333 KB</code> полный</sub></td>
    <td align="center" width="25%"><b>CLDR 48.2.3 · 100%</b><br><sub>224 плюрала · 166 валют · 48 единиц</sub></td>
    <td align="center" width="25%"><b>MF2 · NFC · UCA · UAX #29</b><br><sub>461/461 MF2 (100%) · 100% NFC/Регистр/Сегм./UCA</sub></td>
  </tr>
</table>

<p align="center"><sub>Автономное, проверенное в продакшене рабочее пространство интернационализации для Blood <code>0.0.28</code>: чистое ядро <code>caps: []</code> <code>pkg/i18n</code> (BCP 47, CLDR v48, точный <code>Decimal</code>, UCA/CLDR <code>Collator</code>, Unicode 18.0.0 NFC/BiDi/регистр/UAX #29, полный MF2, алгебраические эффекты, XSS-безопасный HTML, совместимость с TMS и типобезопасная кодогенерация <code>i18n.gen</code>) плюс 4 изолированных пакета-компаньона (<code>i18n.time</code>, <code>i18n.http</code>, <code>i18n.ui</code>, <code>i18n.tui</code>).</sub></p>

---

<a id="why-blood-i18n"></a>
## Почему `blood-i18n`?

| Преимущество | Проверенное инженерное доказательство |
|---|---|
| **Чистый Blood `caps: []` и WASM с 0 импортами** | Без многомегабайтных C++-биндингов ICU4C, ноль FFI и ноль `std.Unsafe`. С LTO tree-shaking минимальное ядро занимает **`73,188` Б** macOS / **`75,669` Б** Ubuntu CI (бюджет `<= 90 KB`), а полный интерактивный модуль: **`333,313` Б** macOS / **`342,277` Б** Ubuntu CI (бюджет `<= 360 KB`) при **`0` импортах хоста**. |
| **Точная 96-битная арифметика `Decimal`** | Все числа, проценты, единицы измерения и валюты ISO 4217 (все **166** активных валют, 0/2/3/4 знака) работают на точном `decimal.Decimal` и `std.i64.unsigned_abs` без погрешностей IEEE-754. |
| **Нативные алгебраические эффекты Blood** | Отделяйте бизнес-логику (`needs { i18n.Localizer }` с параметрами по умолчанию `service` в Blood `0.0.28`) от данных (`DataProvider.Baked` / zero-copy `DataProvider.Blob`), пользовательских `:ns:func` (`service Mf2Functions`) и QA-псевдолокализации (`Localizer.Pseudo(.EnXa \| .ArXb)`) без клонирования каталогов. |
| **Типобезопасность на этапе компиляции (`i18n.gen`)** | Компилируйте каталоги JSON, ARB, защищенный от XXE XLIFF 2.0 и Gettext `.po` в безотказные функции Blood: `blood check` отклоняет отсутствующие ключи и неверные типы, а `blood lint --dead` находит неиспользуемые переводы. |
| **100.0% соответствия официальным тестам Unicode** | **461/461 (100.0%, `0` исключений)** в официальном наборе Unicode MF2 WG `LDML48.2`, **100.0%** по Unicode 18.0.0 NFC на базе `std.text` (`1,452/1,452` в `blood test`, `20,171/20,171` полный набор, `900.3 нс`), **100.0%** по плюралам/валютам CLDR v48, `SpecialCasing`, UAX #29 Word/Sentence Break и UCA 17.0.0 `CollationTest` (`434,107/434,107`). |
| **Горячие пути быстрее 15 нс и ноль аллокаций** | **`10.97 нс`** SIMD ASCII `Collator`, **`12.65-14.44 нс`** 6-форменные/количественные плюралы, **`27.56 нс`** немецкий `parse_decimal` и **`34.19-37.85 нс`** индийские числа, `DataProvider.Baked` и валюты ISO 4217 (`-O3`), под защитой **`29`** проверок `@budget(max_heap_allocs: 0)`. |
| **Готовые пакеты `.bdat` в GitHub Releases** | Используйте компактные встроенные таблицы по умолчанию или скачайте проверенные по SHA-256 `cldr48-core.bdat` (`3.9 MiB`) и `cldr48-full.bdat` (`5.9 MiB`, 459 числовых локалей и 7 788 вероятных подтегов) + `SHA256SUMS.txt` из [GitHub Releases](https://github.com/FernandoX7/blood-i18n/releases) и подключите zero-copy через `BlobProvider.from_bytes`. |
| **Проверено в реальном продакшене** | Обеспечивает работу [**Tiny Blood**](https://tinyblood.com/) на **15 языках** и **180 локализованных серверных маршрутах** из единой кодовой базы на чистом Blood. |

---

<a id="quick-start"></a>
## Быстрый старт за 30 секунд

Добавьте `blood-i18n` в `package.blood` и зафиксируйте зависимости командой `blood pkg lock`:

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

Дополнительные официальные пакеты-компаньоны находятся в `pkg/i18n_*` того же workspace. Потребители `.Git`, подключающие `i18n.time`, `i18n.http`, `i18n.ui` или `i18n.tui`, разрешают транзитивные возможности и FFI в корневом `grants:` с явным `source: .Blood` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`), тогда как ядро `i18n` не требует ни `caps`, ни `grants`:

```blood
Dep { name: "i18n.time", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }, caps: [.Fs] }
Dep { name: "i18n.http", source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
Dep { name: "i18n.ui",   source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" } }
Dep { name: "i18n.tui",  source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }, caps: [.Env] }
```

Скомпилируйте `Catalog` один раз и передайте `service i18n.Localizer` через `Localizer.Catalog` (или заимствуйте через `Translator.from_compiled`), чтобы форматировать MF2 HTML с автоматической изоляцией `<bdi>`, точные валюты, размеры в байтах и проверки RTL без клонирования каталога и с параметрами по умолчанию `service` в Blood `0.0.28`:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#)?
let compiled = cat.compile()?

provide { i18n.Localizer.Catalog(de, compiled) } {
    let cta = i18n.Localizer.html("hero.cta", [i18n.arg_i64("n", 3i64)])?     // html.Html: cta.as_str() == "Speichere <strong>3 Dateien</strong>"
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)                   // параметр по умолчанию CurrencyOptions {}
    let size = i18n.Localizer.bytes(2_500_000u64)
    let rtl = i18n.Localizer.is_rtl()                                          // false для de-DE, true для ar-SA / he
}
```

Нужны все 459 числовых локалей CLDR и 7 788 вероятных подтегов? Скачайте `cldr48-core.bdat` / `cldr48-full.bdat` + `SHA256SUMS.txt` из GitHub Releases и загрузите zero-copy через `BlobProvider.from_bytes` -- см. [docs/GUIDE.md](../GUIDE.md#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning).

---

<a id="features"></a>
## Возможности

| Область | Функции | Модули |
|---|---|---|
| **Данные CLDR v48 и `DataProvider`** | Офлайн-таблицы CLDR `48.2.3` с SHA-256 (компактное ядро `BakedProvider` + zero-copy 16-секционные пакеты `.bdat` v1 `BlobProvider.from_bytes` в GitHub Releases) и чистый `service i18n.DataProvider` (`caps: []`). | `data/provider.blood`, `data/blob*.blood`, `data/cldr_*.blood`, `data/unicode_*.blood` |
| **BCP 47, RTL и BiDi** | Встроенные `Copy`-подтеги (`Language`, `Script`, `Region`), канонические `-u-`-расширения (`ca`, `co`, `hc`, `kb`, `kf`, `kn`, `ms`, `nu`), цепочки отката `NonEmptyVec`, вероятные подтеги и псевдонимы CLDR, 37 RTL-письменностей, безаллокационный Unicode 18.0.0 `TextDirection.detect`. | `locale/locale.blood`, `locale/subtag.blood`, `locale/extensions.blood`, `locale/bidi.blood`, `locale/locale_tables.blood` |
| **HTTP и POSIX согласование** | Ограниченный парсер RFC 9110 `Accept-Language` (`q` в точных тысячных, исключения `;q=0`), Lookup и Filtering по RFC 4647, чтение `LC_ALL` / `LC_MESSAGES` / `LANG`. | `locale/negotiate.blood`, `i18n.blood` |
| **6-форменные плюралы CLDR и диапазоны** | Точные количественные (224 локали), порядковые (108 локалей) и диапазонные (91 локаль) правила по `Zero`, `One`, `Two`, `Few`, `Many`, `Other` на `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`). | `plural.blood`, `plural_operands.blood` |
| **Полный MF2, IR и `<bdi>` HTML** | LDML Part 9 `.input`/`.local`/`.match`, `:number`/`:integer`/`:percent`/`:currency`/`:bytes`/`:date`/`:time`/`:datetime`/`:unit`/`:list`/`:offset`, свои `:ns:func` (`FunctionRegistry` и `service Mf2Functions`), `@attr`, диагностический `FormatResult`, автоизоляция `FSI`..`PDI` и `<bdi>`, предкомпилированный `CompiledMessage`, XSS-безопасный `html.Html` (17 разрешенных тегов). | `mf2/mf2*.blood`, `mf2/compiled*.blood`, `message_parts.blood`, `message.blood` |
| **Точные числа, 166 валют и диапазоны** | Форматирование 96-битного `decimal.Decimal` (западная `3,3` и индийская `3,2` группировка), 5 систем счисления (`latn`, `arab`, `arabext`, `deva`, `beng`), zero-alloc `*_into` и `parse_decimal`, все 166 активных валют ISO 4217 + 255 региональных значений, стили `Standard`/`Accounting`, диапазоны и `format_*_to_parts` (`NumberPart`). | `number/number*.blood`, `number/compact.blood`, `number/currency.blood`, `number/measure_range.blood`, `locale/locale_data.blood` |
| **Единицы, длительности, даты и имена** | 8-доменный CLDR `MeasureUnit` (48 единиц + составные `Per`, `Short`/`Narrow`/`Long`), `DurationFormat` (`Long`/`Short`/`Narrow`/`Digital`), байты SI/IEC, даты `std.time` с `CalendarForm`, CLDR `DateSkeleton` (`yMMMd`, `MMMEd`, `yQQQ`, `jm` и др.), диапазоны дат/времени, `DatePart`/`ListPart`, `RelativeStyle.Auto`, списки CLDR, `Intl.DisplayNames`. | `measure*.blood`, `units.blood`, `datetime/*.blood`, `list.blood`, `display_names.blood` |
| **Сортировка, NFC, регистр и сегментация** | Чистый Blood UCA 17.0.0 / CLDR 48.2 `Collator` (4 уровня, языковые правила, числовая сортировка, `sort_key_into`, `contains`, быстрый SIMD-путь `std.simd.u8x16`), Unicode 18.0.0 NFC на базе `std.text` (`is_nfc`/`normalize_nfc`/`normalize_nfc_into`, безаллокационный путь ASCII/`< U+0300`, `900.3 нс`, 100% `NormalizationTest.txt`), локалезависимые `to_upper`/`to_lower`/`to_title` (`tr`/`az`, `de`, `el`, `nl`, `lt`; 120/120 `SpecialCasing.txt`), и zero-copy UAX #29 `WordSegmenter` (`is_word_like`) + `SentenceSegmenter` с подавлением сокращений CLDR. | `collation/*.blood`, `text/normalize.blood`, `text/case_map.blood`, `text/word_segmenter.blood`, `text/sentence_segmenter.blood` |
| **`Localizer`, `Catalog`, TMS и Audit v2** | Чистый `service i18n.Localizer` с параметрами по умолчанию (`Catalog`, `CatalogWithProviders`, `CatalogWithFunctions`, `Static`, `StaticWithData`, `Keys`, `Pseudo` `en-XA`/`ar-XB`), `std.SecureMap` + бюджет `capacity_bytes`, `CompiledCatalog`, zero-clone `Translator`, парсеры/экспортеры ARB / XXE-защищенного XLIFF 2.0 / Gettext `.po` (`KeyMetadata`, `PlaceholderType`) и `CatalogAudit` v2 (`MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, `PlaceholderTypeMismatch`, JSON и SARIF `2.1.0`). | `catalog/localizer*.blood`, `catalog/pseudo.blood`, `catalog/catalog*.blood`, `catalog/compiled_catalog.blood`, `catalog/audit_report.blood`, `catalog/translator.blood` |
| **Кодогенерация `i18n.gen`** | Чистый Blood (`caps: []`) типобезопасный генератор функций сообщений (`generate_from_catalog`, `generate_from_sources`), чистый под `lexicon: true`, со статической проверкой ключей/типов и поиском мертвых ключей через `blood lint --dead`. | `gen/api.blood`, `gen/model.blood`, `gen/analyze.blood`, `gen/lower*.blood`, `gen/emit.blood`, `gen/naming.blood` |

### Пакеты-компаньоны (`pkg/i18n_*`)

| Пакет | Путь и `caps` | Возможности |
|---|---|---|
| **`i18n.time`** | `pkg/i18n_time/` (`[.Fs]`) | `ZonedDateTime` (`from_timestamp`, `from_civil` с `Disambiguation` для переходов DST), загрузка TZif `load_zone` / `load_zone_from_dir`, локализованные имена зон (`ZoneNameStyle`) и MF2 `:time:zoned` (`layer ZonedFunctions`). |
| **`i18n.http`** | `pkg/i18n_http/` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`) | `NegotiateOptions` (URL-префикс с защитой от open-redirect `//` и `/\`, cookie, `Accept-Language`), объединение `Content-Language` и `Vary`, теги `HreflangLink`, `with_request_translator` / `with_static_translator` / `handle_localized` и `layer LocalizedHeadersApp`. |
| **`i18n.ui`** | `pkg/i18n_ui/` (`[]`, ноль C/FFI) | Преобразование `MessagePart` в `ui.tokens.RichDoc` (`RichStylePalette`), зеркалирование RTL в `ui.View` (`mirror_insets`, `mirror_justify`, `apply_locale_a11y`), защищенные локализованные диалоги `ui.Alert` (`localized_alert`, `localizer_alert`), `safe_link_href` и `render_parts_interactive`. |
| **`i18n.tui`** | `pkg/i18n_tui/` (`[.Env]`) | Защищенный рендеринг ANSI SGR + OSC 8 (`parts_to_ansi`), очистка `std.text.escape_term_hazards` (`sanitize_terminal_text`), строгая `sanitize_link_url` и RTL-помощники для `tui.View` (`RichTheme`, `rtl_box`, `render_parts`). |

---

<a id="examples"></a>
## Запускаемые примеры

Каждый пример представляет собой самостоятельный код на Blood `0.0.28`, проверяемый в изолированном workspace скриптом `./scripts/verify-examples.sh`:

```sh
./scripts/verify-examples.sh
```

| Пример | Что демонстрирует |
|---|---|
| [`examples/01_quickstart.blood`](../../examples/01_quickstart.blood) | `Translator`, загрузка JSON-каталога, локализованные сообщения, минорные единицы `.EUR`, размеры в байтах, проверка RTL. |
| [`examples/02_http_negotiation.blood`](../../examples/02_http_negotiation.blood) | `parse_accept_language`, `negotiate_lookup`, `negotiate_filter`, `parse_posix_locale`, `detect_locale_from_vars`. |
| [`examples/03_mf2_rich_text.blood`](../../examples/03_mf2_rich_text.blood) | MF2 `.input` + многоселекторный `.match`, фрагменты `MessagePart` `{#bold}` / `{#link}`, XSS-фильтрация `javascript:` URL. |
| [`examples/04_numbers_currency_dates.blood`](../../examples/04_numbers_currency_dates.blood) | Индийская группировка `3,2`, `parse_decimal` (`de-DE`), `.Accounting` `USD`, относительное `yesterday`, дата, `DisplayNames`. |
| [`examples/05_json_catalog_audit.blood`](../../examples/05_json_catalog_audit.blood) | Вложенный `Catalog.from_json` + `CatalogAudit`, выявляющий `MissingPluralBranch` в польском против полного 4-форменного каталога. |
| [`examples/06_localizer_service_pseudo.blood`](../../examples/06_localizer_service_pseudo.blood) | `service i18n.Localizer` с `Localizer.Catalog`, параметрами по умолчанию `service` Blood `0.0.28`, `Localizer.Pseudo(.EnXa)` / `Localizer.Pseudo(.ArXb)` и `Localizer.Keys`. |
| [`examples/07_dataprovider_mf2_bidi.blood`](../../examples/07_dataprovider_mf2_bidi.blood) | `service i18n.DataProvider`, MF2 `:datetime` / `:unit` / `:list`, свой `:acme:badge` через `FunctionRegistry` и автоизоляция `<bdi>`. |
| [`examples/08_units_collation_casing_segments.blood`](../../examples/08_units_collation_casing_segments.blood) | CLDR `MeasureUnit` (`Per` и плюралы), `DurationFormat`, диапазоны валют/дат, `DateSkeleton`, `Collator` (`sv`, числовой, `contains`), регистр `tr`/`el`/`nl`/`de`, `WordSegmenter` и `SentenceSegmenter`. |
| [`examples/09_http_middleware.blood`](../../examples/09_http_middleware.blood) | Согласование запросов `i18n.http` (URL-префикс + cookie + `Accept-Language`), `Content-Language` / `Vary`, HTML-теги `hreflang` и по-запросный `Localizer` в `http.Router`. |
| [`examples/10_zoned_datetime.blood`](../../examples/10_zoned_datetime.blood) | `i18n.time` `ZonedDateTime` с загрузкой TZif через `MemFs`, разрешение переходов DST, локализованные имена зон, города и MF2 `:time:zoned`. |
| [`examples/11_i18n_gen_tms.blood`](../../examples/11_i18n_gen_tms.blood) | Полный цикл `i18n.gen` + ARB / XLIFF 2.0 / Gettext `.po` с `strict_audit_options`. |
| [`examples/12_ui_tui_rich_text.blood`](../../examples/12_ui_tui_rich_text.blood) | `i18n.ui` (`RichDoc` + зеркалирование RTL в `ui.View` + защищенный локализованный `ui.Alert` + интерактивные ссылки) и `i18n.tui` (защищенный ANSI SGR/OSC 8 + `tui.TestApp` + очистка терминала). |

---

<a id="benchmarks"></a>
## Измеренная производительность

Измерено на Apple Silicon (`blood bench --samples 10`, `v1.3.0`, Blood `0.0.28`, `-O3`, пик RSS `2.5-3.1 MiB`):

| Бенчмарк | Нагрузка | Медиана (нс/итер) | p95 (нс/итер) |
|---|---|---:|---:|
| `i18n.bench_collator_ascii_simd` | Быстрый путь ASCII SIMD `u8x16` в `Collator.compare` (0 аллок.) | `10.97` | `11.46` |
| `i18n.bench_plural_arabic_slovenian` | 6-форменные плюралы арабский + словенский + литовский (0 аллок.) | `12.65` | `16.67` |
| `i18n.bench_plural_cardinal` | Количественные плюралы польский + русский + французский (0 аллок.) | `14.44` | `16.49` |
| `i18n.bench_parse_decimal_de` | `parse_decimal` на `"1.234.567,89"` в `de-DE` (0 аллок.) | `27.56` | `30.61` |
| `i18n.bench_text_direction_detect` | Unicode 18.0.0 UAX #9 P2/P3 `TextDirection.detect` (0 аллок.) | `31.63` | `35.44` |
| `i18n.bench_format_number_indian` | `format_decimal_into` индийская группировка `3,2` (0 аллок.) | `34.19` | `34.43` |
| `i18n.bench_data_provider_baked` | `provide { DataProvider.Baked }` плюрал + диапазон + валюта + месяц | `34.61` | `36.53` |
| `i18n.bench_parse_decimal_arab` | Нормализация восточноарабских цифр (`ar-SA`) + `parse_decimal` | `36.58` | `39.45` |
| `i18n.bench_format_currency_decimal` | `format_currency_into` `Decimal` ISO 4217 (0 аллок.) | `37.85` | `40.47` |
| `i18n.bench_compiled_message_plural_html` | Предкомпилированный ICU1 плюрал + XSS-безопасный HTML `*_into` (0 аллок.) | `80.97` | `82.94` |
| `i18n.bench_translator_from_compiled` | Zero-clone `Translator.from_compiled` + `html_into` | `84.84` | `87.23` |
| `i18n.bench_locale_parse` | Канонизация 3 тегов BCP 47 (`Copy`-подтеги) | `111.5` | `112.9` |
| `i18n.bench_compiled_catalog_format_into` | Откат `CompiledCatalog` (`es-MX` -> `es`) + `html_into` | `121.1` | `123.0` |
| `i18n.bench_format_duration_into` | `format_duration_into` стили `Short` + `Digital` (0 аллок.) | `128.0` | `128.7` |
| `i18n.bench_format_date_skeleton_into` | `format_date_skeleton_into` (`yMMMdjm` + `yMMMM`) | `137.0` | `141.2` |
| `i18n.bench_localizer_catalog_html_into` | `provide { Localizer.Catalog }` + `Localizer.html_into` | `143.6` | `149.7` |
| `i18n.bench_compiled_mf2_datetime_bidi` | Предкомпилированный MF2 `:datetime` + авто `<bdi>` `html_into` | `152.1` | `157.2` |
| `i18n.bench_format_measure_into` | `format_measure_into` простые + составные `Per` единицы (0 аллок.) | `156.4` | `166.2` |
| `i18n.bench_compiled_mf2_match_markup` | Предкомпилированный MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `164.8` | `167.3` |
| `i18n.bench_format_ranges_into` | Локализованные диапазоны валют, дат и единиц `*_range_into` (0 аллок.) | `206.8` | `210.7` |
| `i18n.bench_case_map_locale_into` | Локалезависимые `to_upper_into`/`to_lower_into`/`to_title_into` (`tr`/`el`/`nl`) | `280.5` | `283.0` |
| `i18n.bench_format_message_plural_html` | Интерпретируемый ICU1 плюрал + XSS-безопасный `html.Html` | `330.7` | `332.9` |
| `i18n.bench_negotiate_lookup` | `Accept-Language` из 5 записей среди 15 локалей | `366.1` | `375.3` |
| `i18n.bench_catalog_from_json` | Разбор вложенного JSON и выравнивание в `SecureMap` | `748.3` | `756.4` |
| `i18n.bench_normalize_nfc_into` | Unicode 18.0.0 `normalize_nfc_into` через `std.text` UAX #15 (0 аллок.) | `900.3` | `940.1` |
| `i18n.bench_catalog_from_arb` | Разбор ARB-каталога + извлечение метаданных `@key` | `943.7` | `952.1` |
| `i18n.bench_mf2_match_markup` | Интерпретируемый MF2 `.input` + `.match` + `{#bold}` + `:bytes` | `1,194.9` | `1,222.5` |
| `i18n.bench_collator_unicode_sort_key_into` | UCA/CLDR `Collator.sort_key_into` (NFD + правила, 0 аллок.) | `1,404.6` | `1,434.2` |
| `i18n.bench_segmenter_word_sentence` | Zero-copy UAX #29 `WordSegmenter` + CLDR `SentenceSegmenter` | `1,456.2` | `1,677.2` |
| `i18n.bench_catalog_from_xliff_po` | Разбор каталогов XLIFF 2.0 + Gettext `.po` | `1,486.5` | `1,508.0` |
| `i18n.bench_i18n_gen_codegen` | Полный анализ и генерация `i18n.gen` из ARB/XLIFF/PO | `12,835` | `13,727` |

---

<a id="used-in-production"></a>
## Используется в продакшене

[**Tiny Blood**](https://tinyblood.com/) использует `blood-i18n` в продакшене для приватной студии сжатия изображений без хранения данных и CLI на **15 языках** и **180 локализованных серверных HTML-маршрутах**, обрабатывая HTTP `Accept-Language`, локализованные ошибки API, клиентские словари, плюралы CLDR и форматирование байтов, чисел и валют из одной кодовой базы на чистом Blood.

---

<a id="compatibility"></a>
## Совместимость и проверка

- **Тулчейн и цели:** Собрано для Blood `0.0.28`; проверено нативно на macOS (Apple Silicon), Linux (`x86_64` / `aarch64`), Blood VM и механически проверенном `wasm32-unknown-unknown` с 0 импортами (`73,188` Б macOS / `75,669` Б Ubuntu CI минимальное ядро при бюджете `90,000` Б; `333,313` Б macOS / `342,277` Б Ubuntu CI полная сборка при бюджете `360,000` Б через `./scripts/verify-wasm.sh`).
- **Соответствие стандартам:** Механически проверено офлайн по официальным наборам Unicode MessageFormat 2.0 WG (`LDML48.2`, **461/461** = **100.0%**, `0` исключений), Unicode 18.0.0 `NormalizationTest.txt` NFC (**1,452/1,452** в `blood test`, `20,171/20,171` полный), Unicode CLDR v48 (`48.2.3` / `release-48-2`: **6,153/6,153** количественные, **1,174/1,174** порядковые, **441/441** диапазоны, **166/166** валют ISO 4217, **37/37** базовых числовых символов, **452/452** базовых `likelySubtags`), Unicode 18.0.0 (`120/120` `SpecialCasing.txt`, `1,944/1,944` `WordBreakTest.txt`, `512/512` `SentenceBreakTest.txt`) и CLDR 48.2 / UCA 17.0.0 `CollationTest` (`3,000/3,000` Non-Ignorable + `3,000/3,000` Shifted в `blood test`, `434,107/434,107` полный); см. [docs/CONFORMANCE.md](../CONFORMANCE.md).
- **Безопасность и защита от DoS:** Строгие лимиты длины, глубины, ветвей, объявлений, ключей, TMS/codegen, `MAX_DATA_BLOB_BYTES` и `capacity_bytes` `std.SecureMap` с безопасной от переполнения арифметикой (`a > limit || b > limit - a`), защищенный от XXE парсер XLIFF 2.0 и усиленные пакеты-компаньоны (включая `localized_alert`/`localizer_alert`, гарантирующие инварианты `ui.Window.show_alert`); проверено на **35/35** 10-секундных VM-фаззерах (`837,930` тестов, `0` сбоев), `229/229` dev-тестах, `194/194` `--release --guard` / `--asan` / `--ubsan`, `29` стражах `@budget(max_heap_allocs: 0)`, `752/752` `pub`-элементах + `708/708` полях/вариантах/операциях (`scripts/arch_docs.py`) и `35/35` тестах сенсоров; см. [SECURITY.md](../../SECURITY.md).
- **Документация и набор проверок:** Изучите [docs/GUIDE.md](../GUIDE.md) и [docs/ARCHITECTURE.md](../ARCHITECTURE.md) или воспроизведите локально:

```sh
./scripts/gate.sh                      # 8-этапная проверка: harness, архитектура, сенсоры, cldrgen+conformancegen --check, check, lint --dead + lexicon, arch_docs, test, guard, 12 примеров + core/full/subset BDAT E2E, codegen, двойной 0-import wasm32
blood test --fuzz 10s --tag fuzz       # VM-фаззинг с покрытием по 35 целям
blood test --asan --skip-tag fuzz      # Нативный AddressSanitizer (194/194)
blood test --ubsan --skip-tag fuzz     # Нативный UndefinedBehaviorSanitizer (194/194)
blood bench --samples 10               # Статистические микробенчмарки (-O3, 31 тест)
```

---

<a id="roadmap"></a>
## Стабильность и дорожная карта (`v1.3.1`)

`blood-i18n` `v1.3.1` добавляет строгую проверку хостов URL в `scripts/markdown_links.py` (`35/35` тестов сенсоров, устраняя предупреждение CodeQL CWE-20) поверх полной поддержки **Blood `0.0.28`** (100% обратная совместимость SemVer с `v1.0.0`--`v1.3.0`): параметры по умолчанию в операциях `service` (`Localizer`, `localizer_*`, `Translator` и `DataProvider`), чистые `caps: []` защищенные построители локализованных `ui.Alert` в `i18n.ui`, и полную консолидацию Unicode 18.0.0 UAX #15 на базе `std.text` (`-30,069` Б дублирующих таблиц, ускорение `normalize_nfc_into` в **3.34x** до `900.3 нс`, уменьшение 0-импортного WASM до **`73,188` Б** macOS / **`75,669` Б** Linux минимальное ядро и **`333,313` Б** macOS / **`342,277` Б** Linux полный [`17,723` Б запаса на Linux]), с **461/461 (100.0%, `0` исключений)** по MF2 WG, автоматической публикацией `.bdat` + `SHA256SUMS.txt` в GitHub Releases, `752/752` `pub`-элементами + `708/708` полями/вариантами/операциями (`scripts/arch_docs.py`), `0` замечаний `lexicon: true` и `--dead`, `35/35` фаззерами и 4 защищенными пакетами-компаньонами (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`) при строго чистом `pkg/i18n` `caps: []`.

> [!NOTE]
> **Гарантия стабильности SemVer `1.0.0`:** Публичный API пакетов `i18n`, `i18n.gen`, `i18n.time`, `i18n.http`, `i18n.ui` и `i18n.tui` строго следует [Semantic Versioning](https://semver.org/) во всей ветке `1.x`, а версия компилятора синхронизируется с Blood `0.0.x`. Планы после `1.0` см. в [docs/ROADMAP.md](../ROADMAP.md).

---

<a id="license"></a>
## Вклад и лицензия

Мы рады новым участникам. Перед открытием pull request ознакомьтесь с [CONTRIBUTING.md](../../CONTRIBUTING.md), [CODE_OF_CONDUCT.md](../../CODE_OF_CONDUCT.md), [SECURITY.md](../../SECURITY.md), [docs/GUIDE.md](../GUIDE.md), [docs/ARCHITECTURE.md](../ARCHITECTURE.md), [docs/CONFORMANCE.md](../CONFORMANCE.md) и [CHANGELOG.md](../../CHANGELOG.md).

Если `blood-i18n` помогает вашему проекту на Blood, поставьте звезду репозиторию или [поддержите разработку на GitHub Sponsors](https://github.com/sponsors/FernandoX7).

Распространяется под [лицензией MIT](../../LICENSE).
