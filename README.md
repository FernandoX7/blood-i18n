# blood-i18n

Production-grade, pure-Blood internationalization and localization library (`namespace i18n`) for Blood `0.0.23`.

- **Zero FFI, Zero `unsafe`, `caps: []`:** Runs identically on native macOS/Linux, the Blood VM, and 0-import `wasm32-unknown-unknown`.
- **Exact Base-10 Arithmetic:** Built on Blood's first-party `decimal` (`96-bit Decimal`) for currency and fixed-point formatting, `std.time` for civil dates/times, and `html` for XSS-safe sealed `html.Html` message rendering.
- **DoS & Overflow Hardened:** Strict length, item, branch, and nesting caps with overflow-safe bounds checks and coverage-guided VM fuzzing.

## Installation

Add `blood-i18n` as a locked `.Git` dependency in `package.blood`:

```blood
Package {
    name: "my_app"
    deps: [
        Dep {
            name: "i18n"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v0.1.0" }
        }
    ]
}
```

Then run `blood pkg lock`. Because `i18n` declares `caps: []`, it requires no capability grants and works inside pure libraries and WebAssembly targets out of the box.

## Feature Overview

### 1. BCP 47 / RFC 5646 Locale Tags (`locale.blood`)

Strict parser, case normalizer (`ll-Ssss-RR`), legacy alias resolver (`iw` -> `he`, `in` -> `id`, `zh-CN` -> `zh-Hans-CN`, `zh-SG` -> `zh-Hans-SG`, `pt_BR` -> `pt-BR`), CLDR likely subtags (`add_likely_subtags` / `minimize`), Open Graph locales, URL slugs, fallback chains, and POSIX locale detection (`parse_posix_locale`, `detect_locale_from_vars`, `detect_env_locale` in `i18n.blood`):

```blood
let loc = i18n.Locale.parse("pt_br")?
assert loc.to_bcp47() == "pt-BR"
assert loc.to_og_locale() == "pt_BR"
assert loc.to_url_slug() == "pt-br"

let zh = i18n.Locale.parse("zh-CN")?
assert zh.to_bcp47() == "zh-Hans-CN"
assert zh.fallback_chain().len() == 3u64 // [zh-Hans-CN, zh-Hans, zh]

// POSIX locale parsing & POSIX.1 precedence (LC_ALL -> LC_MESSAGES -> LANG):
assert i18n.parse_posix_locale("de_DE.UTF-8")?.to_bcp47() == "de-DE"
assert i18n.detect_locale_from_vars(.Some("C"), .None, .Some("ja_JP.UTF-8")).is_none()

// Optional OS environment detection (requires `std.sys.Env` only at caller):
// let env_loc = i18n.detect_env_locale(std.sys.Env.snapshot())
```

### 2. RFC 4647 Language Negotiation (`negotiate.blood`)

Bounded RFC 9110 `Accept-Language` parser (exact fixed-point `0..=1000` quality values, `;q=0` exclusions, `*` wildcard, malformed-entry resilience) with RFC 4647 Lookup and Filtering:

```blood
let supported = [i18n.Locale.parse("en")?, i18n.Locale.parse("es")?, i18n.Locale.parse("zh-Hans")?, i18n.Locale.parse("pt-BR")?]
let best = i18n.negotiate_lookup("zh-CN, es-MX;q=0.8, en;q=0.5", supported, supported[0u64])
assert best.to_bcp47() == "zh-Hans"
```

### 3. Unicode CLDR Plural Rules (`plural.blood`)

Exact cardinal and ordinal plural rules across all 6 CLDR categories (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`) using `PluralOperands` (`i`, `v`, `w`, `f`, `t`, `c`) for 23+ languages (`en`, `es`, `zh-Hans`, `hi`, `fr`, `de`, `ja`, `pt-BR`, `pt-PT`, `nl`, `ko`, `pl`, `it`, `ru`, `tr`, `id`, `vi`, `sv`, `da`, `fi`, `uk`, `cs`, `ro`, `th`):

```blood
assert i18n.plural_cardinal_i64(i18n.Locale.parse("pl")?, 101i64) == .Many
assert i18n.plural_cardinal_i64(i18n.Locale.parse("ru")?, 101i64) == .One
assert i18n.plural_cardinal_i64(i18n.Locale.parse("fr")?, 1_000_000i64) == .Many
assert i18n.plural_ordinal_i64(i18n.Locale.parse("en")?, 23i64) == .Few
```

### 4. Numbers, Grouping, Percents & Compact Notation (`locale_data.blood`, `number.blood`)

Supports Western `3,3` and Indian `3,2` lakh/crore grouping, locale decimal/group separators (`.`, `,`, `\u{202F}`, `\u{00A0}`, `'`), percent placement (`78%`, `78\u{00A0}%`, `%78`), compact notation (`1.2K`, `1,2\u{00A0}Mio.`, `1.2万`, `1.2만`), and zero-allocation `*_into` writers:

```blood
let val = decimal.Decimal.parse("1234567.89")?
assert i18n.format_decimal(i18n.Locale.parse("hi-IN")?, val, i18n.NumberOptions.fixed(2u8)) == "12,34,567.89"
assert i18n.format_percent_i64(i18n.Locale.parse("tr-TR")?, 78i64) == "%78"
assert i18n.format_compact(i18n.Locale.parse("de-DE")?, 1_200_000i64) == "1,2\u{00A0}Mio."
```

### 5. ISO 4217 Currency Formatting (`currency.blood`)

Exact money formatting from `decimal.Decimal` or integer minor units across 39 ISO 4217 currencies (0, 2, and 3 minor-unit digits), `Standard` and `Accounting` negative styles, and `Symbol` / `NarrowSymbol` / `Code` display modes:

```blood
let opts = i18n.CurrencyOptions.default()
assert i18n.format_currency_minor(i18n.Locale.parse("en-US")?, 1999i64, .USD, opts) == "$19.99"
assert i18n.format_currency_minor(i18n.Locale.parse("de-DE")?, 1999i64, .EUR, opts) == "19,99\u{00A0}€"
assert i18n.format_currency_minor(i18n.Locale.parse("ja-JP")?, 1500i64, .JPY, opts) == "¥1,500"
assert i18n.format_currency_minor(i18n.Locale.parse("hi-IN")?, 12345600i64, .INR, opts) == "₹1,23,456.00"
```

### 6. Units, Civil Date/Time, Relative Time & Lists (`units.blood`, `datetime.blood`, `list.blood`)

- Byte sizes (`format_bytes`, `format_bytes_with`, `format_bytes_auto` for `.Decimal` SI `B`, `KB`/`ko`/`КБ`, `MB`/`Mo`/`МБ`, `GB`, `TB` and `.Binary` IEC `KiB`..`TiB`), `format_megapixels`, `format_pixels`, `format_dimensions`, `format_milliseconds`, `format_decibels`, and `format_mp_per_sec` with `\u{00A0}` non-breaking glue.
- Proleptic Gregorian dates and times directly over `std.time.Date`, `std.time.TimeOfDay`, `std.time.DateTime`, and `std.time.Weekday` (`Short`/`Medium`/`Long`/`Full`, MDY/DMY/YMD, 12h/24h, CLDR-pluralized relative time).
- CLDR `Conjunction`, `Disjunction`, and `Unit` list formatting.

### 7. Message Formatting & Catalog Verification (`message.blood`, `catalog.blood`)

MF2-inspired `{name}`, cardinal `plural`, ordinal `selectordinal`, and `select` formatting, sealed XSS-safe `html.Html` output via `format_message_html`, fallback-resolving `Catalog`, and `CatalogAudit` to enforce 100% key completeness, placeholder parity, and template validity in CI:

```blood
let en = i18n.Locale.parse("en-US")?
let tpl = "{count, plural, =0 {No items} one {# item for {user}} other {# items for {user}}}"
let safe = i18n.format_message_html(en, tpl, [i18n.arg_i64("count", 1i64), i18n.arg_str("user", "<Ada>")])?
assert safe.as_str() == "1 item for &lt;Ada&gt;"
```

## Verification & Benchmarks

Run the full verification gate:

```sh
./scripts/gate.sh
blood test --fuzz 10s --tag fuzz
blood bench --samples 5
```

Measured on Apple Silicon (`blood 0.0.23`, `-O3`):

- `plural_cardinal` (3 languages combined): ~10.7 ns/iter (0 heap allocations)
- `format_decimal_into` (Indian 3,2 grouping): ~35 ns/iter (0 heap allocations)
- `format_currency_into` (ISO 4217 exact Decimal): ~43 ns/iter (0 heap allocations)
- `Locale.parse` (3 BCP 47 tags): ~198 ns/iter
- `format_message_html` (plural + XSS escaping): ~318 ns/iter
- `negotiate_lookup` (5-entry header across 15 locales): ~604 ns/iter

## License

MIT (see [LICENSE](LICENSE)). Dual-license friendly for Apache-2.0 consumers.
