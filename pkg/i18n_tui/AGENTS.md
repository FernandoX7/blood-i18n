# `pkg/i18n_tui` Agent Map (`i18n.tui`)

First-party terminal & `pkg/tui` internationalization companion (`namespace i18n.tui`, `caps: [.Env]`, role: `ecosystem-bridges-engineer`).

## Responsibilities & Security Boundaries

- **Terminal Hazard Neutralization:** All untrusted/formatted `.Text` segments MUST pass through `sanitize_terminal_text` (`std.text.escape_term_hazards`) before reaching ANSI buffers or `tui.View.span` / `tui.View.link_span`.
- **Strict OSC 8 & Link Validation:** `sanitize_link_url` MUST reject `.None` on any ASCII control byte (`<= 0x1F` / `0x7F`) or `std.text.term_hazard_at` match (never strip/mutate unsafe bytes), then delegate to `i18n.sanitize_href` (allowing relative, `http:`, `https:`, `mailto:`, `tel:` only). Blocked `{#link}` tags MUST be downgraded to `.Other` so unsafe links receive no hyperlink styling.
- **ANSI SGR & OSC 8 Invariants:**
  - Bounded tag stack (`<= i18n.MAX_TEMPLATE_DEPTH`).
  - Never emit `\x1b[0m` or SGR escapes when `enable_color == false`.
  - Emit OSC 8 close `\x1b]8;;\x1b\\` ONLY when an OSC 8 link was actually opened.
- **Purity & Hygiene:** Zero `std.Unsafe`, zero `ffi:` / `extern service`, zero `std.sys.*` services, zero `U+2014`, `<= 500` lines soft per `.blood` file, `100%` `///` docs, and `0` `blood lint --json` (`lexicon: true`) findings.

## Verification Commands

```sh
blood check
blood lint --json
blood test i18n.tui
blood test i18n.tui --fuzz 10s --tag fuzz
blood map --docs 'i18n.tui.*'
```
