# `pkg/i18n_http/` Agent Map

Path-scoped rules for the `i18n.http` companion package (`namespace i18n.http`) bridging `pkg/i18n` with Blood's `http` and `html` packages.

## Non-Discoverable Invariants

1. **Role Ownership (`ecosystem-bridges-engineer`):**
   - Owns all files inside `pkg/i18n_http/` (`AGENTS.md`, `package.blood`, `*.blood`, `tests/*.blood`).
   - Do not modify root `workspace.blood`, `package.lock`, `pkg/i18n/`, or other `pkg/i18n_*` packages from this scope.
2. **Capabilities & Purity:**
   - `pkg/i18n_http/package.blood` declares `caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler]` solely to match the `http` dependency contract.
   - `pkg/i18n_http/*.blood` library modules must remain pure (`needs {}` for negotiation, header, cookie, `Translator` middleware, and HTML/hreflang helpers; `LocalizedHeadersApp` needs only `http.App`), with zero `std.Unsafe`, `ffi:`, `extern service`, `std.sys.*`, or `std.perf.Bencher`.
3. **Security & RFC Invariants:**
   - URL prefix stripping requires a single leading `/` (rejects `//...`, `/\...`, and refuses stripping into `//...` or `/\...` open redirects such as `/de//evil.com` or `/de/\evil.com`), preserves `?query` strings, and never strips partial segments (`/debug` with `de`).
   - Cookie parsing reads a single bounded BCP 47 tag (`i18n.MAX_LOCALE_TAG_LEN`) and falls through to `Accept-Language` / `.Default` when invalid or unsupported.
   - `Vary: Accept-Language` merging preserves existing `Vary` tokens without duplication and leaves `Vary: *` untouched.
   - `hreflang` builders and HTML tag renderers enforce `MAX_HREFLANG_URL_LEN`, restrict URLs strictly to `http://`, `https://`, or safe path-relative references (`/` without `//` or `/\`), and escape attributes with `html.escape_attr_into`.
4. **Hygiene & Verification:**
   - Keep `blood-lint.json` `{"lexicon": true}` at `0` findings, `100%` `///` doc comments on all `pub` items, every `.blood` file `<= 500` lines soft target, and zero `U+2014` em dashes.
   - Verify: `blood check`, `blood lint --json`, `blood test i18n.http`, `blood test i18n.http --fuzz 10s --tag fuzz`, `blood map --docs 'i18n.http.*'`.
