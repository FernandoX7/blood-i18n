# Security Policy

## Reporting a Vulnerability

Please report security issues privately rather than opening a public GitHub issue or posting exploit details before a fix is released.

- Use GitHub's private security advisory reporting ("Report a vulnerability" under the repository Security tab) when available, or contact the maintainer privately with reproduction steps, affected Blood toolchain version, and minimal failing input.
- Allow reasonable time for triage, patch verification, and release tagging prior to public disclosure.

## Security & Robustness Invariants

`blood-i18n` is designed to process untrusted HTTP headers, user-supplied locale strings, numeric inputs, translation templates, and JSON catalog payloads safely (`caps: []`, zero FFI, zero `std.Unsafe`).

### Bounded Resource Limits (DoS Protection)

All public parsers enforce strict upfront bounds in `i18n.blood` using overflow-safe arithmetic (`a > limit || b > limit - a`):

| Constant | Default Limit | Protects |
|---|---|---|
| `MAX_LOCALE_TAG_LEN` | `128` bytes | `Locale.parse`, `parse_posix_locale` |
| `MAX_VARIANT_COUNT` | `8` subtags | `Locale.parse` variant subtags |
| `MAX_ACCEPT_LANGUAGE_LEN` | `4,096` bytes | `parse_accept_language` |
| `MAX_ACCEPT_LANGUAGE_ITEMS` | `64` items | `parse_accept_language` |
| `MAX_NUMBER_PARSE_LEN` | `128` bytes | `parse_decimal` |
| `MAX_TEMPLATE_LEN` | `65,536` bytes | `format_message`, `format_mf2`, `validate_template` |
| `MAX_TEMPLATE_DEPTH` | `16` levels | Nested plural/select/markup recursion |
| `MAX_TEMPLATE_BRANCHES` | `64` branches | ICU1 plural/select and MF2 `.match` variants |
| `MAX_MF2_DECLS` | `32` declarations | MF2 `.input` / `.local` declarations |
| `MAX_MF2_SELECTORS` | `8` selectors | MF2 `.match` selector tuple width |
| `MAX_JSON_CATALOG_LEN` | `4,194,304` bytes (4 MiB) | `Catalog.from_json`, `Catalog.merge_json` |
| `MAX_JSON_CATALOG_DEPTH` | `16` levels | Nested JSON object flattening |
| `MAX_JSON_CATALOG_KEYS` | `65,536` keys | Flattened catalog entry count |

### XSS-Safe HTML Rendering (`parts_to_html` / `format_message_html`)

- Literal text and interpolated argument strings are HTML-escaped via `html.escape_text_into`.
- Only allowlisted inline semantic tags (`strong`/`bold`, `b`, `em`/`italic`, `i`, `u`, `del`/`s`, `code`, `kbd`, `mark`, `small`, `sub`, `sup`, `span`, `a`/`link`, `br`, `wbr`) are emitted. Non-allowlisted tags such as `script`, `iframe`, or `style` are stripped while keeping inner text escaped.
- Anchor `href` attributes are validated with `html.Url.parse` (allowing relative references plus `http:`, `https:`, `mailto:`, and `tel:` schemes, while rejecting `javascript:`, `data:`, `vbscript:`, and ASCII control bytes), and `target="_blank"` anchors automatically enforce `rel="noopener noreferrer"`.

## Supported Versions

Security fixes target the latest `0.2.x` release on Blood `0.0.25`.
