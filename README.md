# blood-i18n

Production-grade, pure-Blood internationalization and localization library (`namespace i18n`) built for Blood `0.0.25`.

- **Zero FFI, Zero `unsafe`, `caps: []`:** Runs identically on native macOS/Linux, the Blood VM, and mechanically verified 0-import `wasm32-unknown-unknown`.
- **Unicode MessageFormat 2.0 (LDML Part 9) + Rich Markup:** Genuine `.input`, `.local`, multi-selector `.match`, inline typed formatters (`:number`, `:integer`, `:decimal`, `:percent`, `:currency`, `:bytes`, `:compact`, `:ordinal`), framework-agnostic `MessagePart` spans (`pkg/ui`, `pkg/tui`, `pkg/html`), and XSS-safe allowlisted `html.Html` output, plus 100% backwards-compatible ICU1 syntax.
- **Exact Base-10 Arithmetic:** Built on Blood's first-party `decimal` (`96-bit Decimal`) for locale-aware number formatting, zero-allocation `parse_decimal`, and ISO 4217 currency formatting, `std.time` for civil dates/times, `std.json.Cursor` for bounded JSON catalog loading, and `html` for sealed XSS-safe rendering.
- **Global CLDR v48 Coverage:** RTL directionality (`TextDirection.Ltr` / `Rtl`), all 6 CLDR plural categories (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) across 28+ languages including Arabic, Hebrew, Welsh, Slovenian, and Lithuanian, `Intl.DisplayNames`, and CLDR plural branch completeness auditing.
- **DoS & Overflow Hardened:** Strict length, item, branch, key, and nesting caps verified by 8 coverage-guided VM fuzz targets, `pkg/verify` property/differential/mutation proofs, `@budget(max_heap_allocs: 0)` guards, and AddressSanitizer.

## Installation

Add `blood-i18n` as a locked `.Git` dependency in `package.blood`:

```blood
Package {
    name: "my_app"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.2.0" }
        }
    ]
}
```

Then run `blood pkg lock`. Because `i18n` declares `caps: []`, it requires no capability grants and compiles cleanly into pure libraries and 0-import WebAssembly modules out of the box.

## Feature Overview

### 1. Ergonomic Scoped `Translator` Handle (`translator.blood`)

Bind a resolved `Locale` and `Catalog` once and format messages, rich markup parts, XSS-safe HTML, numbers, currencies, bytes, dates, relative times, lists, and display names without repeating `locale`:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let cat = i18n.Catalog.from_json(en, en, r#"{"hero": {"cta": "Save {#bold}{$pct :percent}{/bold} on {$name}"}}"#)?
cat.merge_json(de, r#"{"hero": {"cta": "Spare {#bold}{$pct :percent}{/bold} bei {$name}"}}"#)?

let tr = i18n.Translator.new(de, cat)
assert !tr.is_rtl()
assert tr.html("hero.cta", [i18n.arg_i64("pct", 40i64), i18n.arg_str("name", "Pro")])?.as_str()
    == "Spare <strong>40\u{00A0}%</strong> bei Pro"
assert tr.currency_minor(1999i64, .EUR, i18n.CurrencyOptions.default()) == "19,99\u{00A0}€"
assert tr.relative(-1i64, .Day, .Auto) == "gestern"
assert tr.language_name(i18n.Locale.parse("ja")?) == "Japanisch"
assert tr.parse_decimal("1.234,56")? == decimal.Decimal.parse("1234.56")?
```

### 2. True Unicode MessageFormat 2.0 & Rich Inline Markup (`mf2.blood`, `mf2_eval.blood`, `message_parts.blood`)

`format_message`, `format_message_parts`, `format_message_html`, `validate_template`, and `extract_placeholders` automatically dispatch to MF2 when a template uses `.input`, `.local`, `.match`, `{$var}`, or `{#tag}` (or call `format_mf2`, `format_mf2_parts`, `format_mf2_html` directly):

```blood
let en = i18n.Locale.parse("en-US")?
let tpl = r#".input {$count :number}
.match $gender $count
female 0 {{She has no files}}
female one {{She has {#bold}{$count} file{/bold}}}
female * {{She has {#bold}{$count} files{/bold} ({$size :bytes})}}
* * {{They have {$count} files}}"#

let args = [
    i18n.arg_str("gender", "female"),
    i18n.arg_i64("count", 3i64),
    i18n.arg_u64("size", 2_500_000u64),
]
assert i18n.format_mf2(en, tpl, args)? == "She has 3 files (2.5\u{00A0}MB)"
assert i18n.format_mf2_html(en, tpl, args)?.as_str() == "She has <strong>3 files</strong> (2.5\u{00A0}MB)"

// Structured MessagePart segments work cleanly with pkg/ui, pkg/tui, and pkg/html:
let parts = i18n.format_mf2_parts(en, r#"Read {#link href=$url}docs{/link}"#, [i18n.arg_str("url", "https://blood-lang.org")])?
assert parts.len() == 4u64
```

Upgraded ICU1 templates also support inline typed formatters (`{price, currency, USD}`, `{pct, number, percent}`, `{size, bytes}`) with 100% `v0.1.0` backwards compatibility.

### 3. BCP 47 Locale Tags, RTL Directionality & POSIX Detection (`locale.blood`, `i18n.blood`)

Strict parser, case normalizer (`ll-Ssss-RR`), legacy alias resolver (`iw` -> `he`, `in` -> `id`, `zh-CN` -> `zh-Hans-CN`, `pt_BR` -> `pt-BR`), CLDR likely subtags (`add_likely_subtags` / `minimize`), Open Graph locales, URL slugs, fallback chains, RTL detection (`direction()`, `is_rtl()`), and POSIX locale detection:

```blood
assert i18n.Locale.parse("ar-SA")?.is_rtl()
assert i18n.Locale.parse("he")?.direction() == .Rtl
assert !i18n.Locale.parse("ar-Latn")?.is_rtl()
assert i18n.Locale.parse("az-IR")?.is_rtl()
assert i18n.parse_posix_locale("de_DE.UTF-8")?.to_bcp47() == "de-DE"
```

### 4. RFC 4647 Language Negotiation (`negotiate.blood`)

Bounded RFC 9110 `Accept-Language` parser (exact fixed-point `0..=1000` quality values, `;q=0` exclusions, `*` wildcard, malformed-entry resilience) with RFC 4647 Lookup and Filtering:

```blood
let supported = [i18n.Locale.parse("en")?, i18n.Locale.parse("es")?, i18n.Locale.parse("zh-Hans")?, i18n.Locale.parse("pt-BR")?]
let best = i18n.negotiate_lookup("zh-CN, es-MX;q=0.8, en;q=0.5", supported, supported[0u64])
assert best.to_bcp47() == "zh-Hans"
```

### 5. All 6 Unicode CLDR v48 Plural Categories (`plural.blood`, `plural_operands.blood`)

Exact cardinal and ordinal plural rules across all 6 CLDR categories (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) using `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) for 28+ languages including Arabic (`ar`), Hebrew (`he`), Welsh (`cy` cardinal & ordinal), Slovenian (`sl`), Lithuanian (`lt`), Polish, Russian, Ukrainian, Czech, Romanian, Romance, Germanic, Indic, and East Asian locales:

```blood
assert i18n.plural_cardinal_i64(i18n.Locale.parse("ar")?, 0i64) == .Zero
assert i18n.plural_cardinal_i64(i18n.Locale.parse("ar")?, 2i64) == .Two
assert i18n.plural_cardinal_i64(i18n.Locale.parse("ar")?, 7i64) == .Few
assert i18n.plural_cardinal_i64(i18n.Locale.parse("ar")?, 15i64) == .Many
assert i18n.plural_cardinal_i64(i18n.Locale.parse("sl")?, 102i64) == .Two
assert i18n.plural_ordinal_i64(i18n.Locale.parse("cy")?, 6i64) == .Many
```

### 6. Numbers, Locale-Aware Parsing, Currencies & DisplayNames (`number.blood`, `number_parse.blood`, `currency.blood`, `display_names.blood`)

- Western `3,3` and Indian `3,2` grouping, zero-allocation `*_into` writers, zero-allocation `parse_decimal` (`"1.234,56"` in `de-DE`, `"1 234,56"` / `"1\u{202F}234,56"` in `fr-FR`, `"12,34,567.89"` in `hi-IN`).
- 39 ISO 4217 currencies (0, 2, and 3 minor units), `Standard` vs `Accounting` negative layouts, `Symbol` / `NarrowSymbol` / `Code`.
- `Intl.DisplayNames`: `endonym` (`ja -> "日本語"`, `ar -> "العربية"`, `pt-BR -> "Português (Brasil)"`), `language_name`, `region_name`, and `currency_name`.

### 7. Units, Civil Date/Time, Extended Relative Time, Lists & JSON Catalog Audit

- Byte sizes (`Decimal` SI and `Binary` IEC), `MP`, `px`, dimensions, `ms`, `dB`, `MP/s` with `\u{00A0}` glue.
- Civil `std.time.{Date,TimeOfDay,DateTime}` formatting plus `RelativeUnit.{Second,Minute,Hour,Day,Week,Month,Year}` with `RelativeStyle.{Always,Auto}` (`"yesterday"`, `"gestern"`, `"hier"`, `"昨日"`, `"ayer"`, `"last week"`, `"next year"`).
- Nested JSON catalog loading (`Catalog.from_json`, `Catalog.merge_json`) and `CatalogAudit` with `AuditOptions { check_plural_branches: true }` flagging missing CLDR plural categories (`AuditIssueKind.MissingPluralBranch`) across Polish, Russian, Arabic, and MF2 `.match` templates.

## Verification & Benchmarks

Run the full verification, fuzzing, sanitizer, and benchmark suites:

```sh
./scripts/gate.sh
blood test --fuzz 10s --tag fuzz
blood test --asan --skip-tag fuzz
blood bench --samples 5
```

Measured on Apple Silicon (`blood 0.0.25`, `-O3`, 5 samples):

- `plural_cardinal` (Polish + Russian + French combined): `10.53 ns/iter` (0 heap allocs)
- `plural_arabic_slovenian` (Arabic 6-category + Slovenian + Lithuanian): `11.13 ns/iter` (0 heap allocs)
- `parse_decimal` (`"1.234.567,89"` in `de-DE`): `33.29 ns/iter` (0 heap allocs)
- `format_decimal_into` (Indian 3,2 grouping): `34.41 ns/iter` (0 heap allocs)
- `format_currency_into` (ISO 4217 exact Decimal): `50.18 ns/iter` (0 heap allocs)
- `Locale.parse` (3 BCP 47 tags): `160.7 ns/iter`
- `format_message_html` (ICU1 plural + XSS escaping): `380.6 ns/iter`
- `negotiate_lookup` (5-entry header across 15 locales): `529.0 ns/iter`
- `Catalog.from_json` (nested JSON catalog parse + flatten): `616.7 ns/iter`
- `format_mf2_html` (Unicode MF2 `.input` + `.match` + `{#bold}` + `:bytes` + HTML): `831.7 ns/iter`

## License

MIT (see [LICENSE](LICENSE)). Dual-license friendly for Apache-2.0 consumers.
