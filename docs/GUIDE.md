# `blood-i18n` Developer Guide (`v1.3.1`)

A practical cookbook for internationalizing native, CLI, HTTP, GUI, TUI, and WebAssembly applications in pure Blood (`0.0.28`) with `blood-i18n` (`v1.3.1`).

- Looking for internal design, security boundaries, and CLDR/BDAT pipeline details? See [ARCHITECTURE.md](ARCHITECTURE.md).
- Looking for mechanically verified Unicode CLDR v48, MessageFormat 2.0, UCA, and UAX #29 pass rates? See [CONFORMANCE.md](CONFORMANCE.md).
- Looking for DoS caps, XSS allowlists, and workspace capability isolation? See [SECURITY.md](../SECURITY.md).

---

## Table of Contents

1. [Installation & Workspace Dependencies](#installation--workspace-dependencies)
2. [Core Quick Start: Locales, Formatting & Catalogs](#core-quick-start-locales-formatting--catalogs)
3. [Algebraic Effect `service i18n.Localizer` & Pseudolocalization](#algebraic-effect-service-i18nlocalizer--pseudolocalization)
4. [Unicode MessageFormat 2.0 (LDML Part 9), Custom Functions & BiDi Safety](#unicode-messageformat-20-ldml-part-9-custom-functions--bidi-safety)
5. [Numbers, Currencies, Units, Durations, Dates, Ranges & Parts](#numbers-currencies-units-durations-dates-ranges--parts)
6. [Collation, Unicode 18.0.0 NFC, Case Mapping & UAX #29 Segmentation](#collation-locale-aware-case-mapping--uax-29-segmentation)
7. [Compile-Time Type-Safe Codegen (`i18n.gen`) & TMS Interop](#compile-time-type-safe-codegen-i18ngen--tms-interop)
8. [HTTP Server Middleware (`i18n.http`)](#http-server-middleware-i18nhttp)
9. [Timezone-Aware Zoned Formatting (`i18n.time`)](#timezone-aware-zoned-formatting-i18ntime)
10. [GUI Rich Text & RTL Layout (`i18n.ui`)](#gui-rich-text--rtl-layout-i18nui)
11. [Terminal & TUI Hardened Rendering (`i18n.tui`) and CLI Locale Detection](#terminal--tui-hardened-rendering-i18ntui-and-cli-locale-detection)
12. [Pluggable `service i18n.DataProvider`, `.bdat` Packs & WASM Size Tuning](#pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning)
13. [Catalog Auditing in CI (`CatalogAudit` v2, JSON & SARIF)](#catalog-auditing-in-ci-catalogaudit-v2-json--sarif)

---

<a id="installation--workspace-dependencies"></a>
## 1. Installation & Workspace Dependencies

`blood-i18n` ships as a multi-package Blood `0.0.28` workspace (`workspace.blood`, `members: ["pkg/*"]`):

- **Core `i18n` (`pkg/i18n`, `caps: []`)**: Zero host capabilities, zero FFI, zero `std.Unsafe`, zero `grants`, 0-import `wasm32-unknown-unknown`.
- **Optional companion bridges (`pkg/i18n_*`)**: Opt into only the ecosystem integrations you need so your capability surface stays minimal.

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
        // Optional companion packages (include only what your app uses):
        Dep {
            name: "i18n.time"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_time" }
            caps: [.Fs]
        }
        Dep {
            name: "i18n.http"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_http" }
            caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler]
        }
        Dep {
            name: "i18n.ui"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_ui" }
        }
        Dep {
            name: "i18n.tui"
            source: .Git { url: "https://github.com/FernandoX7/blood-i18n.git", tag: "v1.3.1", path: "pkg/i18n_tui" }
            caps: [.Env]
        }
    ]
    // Required on Blood 0.0.28 only when opting into companion packages above
    // (every root Grant must declare explicit `source: .Blood` or `.Git { ... }`):
    grants: [
        Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }
        Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs] }
        Grant { source: .Blood, via: ["http", "tls.io"], caps: [.Fs, .Net] }
        Grant { source: .Blood, via: ["tui", "terminal"], caps: [.Env], allow_ffi: true }
    ]
}
```

When using companion packages from `.Git`, authorize the corresponding transitive capability and FFI edges in your root `package.blood` or `workspace.blood` with explicit `source: .Blood` (or `.Git { url, path? }`) on every `Grant` (`i18n.time` -> `time`, `i18n.http` -> `http`/`schedule`/`tls`/`tls.io`, `i18n.ui` -> `ui`, `i18n.tui` -> `tui`/`terminal`). Core `i18n` requires zero `caps` and zero `grants`. Run `blood pkg lock` to pin exact package hashes in `package.lock`.

---

<a id="core-quick-start-locales-formatting--catalogs"></a>
## 2. Core Quick Start: Locales, Formatting & Catalogs

Parse canonical BCP 47 locales, compile your message catalog once at startup into a flat IR (`CompiledCatalog`), and share it with zero cloning via `Localizer.Catalog` or `Translator.from_compiled`:

```blood
let en = i18n.Locale.parse("en-US")?
let de = i18n.Locale.parse("de-DE")?
let zh = i18n.Locale.parse("zh_cn")?               // canonicalized to "zh-Hans-CN"
let ar = i18n.Locale.parse("ar-SA-u-nu-arab")?     // preserves -u-nu-arab, ar.is_rtl() == true

let cat = i18n.Catalog.from_json(
    en,
    en,
    r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Save {#bold}{$n} file{/bold}}} * {{Save {#bold}{$n} files{/bold}}}"}}"#,
)?
cat.merge_json(
    de,
    r#"{"hero": {"cta": ".input {$n :number} .match $n one {{Speichere {#bold}{$n} Datei{/bold}}} * {{Speichere {#bold}{$n} Dateien{/bold}}}"}}"#,
)?

// Validate and compile once at startup (fail-fast syntax checks, pre-resolved fallback chains):
let compiled = cat.compile()?
let tr = i18n.Translator.from_compiled(de, compiled)

let html_cta = tr.html("hero.cta", [i18n.arg_i64("n", 3i64)])?
// html_cta.as_str() == "Speichere <strong>3 Dateien</strong>"
```

### Handling Untrusted Tenant Catalogs (HashDoS & Memory Budgets)

`Catalog` and `CompiledCatalog` store bundles in `std.SecureMap`. Core `pkg/i18n` is `caps: []` and defaults to a deterministic SipHash key; multi-tenant servers accepting untrusted catalog bundles should seed a per-process or per-tenant `SipKey` at the host boundary and cap map memory:

```blood
let key = std.crypto.SipKey.random()? // at host boundary with .Random
let cat = i18n.Catalog.with_budget(en, key, 2_097_152u64) // fail atomically with Error.InputTooLong above 2 MiB
cat.merge_json(de, untrusted_json)?
let compiled = cat.compile_with_sip_key(key)?
```

See [examples/01_quickstart.blood](../examples/01_quickstart.blood) and [examples/05_json_catalog_audit.blood](../examples/05_json_catalog_audit.blood).

---

<a id="algebraic-effect-service-i18nlocalizer--pseudolocalization"></a>
## 3. Algebraic Effect `service i18n.Localizer` & Pseudolocalization

Rather than threading a `Locale` or `Translator` through every function signature, declare `needs { i18n.Localizer }` on your application logic and bind a pure layer once at the request, view, or test boundary:

```blood
priv fn render_banner(count: i64, user: str) -> str needs { i18n.Localizer } fails { i18n.Error } {
    let dir = i18n.Localizer.direction().as_str()
    let tag = i18n.Localizer.locale().to_bcp47()
    let body = i18n.Localizer.html(
        "hero.save",
        [i18n.arg_i64("n", count), i18n.arg_str("user", user)],
    )?
    "[$tag|$dir] ${body.as_str()}"
}
```

### Built-In `Localizer` Layers (All Pure `caps: []`)

| Layer | `needs` | Purpose |
|---|---|---|
| `Localizer.Catalog(locale, compiled)` | `{}` | Production zero-clone lookup over `CompiledCatalog` + baked CLDR core data. |
| `Localizer.CatalogWithProviders(locale, compiled)` | `{ DataProvider, Mf2Functions }` | Full composition with custom `.bdat` `DataProvider.Blob` and `:ns:func` `Mf2Functions`. |
| `Localizer.CatalogWithFunctions(locale, compiled)` | `{ Mf2Functions }` | Baked CLDR core data + custom `:ns:func` functions without requiring `DataProvider`. |
| `Localizer.Static(locale)` | `{}` | Locale-only formatting (numbers, dates, currencies, units) with no message catalog. |
| `Localizer.StaticWithData(locale)` | `{ DataProvider }` | Locale-only formatting backed by `service DataProvider`. |
| `Localizer.Keys(locale)` | `{}` | Diagnostic layer returning HTML-escaped `"[key]"` to spot hardcoded untranslated UI text. |
| `Localizer.Pseudo(mode)` | `{ Localizer }` | Wrapping layer transforming strings into `.EnXa` (accented + ~35% length expansion) or `.ArXb` (mirrored RTL) while preserving `{placeholders}` and inline markup. |

```blood
// QA layout stress-test: stack Pseudo(.EnXa) or Pseudo(.ArXb) over your real catalog!
let expanded = provide { i18n.Localizer.Catalog(en, compiled), i18n.Localizer.Pseudo(.EnXa) } {
    render_banner(3i64, "Ada")?
}
let rtl_mirror = provide { i18n.Localizer.Catalog(en, compiled), i18n.Localizer.Pseudo(.ArXb) } {
    render_banner(3i64, "Ada")?
}
```

### Shorthand Default Parameters (`service Localizer`, `localizer_*`, `Translator`, `DataProvider`)

Starting in `v1.3.0` on Blood `0.0.28`, trailing default parameter values work directly on `service` operations (`Localizer` and `DataProvider`) as well as `localizer_*` helpers and mirror `Translator` methods, so common calls drop boilerplate `[]` and `.default()` arguments:

```blood
provide { i18n.Localizer.Catalog(de, compiled) } {
    let title = i18n.Localizer.t("nav.home")?                   // args defaults to []
    let fallback = i18n.Localizer.t_or_key("nav.settings")      // args defaults to []
    let num = i18n.Localizer.number(amt)                        // NumberOptions {}
    let price = i18n.Localizer.currency_minor(1999i64, .EUR)    // CurrencyOptions {}
    let day = i18n.Localizer.date(d)                            // .Medium
    let clock = i18n.Localizer.time(tod)                        // .Short, .Auto
    let items = i18n.Localizer.list(["Docs", "Tests", "WASM"])  // .Conjunction
    let speed = i18n.localizer_measure(amt, unit)               // MeasureOptions {}
    let dur = i18n.localizer_duration(fields)                   // .Long
    let coll = i18n.localizer_collator()                        // CollatorOptions {}
}

// Mirror defaults work identically on `Translator` and `service DataProvider`:
let label = tr.t("nav.home")?
let jan = provide { i18n.DataProvider.Baked } {
    i18n.DataProvider.month_name(de, std.time.Month(1u8))       // short: false, form: .Standalone
}
```

### Zero-Allocation Hot Paths (`*_into`)

Pre-allocate a reusable `std.bytes.Bytes` scratch buffer and call `Localizer.t_into`, `Localizer.html_into`, `Translator.t_into`, `Translator.html_into`, `format_decimal_into`, `format_currency_into`, `format_measure_into`, `format_date_skeleton_into`, or `Collator.sort_key_into` to eliminate heap allocations in tight rendering loops:

```blood
let buf = std.bytes.Bytes.with_capacity(256u64)
provide { i18n.Localizer.Catalog(de, compiled) } {
    buf.clear()
    i18n.Localizer.html_into("hero.cta", [i18n.arg_i64("n", 3i64)], mut buf)?
}
```

See [examples/06_localizer_service_pseudo.blood](../examples/06_localizer_service_pseudo.blood).

---

<a id="unicode-messageformat-20-ldml-part-9-custom-functions--bidi-safety"></a>
## 4. Unicode MessageFormat 2.0 (LDML Part 9), Custom Functions & BiDi Safety

`blood-i18n` auto-dispatches Unicode MessageFormat 2.0 templates (`.input`, `.local`, `.match`, `{$var}`, `{#tag}`) alongside legacy ICU1 syntax (`{count, plural, ...}`), passing **461/461 (`100.0%`)** of the official Unicode MF2 WG `LDML48.2` conformance suite (including Unicode 18.0.0 NFC variable and `:string` selector canonicalization with `0` exclusions).

### Built-In MF2 Functions

- Numeric & exact: `:number`, `:integer`, `:percent`, `:currency`, `:bytes`, `:offset` (`add=` / `subtract=`)
- Date/time: `:date`, `:time`, `:datetime` (`dateStyle`, `timeStyle`, `fields`, `length`, `precision`, `hourCycle`)
- Universal units & lists: `:unit`, `:list`, `:string`
- Zoned timestamps (with `i18n.time`): `:time:zoned`

### Custom Namespaced Functions (`:ns:func`)

Register domain-specific formatters or selectors in a pure `FunctionRegistry` and provide it through `service i18n.Mf2Functions`:

```blood
priv fn acme_badge(context: i18n.Mf2FunctionContext) -> Result<str, i18n.FormatErrorKind> {
    let tag = context.option("style") ?? "tag"
    let label = match context.operand {
        .Some(.Text(s)) => std.text.ascii_upper_str(s)
        _ => return .Err(.BadOperand)
    }
    .Ok("[$tag:$label]")
}

let reg = i18n.FunctionRegistry.new()
reg.register_formatter("acme:badge", acme_badge)

let html_note = provide {
    i18n.DataProvider.Baked,
    i18n.Mf2Functions.Registry(reg),
    i18n.Localizer.CatalogWithProviders(en, compiled),
} {
    i18n.Localizer.html("release.note", args)?
}
```

### Diagnostic Fallback Mode (`FormatResult`) vs Strict Mode (`fails { Error }`)

- Use `format_mf2` / `CompiledMessage.format` when malformed templates should fail recoverably with `i18n.Error`.
- Use `format_mf2_result(locale, template, args, i18n.Mf2Options.ldml_default())` when you need LDML Part 9 best-effort fallback rendering (`{$var}`, `U+FFFD`) paired with structured `FormatResult.errors: Vec<FormatError>` and `result.to_html()`.

### Automatic BiDi Isolation & XSS-Safe HTML Allowlist

When an RTL string (such as `"أحمد"` or `"יוסי"`) is interpolated into an LTR message (or vice versa), `TextDirection.detect` (Unicode 18.0.0 UAX #9 P2/P3, 0 heap allocations) automatically wraps the operand in `FSI`..`PDI` for plain text and semantic `<bdi>` in `parts_to_html` / `Localizer.html`:

- **17 allowlisted inline HTML tags:** `strong`/`bold`, `b`, `em`/`italic`, `i`, `u`/`underline`, `del`/`s`/`strike`, `code`, `kbd`, `mark`, `small`, `sub`, `sup`, `span`, `bdi`, `a`/`link`, `br`, `wbr`.
- Any disallowed tag (such as `{#script}` or `{#iframe}`) is stripped while keeping inner text HTML-escaped.
- Anchor `href` attributes are strictly validated with `html.Url.parse` (allowing relative URLs plus `http:`, `https:`, `mailto:`, `tel:`; blocking `javascript:`, `data:`, `vbscript:`, and control bytes), and `target="_blank"` anchors automatically receive `rel="noopener noreferrer"`.

See [examples/03_mf2_rich_text.blood](../examples/03_mf2_rich_text.blood) and [examples/07_dataprovider_mf2_bidi.blood](../examples/07_dataprovider_mf2_bidi.blood).

---

<a id="numbers-currencies-units-durations-dates-ranges--parts"></a>
## 5. Numbers, Currencies, Units, Durations, Dates, Ranges & Parts

Every numeric and monetary formatter uses Blood's exact 96-bit `decimal.Decimal` (zero IEEE-754 float drift) and honors `-u-nu-*` numbering systems (`latn`, `arab`, `arabext`, `deva`, `beng`):

```blood
let en_in = i18n.Locale.parse("en-IN")?
let de = i18n.Locale.parse("de-DE")?
let pl = i18n.Locale.parse("pl-PL")?

// Indian 3,2 lakh/crore grouping & German localized decimal parsing:
let amt = i18n.parse_decimal(de, "1.234.567,89")?
let indian = i18n.format_decimal(en_in, amt, i18n.NumberOptions.fixed(2u8))

// Exact minor-unit ISO 4217 currency (166 currencies, Standard & Accounting styles):
let eur = i18n.format_currency_minor(de, 1999i64, .EUR, i18n.CurrencyOptions.default())
let acct = i18n.format_currency_minor(
    i18n.Locale.parse("en-US")?,
    -4250i64,
    .USD,
    i18n.CurrencyOptions { style: .Accounting, ..i18n.CurrencyOptions.default() },
) // "($42.50)"

// Universal 8-domain CLDR MeasureUnit (48 simple units + compound Per):
let speed = i18n.MeasureUnit.per(.Length(.Kilometer), .Duration(.Hour))
let speed_de = i18n.format_measure_i64(de, 120i64, speed, .Short) // "120 km/h"

// DurationFormat (Long / Short / Narrow / Digital):
let dur = i18n.DurationFields { hours: 1i64, minutes: 5i64, seconds: 9i64 }
let digital = i18n.format_duration(de, dur, .Digital) // "1:05:09"

// Format vs Standalone calendar months (critical for Polish/Czech/Finnish/Russian headers):
let header_jan = i18n.month_name_with(pl, std.time.Month(1u8), false, .Standalone) // "styczeń"
let date_jan = i18n.month_name_with(pl, std.time.Month(1u8), false, .Format)       // "stycznia"

// CLDR DateSkeleton & localized ranges (with CLDR plural ranges and endpoint collapse):
let d1 = std.time.date(2026i32, 12u8, 24u8)?
let d2 = std.time.date(2026i32, 12u8, 29u8)?
let skel = i18n.format_date_skeleton(de, d1, .MMMEd)
let drng = i18n.format_date_range(de, d1, d2, .YMMMd)

// Structured format_to_parts (NumberPart, DatePart, ListPart) for styled UI components:
let nparts = i18n.format_currency_to_parts(de, amt, .EUR, i18n.CurrencyOptions.default())
```

See [examples/04_numbers_currency_dates.blood](../examples/04_numbers_currency_dates.blood) and [examples/08_units_collation_casing_segments.blood](../examples/08_units_collation_casing_segments.blood).

---

<a id="collation-locale-aware-case-mapping--uax-29-segmentation"></a>
## 6. Collation, Unicode 18.0.0 NFC, Case Mapping & UAX #29 Segmentation

### Pure-Blood UCA 17.0.0 / CLDR 48.2 `Collator`

```blood
let sv = i18n.Locale.parse("sv-SE")?
let coll = i18n.Collator.new(sv, i18n.CollatorOptions.default())
assert coll.compare("z", "ä") == .Less // Swedish sorts ä after z

// Numeric natural sort ("file2" < "file10"):
let nat = i18n.Collator.new(i18n.Locale.parse("en-US")?, i18n.CollatorOptions.numeric())
let files: Vec<str> = ["file10", "file2", "file1"]
nat.sort_strings(mut files) // ["file1", "file2", "file10"]

// Locale-aware accent/case-insensitive search:
let search = i18n.Collator.new(i18n.Locale.parse("fr-FR")?, i18n.CollatorOptions.search())
assert search.contains("Crème brûlée", "creme")
```

For repeated comparisons over large lists, pre-compute reusable sort keys into a `std.bytes.Bytes` buffer with `coll.sort_key_into(s, mut buf)` (0 heap allocations once sized).

### Unicode 18.0.0 NFC Normalization (`NormalizationTest.txt` 100%)

```blood
assert i18n.is_nfc("caf\u{00E9}")
assert !i18n.is_nfc("cafe\u{0301}")
assert i18n.normalize_nfc("cafe\u{0301}") == "caf\u{00E9}"

// Zero-allocation buffer-reusing writer (0 heap allocs on ASCII / already-NFC strings):
let buf = std.bytes.Bytes.with_capacity(64u64)
i18n.normalize_nfc_into("cafe\u{0301}", mut buf)
```

### Locale-Aware Case Mapping (`SpecialCasing.txt` 120/120)

```blood
let tr = i18n.Locale.parse("tr-TR")?
let nl = i18n.Locale.parse("nl-NL")?
let de = i18n.Locale.parse("de-DE")?
assert i18n.to_upper(tr, "istanbul") == "İSTANBUL"
assert i18n.to_lower(tr, "IĞDIR") == "ığdır"
assert i18n.to_title(nl, "ijsland") == "IJsland"
assert i18n.to_upper(de, "Straße") == "STRASSE"
```

### Zero-Copy UAX #29 Word & Sentence Segmenters

```blood
let en = i18n.Locale.parse("en-US")?
let text = "Dr. Ada Lovelace wrote 2 programs. Next sentence."
let ws = i18n.WordSegmenter.new(text)
while ws.next_word_like() is .Some((start, end)) {
    let word: view str = text[start..end]
}
let ss = i18n.SentenceSegmenter.for_locale(en, text) // suppresses false break after "Dr."
let first = ss.next() // spans "Dr. Ada Lovelace wrote 2 programs. "
```

See [examples/08_units_collation_casing_segments.blood](../examples/08_units_collation_casing_segments.blood).

---

<a id="compile-time-type-safe-codegen-i18ngen--tms-interop"></a>
## 7. Compile-Time Type-Safe Codegen (`i18n.gen`) & TMS Interop

`blood-i18n` reads and writes **JSON**, **ARB** (with `@key` translator descriptions and typed `PlaceholderSpec` contracts), **XXE-immune OASIS XLIFF 2.0**, and **GNU Gettext `.po`** catalogs, and compiles them via `i18n.gen` into deterministic, `blood-lint` (`{"lexicon": true}`) clean Blood modules:

```blood
let res = i18n.gen.generate_from_sources(
    [
        i18n.gen.SourceFile { path: "locales/en.arb", source: en_arb },
        i18n.gen.SourceFile { path: "locales/de.xlf", source: de_xliff },
        i18n.gen.SourceFile { path: "locales/pl.po", locale: .Some("pl-PL"), source: pl_po },
    ],
    i18n.gen.CodegenOptions {
        target_namespace: "my_app.msg"
        base_locale: "en-US"
        output_path: "my_app/msg.gen.blood"
        emit_mode: .Smart          // plain -> str, markup -> *_html -> html.Html
        emit_into: false           // set true to also emit zero-alloc *_into writers
        ..i18n.gen.CodegenOptions.default()
    },
)
```

Why adopt `i18n.gen` for production apps:
1. **Zero missing-key errors at runtime:** Every key is a concrete infallible Blood function (`my_app.msg.hero_welcome(tr, name: "Ada", count: 3i64)`).
2. **Compile-time placeholder type checking:** Passing `"3"` where an `i64` or `decimal.Decimal` is required fails `blood check`.
3. **Mechanical dead-key pruning:** Running `blood lint --dead` immediately reports unused translation keys.
4. **Fail-fast `CatalogAudit`:** Generation halts with structured `Diagnostic` errors (`i18n[E00]`..`i18n[E05]`) if any locale misses a key, drops a Polish/Arabic CLDR plural branch, mismatches a placeholder type, or embeds a disallowed HTML tag.

See [examples/11_i18n_gen_tms.blood](../examples/11_i18n_gen_tms.blood) and [scripts/verify-codegen.sh](../scripts/verify-codegen.sh).

---

<a id="http-server-middleware-i18nhttp"></a>
## 8. HTTP Server Middleware (`i18n.http`)

`i18n.http` integrates locale negotiation (URL prefix -> Cookie -> `Accept-Language` -> Default), open-redirect hardening (`//` and `/\` rejection), `Content-Language` / `Vary: Accept-Language` header merging, `Set-Cookie` formatting, SEO `<link rel="alternate" hreflang="...">` rendering, and per-request `Localizer` scoping:

```blood
priv layer MyLocalizedApp(
    options: i18n.http.NegotiateOptions,
    catalog: i18n.CompiledCatalog,
): http.App {
    fn routes(mut b: http.RouterBuilder) fails { http.RouteConflict } {
        b.add(http.Method.Get, "/pricing", 1u32)?
        b.add(http.Method.Get, "/de/pricing", 2u32)?
    }

    fn handle(mut req: http.Request) -> http.Response {
        if http.unmatched_response(req) is .Some(err_res) { return err_res }
        let detected = i18n.http.detect_request_locale(req, options)
        let loc = detected.locale.clone()
        let res = provide { i18n.Localizer.Catalog(loc.clone(), catalog) } {
            let heading = i18n.Localizer.t_or_key("pricing.title", [])
            let html_attrs = i18n.http.html_lang_attrs(loc.clone()) // lang="de" dir="ltr"
            http.Response.ok("<html $html_attrs><h1>$heading</h1></html>")
        }
        i18n.http.with_locale_headers(move res, loc, options.vary_accept_language)
    }
}
```

Use `i18n.http.build_hreflang_links` + `i18n.http.render_hreflang_tags` to emit XSS-safe alternate language tags, and `i18n.http.handle_localized` / `layer LocalizedHeadersApp` for lightweight handler composition.

> [!NOTE]
> **Blood `0.0.28` `http` TLS & Static Files Pairing:** When pairing `i18n.http` with live `http.BoundServer.run_tls*` or `http.Client.Live`, `provide` an explicit `tls.Tls` backend at `main` (`tls.awslc.Sys` + `tls.awslc.Live` for cross-platform statically linked AWS-LC TLS 1.3 client/server, `tls.Unaudited` for pure-Blood pre-alpha testing, or `tls.Disabled` for plaintext-only services). When serving RFC 8615 `/.well-known` discovery files alongside localized routes via `http.serve_file` / `http.open_static_file`, opt in explicitly with `http.FileOptions { dotfiles: .WellKnown }` (the default `DotfilePolicy.Forbid` returns `404` for all dot-prefixed segments).

See [examples/09_http_middleware.blood](../examples/09_http_middleware.blood).

---

<a id="timezone-aware-zoned-formatting-i18ntime"></a>
## 9. Timezone-Aware Zoned Formatting (`i18n.time`)

`i18n.time` isolates `std.sys.Fs` strictly inside `load_zone` / `load_zone_from_dir` while keeping all `ZonedDateTime` resolution, DST disambiguation, localized zone display names, and MF2 `:time:zoned` formatting completely pure (`needs {}`):

```blood
let ny = i18n.time.load_zone("America/New_York")? // needs { std.sys.Fs } (works with MemFs in tests)
let ts = std.time.parse_rfc3339("2026-07-15T16:30:00Z")?
let zdt = i18n.time.ZonedDateTime.from_timestamp(ny, "America/New_York", ts)?
let formatted = i18n.time.format_zoned(en, zdt)

// Resolve spring-forward gap / fall-back fold civil times safely:
let resolved = i18n.time.ZonedDateTime.from_civil(ny, "America/New_York", local_dt, .Compatible)?

// Use `:time:zoned` directly inside MF2 templates:
let msg = i18n.time.format_mf2_zoned(
    en,
    ny,
    "America/New_York",
    r#"Deploy window: {$when :time:zoned dateStyle=long timeStyle=medium timeZoneName=long}"#,
    [i18n.arg_str("when", "2026-07-15T16:30:00Z")],
)?
```

See [examples/10_zoned_datetime.blood](../examples/10_zoned_datetime.blood).

---

<a id="gui-rich-text--rtl-layout-i18nui"></a>
## 10. GUI Rich Text & RTL Layout (`i18n.ui`)

`i18n.ui` (`caps: []`, zero C/FFI in `pkg/i18n_ui`) turns structured `MessagePart` sequences into `ui.tokens.RichDoc` documents or interactive `ui.View<Msg>` nodes, mirrors logical padding/alignment for RTL locales, and constructs hardened localized `ui.Alert` dialogs:

```blood
let .Ok(rich) = i18n.ui.parts_to_rich_doc(ar, parts.view_of()) else { return }
let pad = i18n.ui.mirror_insets(ar, 8.0, 4.0, 24.0, 4.0) // swaps left/right for RTL
let just = i18n.ui.mirror_justify(ar, .Start)            // .End for RTL
i18n.ui.apply_locale_a11y(mut view, ar)                  // attaches BCP 47 accessibility tag

// Hardened native ui.Alert builders (`localized_alert` for Translator, `localizer_alert` for Localizer):
let alert = provide { i18n.Localizer.Catalog(en, compiled) } {
    i18n.ui.localizer_alert(
        "alert.title",
        "alert.msg",                                     // pass "" for a message-less alert
        "alert.confirm",
        [i18n.arg_i64("count", 3i64)],                   // optional `args: [i18n.ArgEntry] = []`
        .Some("alert.cancel"),                           // optional cancel key -> .None if empty
        .Critical,
        .Destructive,
    )
}
```

Both `localized_alert` and `localizer_alert` enforce all `ui.Window.show_alert` safety invariants via a total byte-scan `ensures` contract: embedded NUL bytes are stripped, UTF-8 text is truncated cleanly on scalar boundaries (`<= 4096` B for `title`/`message`, `<= 256` B for `confirm`/`cancel`), empty `message_key` short-circuits to `""`, empty sanitized `cancel` yields `.None`, and empty `title`/`confirm` fall back to non-empty `"Alert"` / `"OK"`.

See [examples/12_ui_tui_rich_text.blood](../examples/12_ui_tui_rich_text.blood).

---

<a id="terminal--tui-hardened-rendering-i18ntui-and-cli-locale-detection"></a>
## 11. Terminal & TUI Hardened Rendering (`i18n.tui`) and CLI Locale Detection

### CLI Locale Detection Without `.Env` in Core `i18n`

Read POSIX `LC_ALL` -> `LC_MESSAGES` -> `LANG` using a pure snapshot at your CLI entrypoint:

```blood
let env_map = std.sys.Env.snapshot() // requires .Env only at CLI root
let locale = i18n.detect_env_locale(env_map) ?? i18n.Locale.parse("en-US")?
```

### Terminal-Safe ANSI & `tui.View` Rich Rendering (`i18n.tui`)

Every text span rendered through `i18n.tui` passes through `std.text.escape_term_hazards` (neutralizing `ESC`, C0/C1 controls, and BiDi Trojan-Source overrides), and every `{#link}` URL is checked by `sanitize_link_url` before emitting OSC 8 hyperlinks:

```blood
let safe_ansi = i18n.tui.parts_to_ansi(parts.view_of(), i18n.tui.AnsiRenderOptions.default())
let safe_text = i18n.tui.sanitize_terminal_text(untrusted_user_input)
i18n.tui.render_parts(mut tui_view, locale, parts.view_of(), tui.TextOptions { width: .fixed(60u16) })
```

See [examples/02_http_negotiation.blood](../examples/02_http_negotiation.blood) and [examples/12_ui_tui_rich_text.blood](../examples/12_ui_tui_rich_text.blood).

---

<a id="pluggable-service-i18ndataprovider-bdat-packs--wasm-size-tuning"></a>
## 12. Pluggable `service i18n.DataProvider`, `.bdat` Packs & WASM Size Tuning

### Default Baked Core vs Runtime Zero-Copy `.bdat` Packs

Core `pkg/i18n` embeds a compact, tree-shakeable `--profile core` dataset (`DataProvider.Baked`: all 224 cardinal plurals, 108 ordinal plurals, 91 plural ranges, 166 ISO 4217 currencies, 37 core locales' symbols/dates/units/display names, and UCA/CLDR collation + UAX #29 tables).

Applications needing all 459 CLDR number locales and 7,788 global likely subtags can download the deterministic, SHA-256-verified `cldr48-core.bdat` (`4,061,197` B) and `cldr48-full.bdat` (`6,154,403` B) + `SHA256SUMS.txt` assets directly from GitHub Releases, or compile a custom 16-section binary `.bdat` v1 pack offline, and load it with zero payload copying (`BlobProvider.from_bytes` verified at `0` heap allocations):

```sh
# Option A: Download and verify prebuilt CLDR v48 packs from GitHub Releases
RELEASE="https://github.com/FernandoX7/blood-i18n/releases/download/v1.3.1"
curl -fsSLO "$RELEASE/cldr48-core.bdat" -O "$RELEASE/cldr48-full.bdat" -O "$RELEASE/SHA256SUMS.txt"
sha256sum -c SHA256SUMS.txt

# Option B: Generate a full world pack or a custom app locale subset offline
python3 -B tools/cldrgen/cldrgen.py --profile full --out-bdat dist/full.bdat
python3 -B tools/cldrgen/cldrgen.py --locales en,es,ja,ar --out-bdat dist/app.bdat
```

```blood
let pack = i18n.BlobProvider.from_bytes(move raw_bdat_bytes)?
provide {
    i18n.DataProvider.Blob(pack),
    i18n.Mf2Functions.Empty,
    i18n.Localizer.CatalogWithProviders(locale, compiled),
} {
    let text = i18n.Localizer.t("welcome", args)?
}
```

### Tuning WebAssembly (`wasm32-unknown-unknown`) Binary Size & Host Safety

Compile with `--release --opt z --lto full --frozen` so LLVM LTO tree-shakes every unused table and companion feature automatically:

1. **Minimal Core Profile (`~73 KB` macOS / `~76 KB` Ubuntu CI, `0` host imports):** Calling `Locale.parse`, plurals, `format_decimal`, `parse_decimal`, `format_currency_minor`, and `format_date` completely drops `html`, `std.json`, MF2, `Catalog`, `Collator`, `MeasureUnit`, and UAX #29 tables (`73,188` B macOS / `75,669` B Ubuntu `x86_64` CI, `<= 90,000` B budget).
2. **Full Interactive Web Profile (`~333 KB` macOS / `~342 KB` Ubuntu CI, `<= 360,000` B budget, `0` host imports):** Includes `CompiledCatalog`, `Translator`, `Localizer`, `DataProvider.Baked`, `BlobProvider`, MF2 `:date` + `std.text`-backed Unicode 18.0.0 NFC + BiDi `<bdi>` XSS-safe `html.Html`, `endonym`, and `relative_time` (`333,313` B macOS / `342,277` B Ubuntu `x86_64` CI).
3. **Avoid accidental table pulls:** Keep `Collator` (38,787-entry DUCET), `WordSegmenter`/`SentenceSegmenter`, and `i18n.gen` out of tiny WASM entrypoints unless needed -- each data module (`data/cldr_*.blood`) is split into independent constants specifically for LTO dead-code elimination.
4. **Blood `0.0.28` Shadow Stack & Trap Retirement:** Pass `--wasm-stack-size BYTES` (default `1048576` = 1 MiB, non-zero multiple of 16) if a host wrapper builds deep frame stacks on `wasm32`. When calling Blood `wasm32` exports from JS/TS hosts, remember that a WebAssembly trap retires the instance's allocator and linear memory state: discard and recreate `WebAssembly.Instance` after any trap, and never call `blood_free` unconditionally inside a JS `finally` block.

---

<a id="catalog-auditing-in-ci-catalogaudit-v2-json--sarif"></a>
## 13. Catalog Auditing in CI (`CatalogAudit` v2, JSON & SARIF)

Wire `CatalogAudit` into your test suite or CI pipeline to catch broken translations before they ship:

```blood
let audit = i18n.CatalogAudit.new(i18n.AuditOptions {
    check_plural_branches: true
    check_untranslated: true
    max_expansion_permille: .Some(1600u64) // flag translations > 160% of base length
    allow_identical_keys: ["brand.name"]
    ..i18n.AuditOptions.default()
})
let report = audit.verify(catalog)
if !report.is_clean() {
    let sarif_2_1_0 = report.to_sarif()    // upload directly to GitHub Code Scanning
    let json_report = report.to_json()
}
```

`CatalogAudit` validates 12 defect classes (`MissingKey`, `ExtraKey`, `EmptyValue`, `InvalidTemplate`, `PlaceholderMismatch`, `UntranslatedValue`, `MissingPluralBranch`, `MarkupMismatch`, `DisallowedHtmlTag`, `TerminalHazard`, `ExcessiveExpansion`, and `PlaceholderTypeMismatch`). See [examples/05_json_catalog_audit.blood](../examples/05_json_catalog_audit.blood).
