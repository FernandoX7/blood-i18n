# Security Policy

## Reporting a Vulnerability

Please report security issues privately rather than opening a public GitHub issue or posting exploit details before a fix is released.

- Use GitHub's private security advisory reporting ("Report a vulnerability" under the repository Security tab) when available, or contact the maintainer privately with reproduction steps, affected Blood toolchain version, and minimal failing input.
- Allow reasonable time for triage, patch verification, and release tagging prior to public disclosure.

## Security & Robustness Invariants

`blood-i18n` is designed to process untrusted HTTP headers, user-supplied locale strings, numeric inputs, free-form Unicode text for collation/casing/segmentation, translation templates, binary `.bdat` CLDR data packs, and JSON catalog payloads safely (`caps: []`, zero FFI, zero `std.Unsafe`, and pure algebraic effects `service i18n.Localizer`, `service i18n.DataProvider`, and `service i18n.Mf2Functions` with zero host service leaks).

### Bounded Resource Limits (DoS Protection)

All public parsers enforce strict upfront bounds in `i18n.blood` using overflow-safe arithmetic (`a > limit || b > limit - a`):

| Constant | Default Limit | Protects |
|---|---|---|
| `MAX_LOCALE_TAG_LEN` | `128` bytes | `Locale.parse`, `parse_posix_locale` |
| `MAX_VARIANT_COUNT` | `8` subtags | `Locale.parse` variant subtags |
| `MAX_ACCEPT_LANGUAGE_LEN` | `4,096` bytes | `parse_accept_language` |
| `MAX_ACCEPT_LANGUAGE_ITEMS` | `64` items | `parse_accept_language` |
| `MAX_NUMBER_PARSE_LEN` | `128` bytes | `parse_decimal` |
| `MAX_TEMPLATE_LEN` | `65,536` bytes | `format_message`, `format_mf2`, `validate_template`, `CompiledMessage.compile` |
| `MAX_TEMPLATE_DEPTH` | `16` levels | Nested plural/select/markup recursion |
| `MAX_TEMPLATE_BRANCHES` | `64` branches | ICU1 plural/select and MF2 `.match` variants |
| `MAX_MF2_DECLS` | `32` declarations | MF2 `.input` / `.local` declarations |
| `MAX_MF2_SELECTORS` | `8` selectors | MF2 `.match` selector tuple width |
| `MAX_JSON_CATALOG_LEN` | `4,194,304` bytes (4 MiB) | `Catalog.from_json`, `Catalog.merge_json` |
| `MAX_JSON_CATALOG_DEPTH` | `16` levels | Nested JSON object flattening |
| `MAX_JSON_CATALOG_KEYS` | `65,536` keys | Flattened catalog entry count |
| `MAX_CATALOG_MAP_BYTES` | `16,777,216` bytes (16 MiB) | Combined `std.SecureMap` backing-table bytes in `Catalog` / `CompiledCatalog` |
| `MAX_DATA_BLOB_BYTES` | `33,554,432` bytes (32 MiB) | `BlobProvider.from_bytes` binary `.bdat` CLDR data pack loading (with FNV-1a checksum & offset bounds) |

### HashDoS Hardening & JSON Catalog Memory Budgeting

- **SipHash-Keyed Maps (`std.SecureMap`):** `Catalog` and `CompiledCatalog` store locales and message keys in `std.SecureMap`. Because the core package declares `caps: []` with no `.Random` host capability, `Catalog.new` / `Catalog.from_json` use a deterministic SipHash key, while network services handling untrusted tenant bundles can supply a per-process or per-tenant random key via `Catalog.with_sip_key`, `Catalog.from_json_with_sip_key`, `Catalog.with_budget`, and `Catalog.compile_with_sip_key` (for example using `std.crypto.SipKey.random()` at the host boundary).
- **Fail-Closed `capacity_bytes` Staging Budget:** Before allocating or inserting entries during `Catalog.merge_json` or `Catalog.compile`, `prepare_merge_budget` and `Catalog.compile_with_sip_key` compute projected `std.SecureMap.capacity_bytes` backing-table sizes against `max_map_bytes` (`MAX_CATALOG_MAP_BYTES` by default) and fail atomically with `Error.InputTooLong` before exceeding the ceiling, leaving existing catalog bundles untouched.
- **Pre-Allocation Nested JSON Key-Amplification Cap:** During `flatten_json_object`, each flattened dotted key accumulates `state.key_bytes` checked overflow-safely against `MAX_JSON_CATALOG_LEN` *before* allocating the joined key string, preventing deep nested JSON objects from amplifying a small payload into gigabytes of flattened key strings.
- **Programmatic vs Untrusted Budget Enforcement:** Programmatic construction helpers (`Catalog.insert`, `Catalog.add_locale`) remain infallible for trusted code; untrusted input ingestion (`Catalog.merge_json`, `Catalog.from_json`) and compilation (`Catalog.compile`, `Catalog.compile_with_sip_key`) strictly enforce `max_map_bytes`.

### XSS-Safe HTML & `CatalogAudit` v2 Hazard Detection

- **HTML Rendering (`parts_to_html` / `Localizer.html` / `Translator.html` / `FormatResult.to_html`):** Literal text and interpolated argument strings are HTML-escaped via `html.escape_text_into`. Only the 17 allowlisted inline semantic tags (`strong`/`bold`, `b`, `em`/`italic`, `i`, `u`, `del`/`s`, `code`, `kbd`, `mark`, `small`, `sub`, `sup`, `span`, `bdi`, `a`/`link`, `br`, `wbr`) are emitted; non-allowlisted tags such as `script`, `iframe`, or `style` are stripped while keeping inner text escaped. Runtime BiDi isolate controls (`FSI`/`LRI`/`RLI`..`PDI`) are lowered into balanced semantic `<bdi>` / `<bdi dir="ltr">` / `<bdi dir="rtl">` elements with automatic closing on unbalanced spans. Anchor `href` attributes are validated with `html.Url.parse` (allowing relative references plus `http:`, `https:`, `mailto:`, and `tel:` schemes while rejecting `javascript:`, `data:`, `vbscript:`, and ASCII control bytes), and `target="_blank"` anchors automatically enforce `rel="noopener noreferrer"`.
- **`CatalogAudit` v2 Security Checks (`catalog/catalog_audit.blood`):**
  - `AuditIssueKind.TerminalHazard`: Scans raw base and target template strings using Blood `0.0.26`'s `std.text.term_hazard_at` / `std.text.is_term_hazard` (allowing legitimate `\n` and `\t` whitespace) to catch NUL/CR/ESC/C0/C1 control sequences, `U+2028..=U+2029`, and BiDi Trojan-Source spoofing controls (`U+061C`, `U+200E..=U+200F`, `U+202A..=U+202E`, `U+2066..=U+2069`) before templates reach CLI/TUI terminals, formatting details with safe `U+XXXX` hex codes.
  - `AuditIssueKind.DisallowedHtmlTag`: Flags inline MF2 tags outside the HTML allowlist (and malformed void/non-void usage of `br`/`wbr`) in CI before runtime rendering strips them, exportable via `AuditReport.to_json()` and `AuditReport.to_sarif()` (SARIF `2.1.0`).

## Supported Versions

Security fixes target the latest `0.5.x` release on Blood `0.0.26`.
