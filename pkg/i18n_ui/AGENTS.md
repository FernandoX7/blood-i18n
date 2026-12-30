# `pkg/i18n_ui` Agent Map

Pure-Blood `ui` companion (`Package { name: "i18n.ui", caps: [] }`, `namespace i18n.ui`) providing RTL layout mirroring, `ui.tokens.RichDoc` rich-text conversion, `ui.View` `MessagePart` rendering, and hardened localized `ui.Alert` builders (`localized_alert`, `localizer_alert`).

## Non-Discoverable Invariants

1. **Zero FFI / Zero C / `caps: []` in `pkg/i18n_ui`:**
   - Never add `ffi:`, `allow_ffi`, `allow_callbacks`, `grants:`, `std.Unsafe`, `std.sys.*`, `std.perf.Bencher`, or C files inside `pkg/i18n_ui/`.
   - `pkg/i18n_ui/package.blood` omits `toolchain:` (owned by root `workspace.blood`).
2. **Code, Lexicon & File Caps:**
   - Root `blood-lint.json` (`{"lexicon": true}`) applies with `0` findings and `0` `blood lint --dead` findings.
   - Keep `100%` `///` doc comments on all `pub` items, `<= 500` lines soft per `.blood` file, and zero `U+2014` em dashes.
   - `StylePalette` MUST NOT derive `Show` (`ui.Style` has no `Show`).
   - Bound tag stacks to `i18n.MAX_TEMPLATE_DEPTH` and validate all `{#link}` URLs via `i18n.sanitize_href` (`safe_link_href`), rejecting `javascript:`, `data:`, `vbscript:`, and control bytes.
3. **Verification:**
   - `blood check`
   - `blood lint --json`
   - `blood test i18n.ui`
   - `blood test i18n.ui --fuzz 10s --tag fuzz`
   - `blood map --docs 'i18n.ui.*'`
