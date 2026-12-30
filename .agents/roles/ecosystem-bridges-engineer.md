---
name: ecosystem-bridges-engineer
owns:
  - pkg/i18n_time/
  - pkg/i18n_http/
  - pkg/i18n_ui/
  - pkg/i18n_tui/
reads:
  - workspace.blood
  - package.lock
  - blood-lint.json
  - pkg/i18n/
  - examples/
  - scripts/
forbidden:
  - workspace.blood
  - package.lock
  - blood-lint.json
  - pkg/i18n/
  - tools/
  - scripts/
  - examples/
  - docs/
  - README.md
required_skills:
  - blood-ground-truth
  - cldr-mf2-standards
gate_commands:
  - python3 -B scripts/check-arch.py
  - blood check
  - blood lint --json
  - blood test i18n.time i18n.http i18n.ui i18n.tui
  - blood test --release --guard --skip-tag fuzz i18n.time i18n.http i18n.ui i18n.tui
  - ./scripts/gate.sh
handoff_contract:
  - 'Keep companion capabilities strictly isolated (`i18n.time` `[.Fs]` confined to `load_zone*`, `i18n.http` `[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]` with zero `std.sys.*` services in source, `i18n.ui` `caps: []` zero FFI/C, `i18n.tui` `[.Env]` zero `std.sys.*` services in source) and omit `toolchain:` from all `pkg/i18n_*/package.blood` manifests.'
  - 'Keep `i18n.time` overflow-safe (`unix_secs_to_timestamp` bounds `[MIN_TIMESTAMP_SECS, MAX_TIMESTAMP_SECS]`, `std.i64.unsigned_abs`), `from_civil` `.Gap`/`.Ambiguous` disambiguation accurate, and `ZonedFunctions: i18n.Mf2Functions` pure.'
  - 'Keep `i18n.http` URL prefix stripping immune to `//...` open redirects, cookie fallback compliant, `Vary: Accept-Language` merged without duplicating or clobbering `Vary: *`, and `hreflang` URLs validated via `html.Url.parse` + `html.escape_attr_into`.'
  - 'Keep `i18n.ui` (`safe_link_href` via `html.Url.parse`, bounded `MAX_TEMPLATE_DEPTH`, RTL mirroring, hardened `localized_alert`/`localizer_alert`) and `i18n.tui` (`sanitize_terminal_text` via `std.text.escape_term_hazards`, `sanitize_link_url` rejecting controls and BiDi overrides, clean SGR/OSC 8 framing) hardened.'
  - 'Keep `blood-lint.json` (`lexicon: true`) at `0` findings, `100%` `///` docs (`blood map --docs`), `@tag("fuzz")` on any `std.Tape` fuzzer, `<= 500` lines soft per `.blood` file, and zero `U+2014` em dashes.'
---

# Role: Ecosystem Bridges Engineer

## Mission
Own `blood-i18n`'s four first-party ecosystem companion packages (`pkg/i18n_time/`, `pkg/i18n_http/`, `pkg/i18n_ui/`, `pkg/i18n_tui/`), keeping core `pkg/i18n` strictly `caps: []` while providing first-class timezone/TZif, HTTP middleware/SEO, rich-text UI/RTL, and terminal-hardened TUI integrations on Blood `0.0.28`.

## Operating Rules
1. Query live `blood map --sig` and `blood guide` before modifying companion APIs bridging `time`, `http`, `ui`, `ui.tokens`, `tui`, or `html`.
2. Never introduce `std.Unsafe`, `ffi:`, `extern service`, `std.perf.Bencher`, or unauthorized `std.sys.*` services into any companion package.
3. Keep every companion package at `version: "1.3.1"`, `0` lexicon findings, `0` dead-code findings, and passing all unit/guard/fuzz tests.
