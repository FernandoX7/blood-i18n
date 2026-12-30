# Security Policy

## Reporting a Vulnerability

Please report security issues privately rather than opening a public GitHub issue or posting exploit details before a fix is released.

- Use GitHub's private security advisory reporting ("Report a vulnerability" under the repository Security tab) when available, or contact the maintainer privately with reproduction steps, affected Blood toolchain version, and minimal failing input.
- Allow reasonable time for triage, patch verification, and release tagging prior to public disclosure.

## Security & Robustness Invariants

`blood-i18n` is designed to process untrusted HTTP headers, user-supplied locale strings, numeric inputs, free-form Unicode text for collation/casing/segmentation, translation templates, binary `.bdat` CLDR data packs, and JSON/ARB/XLIFF 2.0/PO catalog payloads safely. Core `pkg/i18n` declares `caps: []` with zero FFI, zero `std.Unsafe`, and pure algebraic effects (`service i18n.Localizer`, `service i18n.DataProvider`, and `service i18n.Mf2Functions`) with zero host service leaks.

### Workspace Isolation & Least-Privilege Companion Capabilities (`1.3.0`)

In the `workspace.blood` multi-package layout, host capabilities and transitive `grants` are strictly isolated per companion package (`scripts/arch_workspace.py`):

| Package | Path | `caps` | Transitive `grants` / Security Boundary |
|---|---|---|---|
| `i18n` (core) | `pkg/i18n` | `[]` | Zero FFI, zero `std.Unsafe`, zero `grants`, zero host `std.sys.*` services. |
| `i18n.time` | `pkg/i18n_time` | `[.Fs]` | `std.sys.Fs` confined solely to `time.blood` (`load_zone` / `load_zone_from_dir`); civil resolution & formatting are pure `needs {}`. |
| `i18n.http` | `pkg/i18n_http` | `[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]` | Workspace `grants` scoped to `http -> schedule/tls/tls.io`; zero `std.sys.*` or `allow_ffi`; rejects `//` & `/\` backslash open redirects and restricts `hreflang` strictly to `http://`, `https://`, or safe path-relative URLs. |
| `i18n.ui` | `pkg/i18n_ui` | `[]` | Zero C/FFI or `std.sys.*` in `pkg/i18n_ui`; delegates URL validation to `i18n.sanitize_href`, enforces `ui.Window.show_alert` invariants in `localized_alert`/`localizer_alert` via total byte-scan `ensures`, and delegates layout/rendering to `ui` (`allow_callbacks: ["blood_ui_live_relayout_cb"]`) and `ui.tokens`. |
| `i18n.tui` | `pkg/i18n_tui` | `[.Env]` | Workspace `grants` scoped to `tui -> terminal` (`[.Env], allow_ffi: true`); zero `std.sys.*` or FFI in `pkg/i18n_tui`; neutralizes terminal hazards, validates OSC 8 URLs via `i18n.sanitize_href`, and strips hyperlink styling on blocked `{#link}` tags. |

### Bounded Resource Limits (DoS Protection)

All public parsers enforce strict upfront bounds in `pkg/i18n/i18n.blood` (and companion modules) using overflow-safe arithmetic (`a > limit || b > limit - a`):

| Constant | Default Limit | Protects |
|---|---|---|
| `MAX_LOCALE_TAG_LEN` | `128` bytes | `Locale.parse`, `parse_posix_locale` |
| `MAX_VARIANT_COUNT` | `8` subtags | `Locale.parse` variant subtags |
| `MAX_ACCEPT_LANGUAGE_LEN` | `4,096` bytes | `parse_accept_language` |
| `MAX_ACCEPT_LANGUAGE_ITEMS` | `64` items | `parse_accept_language` |
| `MAX_NUMBER_PARSE_LEN` | `128` bytes | `parse_decimal` |
| `MAX_TEMPLATE_LEN` | `65,536` bytes | `format_message`, `format_mf2`, `validate_template`, `CompiledMessage.compile` |
| `MAX_TEMPLATE_DEPTH` | `16` levels | Nested plural/select/markup recursion (including `i18n.ui` & `i18n.tui` tag stacks) |
| `MAX_TEMPLATE_BRANCHES` | `64` branches | ICU1 plural/select and MF2 `.match` variants |
| `MAX_MF2_DECLS` | `32` declarations | MF2 `.input` / `.local` declarations |
| `MAX_MF2_SELECTORS` | `8` selectors | MF2 `.match` selector tuple width |
| `MAX_JSON_CATALOG_LEN` | `4,194,304` bytes (4 MiB) | `Catalog.from_json`, `Catalog.merge_json` |
| `MAX_JSON_CATALOG_DEPTH` | `16` levels | Nested JSON object flattening |
| `MAX_JSON_CATALOG_KEYS` | `65,536` keys | Flattened catalog entry count |
| `MAX_CATALOG_MAP_BYTES` | `16,777,216` bytes (16 MiB) | Combined `std.SecureMap` backing-table bytes in `Catalog` / `CompiledCatalog` |
| `MAX_DATA_BLOB_BYTES` | `33,554,432` bytes (32 MiB) | `BlobProvider.from_bytes` binary `.bdat` CLDR data pack loading (with FNV-1a checksum & offset bounds) |
| `MAX_TMS_CATALOG_LEN` | `4,194,304` bytes (4 MiB) | ARB (`from_arb`/`merge_arb`), XLIFF 2.0 (`from_xliff`/`merge_xliff`), and Gettext `.po` (`from_po`/`merge_po*`) |
| `MAX_XLIFF_DEPTH` | `32` levels | XLIFF 2.0 XML element nesting (plus internal `MAX_XLIFF_ATTRS = 32` per-element attribute cap) |
| `MAX_PO_LINE_CONTINUATIONS` | `1,024` chunks | Concatenated quoted strings per Gettext `.po` directive |
| `MAX_GEN_KEYS` / `MAX_GEN_LOCALES` | `16,384` keys / `256` locales | `i18n.gen` compile-time code generation (`generate_from_catalog`, `generate_from_sources`) |
| `i18n.time.MAX_ZONE_ID_LEN` | `128` bytes | `ZonedDateTime.from_timestamp`, `from_civil`, `load_zone`, `load_zone_from_dir` |
| `i18n.time.MIN_TIMESTAMP_SECS` / `MAX_TIMESTAMP_SECS` | `+-9,223,372,036` secs | `unix_secs_to_timestamp` / `:time:zoned` (`Timestamp.ns` overflow guard) |
| `i18n.http.MAX_URL_PATH_LEN` / `MAX_HREFLANG_URL_LEN` | `4,096` / `2,048` bytes | `detect_locale_from_parts`, `build_hreflang_links`, `render_hreflang_tags` |

### XXE-Immune XLIFF 2.0 Parsing (`pkg/i18n/catalog/catalog_xliff_xml.blood`)

- **Zero DTD / External Entity Resolution:** The pure-Blood XML parser used by `Catalog.from_xliff` / `merge_xliff` rejects DTD `<!DOCTYPE` / `<!ENTITY` declarations and external entity expansion, decodes only standard predefined XML entities (`&lt;`, `&gt;`, `&amp;`, `&quot;`, `&apos;`) and bounded numeric character references (`&#...;` / `&#x...;`), and enforces `MAX_TMS_CATALOG_LEN`, `MAX_XLIFF_DEPTH`, and `MAX_XLIFF_ATTRS` with zero filesystem or network access.

### HashDoS Hardening & JSON Catalog Memory Budgeting

- **SipHash-Keyed Maps (`std.SecureMap`):** `Catalog` and `CompiledCatalog` store locales and message keys in `std.SecureMap`. Because the core package declares `caps: []` with no `.Random` host capability, `Catalog.new` / `Catalog.from_json` use a deterministic SipHash key, while network services handling untrusted tenant bundles can supply a per-process or per-tenant random key via `Catalog.with_sip_key`, `Catalog.from_json_with_sip_key`, `Catalog.with_budget`, and `Catalog.compile_with_sip_key` (for example using `std.crypto.SipKey.random()` at the host boundary).
- **Fail-Closed `capacity_bytes` Staging Budget:** Before allocating or inserting entries during `Catalog.merge_json` or `Catalog.compile`, `prepare_merge_budget` and `Catalog.compile_with_sip_key` compute projected `std.SecureMap.capacity_bytes` backing-table sizes against `max_map_bytes` (`MAX_CATALOG_MAP_BYTES` by default) and fail atomically with `Error.InputTooLong` before exceeding the ceiling, leaving existing catalog bundles untouched.
- **Pre-Allocation Nested JSON Key-Amplification Cap:** During `flatten_json_object`, each flattened dotted key accumulates `state.key_bytes` checked overflow-safely against `MAX_JSON_CATALOG_LEN` *before* allocating the joined key string, preventing deep nested JSON objects from amplifying a small payload into gigabytes of flattened key strings.
- **Programmatic vs Untrusted Budget Enforcement:** Programmatic construction helpers (`Catalog.insert`, `Catalog.add_locale`) remain infallible for trusted code; untrusted input ingestion (`Catalog.merge_json`, `Catalog.from_json`) and compilation (`Catalog.compile`, `Catalog.compile_with_sip_key`) strictly enforce `max_map_bytes`.

### XSS-Safe HTML & `CatalogAudit` v2 Hazard Detection

- **HTML Rendering (`parts_to_html` / `Localizer.html` / `Translator.html` / `FormatResult.to_html` / `i18n.gen` `*_html`):** Literal text and interpolated argument strings (including `.List` items and Swiss `'` numeric separators) are HTML-escaped via `html.escape_text_into` (with BiDi direction detection evaluated on raw text before HTML escaping). Only the 17 allowlisted inline semantic tags (`strong`/`bold`, `b`, `em`/`italic`, `i`, `u`/`underline`, `del`/`s`/`strike`, `code`, `kbd`, `mark`, `small`, `sub`, `sup`, `span`, `bdi`, `a`/`link`, `br`, `wbr`, unified via `allowlisted_html_tag`) are emitted; non-allowlisted tags such as `script`, `iframe`, or `style` are stripped while keeping inner text escaped. Runtime BiDi isolate controls (`FSI`/`LRI`/`RLI`..`PDI`) are lowered into balanced semantic `<bdi>` / `<bdi dir="ltr">` / `<bdi dir="rtl">` elements with automatic closing on unbalanced spans. Anchor `href` attributes are validated with `sanitize_href` / `html.Url.parse` (allowing relative references plus `http:`, `https:`, `mailto:`, and `tel:` schemes while rejecting `javascript:`, `data:`, `vbscript:`, and ASCII control bytes), and `target="_blank"` anchors automatically enforce `rel="noopener noreferrer"`.
- **`CatalogAudit` v2 Security Checks (`catalog/catalog_audit.blood`):**
  - `AuditIssueKind.TerminalHazard`: Scans raw base and target template strings using Blood `0.0.28`'s `std.text.term_hazard_at` / `std.text.is_term_hazard` (allowing legitimate `\n` and `\t` whitespace) to catch NUL/CR/ESC/C0/C1 control sequences, `U+2028..=U+2029`, and BiDi Trojan-Source spoofing controls (`U+061C`, `U+200E..=U+200F`, `U+202A..=U+202E`, `U+2066..=U+2069`) before templates reach CLI/TUI terminals, formatting details with safe `U+XXXX` hex codes.
  - `AuditIssueKind.DisallowedHtmlTag`: Flags inline MF2 tags outside the HTML allowlist (and malformed void/non-void usage of `br`/`wbr`) in CI before runtime rendering strips them, exportable via `AuditReport.to_json()` and `AuditReport.to_sarif()` (SARIF `2.1.0`).

### Companion Package Security Controls (`i18n.http`, `i18n.tui`, `i18n.ui`, `i18n.time`)

- **`i18n.http` Open-Redirect & Header Hygiene:**
  - `detect_locale_from_parts` requires a single leading `'/'` and rejects protocol-relative `"//..."` and backslash `"/\..."` paths as well as `/<locale>//...` and `/<locale>/\...` sequences that would strip into open redirects (`"//evil.com"`, `"/\evil.com"`).
  - Cookie locales are bounded by `i18n.MAX_LOCALE_TAG_LEN` and matched strictly against `NegotiateOptions.supported`; invalid or unsupported cookie tags fall through cleanly to `Accept-Language`.
  - `apply_locale_headers`, `with_locale_headers`, and `with_typed_locale_headers` merge `Accept-Language` into `Vary` without duplicating existing tokens or clobbering `Vary: *`.
  - `build_hreflang_links` and `render_hreflang_tags` restrict URLs strictly to `http://`, `https://`, or safe path-relative `/` URLs (rejecting `mailto:`, `tel:`, `//`, `/\`, `javascript:`, and `data:`), validate with `html.Url.parse`, enforce `MAX_HREFLANG_URL_LEN` and `MAX_URL_PATH_LEN`, and attribute-escape outputs via `html.escape_attr_into`.
- **`i18n.tui` Terminal Hazard & OSC 8 Hardening:**
  - `sanitize_terminal_text` and all ANSI / `tui.View` renderers (`parts_to_ansi`, `format_mf2_ansi`, `localizer_ansi`, `render_parts`, `render_localizer`) sanitize every `.Text` span via `std.text.escape_term_hazards`, neutralizing `ESC` (`\x1b`), C0/C1 controls, `DEL`, line/paragraph separators, and BiDi Trojan-Source overrides (`U+202A..U+202E`, `U+2066..U+2069`, `U+200E..U+200F`, `U+061C`).
  - `sanitize_link_url` rejects any URL containing ASCII control bytes (`<= 0x1F` or `0x7F`) or `std.text.term_hazard_at` matches before validating via `html.Url.parse`, blocking `javascript:`, `data:`, `vbscript:`, and OSC 8 escape injection without mutating unsafe strings. SGR resets and OSC 8 terminators (`\x1b]8;;\x1b\\`) are balanced automatically and emitted only when enabled and opened.
- **`i18n.ui` XSS-Safe Rich Text, Links & Hardened `ui.Alert`:**
  - `safe_link_href` validates link `href` attributes via `html.Url.parse` (matching core `parts_to_html` allowed schemes), and `parts_to_rich_doc` / `render_parts_interactive` bound nested tag stacks by `i18n.MAX_TEMPLATE_DEPTH`.
  - `localized_alert` and `localizer_alert` enforce all `ui.Window.show_alert` safety invariants via a total byte-scan `ensures` contract (`alert_text_valid`), stripping embedded NUL bytes, truncating cleanly on UTF-8 scalar boundaries (`<= 4096` B for `title`/`message`, `<= 256` B for `confirm`/`cancel`), preserving non-empty `title`/`confirm` fallbacks, short-circuiting empty `message_key`, and returning `.None` on empty sanitized `cancel`.
- **`i18n.time` Bounds & Path Safety:**
  - `unix_secs_to_timestamp` and MF2 `:time:zoned` range-check Unix seconds against `[MIN_TIMESTAMP_SECS, MAX_TIMESTAMP_SECS]` before computing `std.time.Timestamp { ns: unix_secs * 1_000_000_000i64 }`, failing recoverably with `i18n.time.Error.TimestampOutOfRange` instead of trapping on `i64` overflow.
  - `load_zone` and `load_zone_from_dir` enforce `MAX_ZONE_ID_LEN` (`128`) and `time.is_valid_zone_name` path-traversal validation before delegating to `pkg/time`.

## Supported Versions

Security fixes target the latest `1.x` release (`1.3.x`) on Blood `0.0.28`.
