---
name: blood-i18n-contributor
description: "Mandatory Blood 0.0.25 Live-Blood Ground-Truth Protocol, caps: [] zero-FFI discipline, CLDR verification workflow, MF2 testing, 0-import WASM proof, runnable examples check, and 15-language README parity checks for blood-i18n."
---

# `blood-i18n` Contributor Playbook (`Blood 0.0.25`)

## 1. Mandatory Live-Blood Ground-Truth Protocol

Never guess Blood syntax, stdlib APIs, package manifests, or compiler flags. Before writing or modifying Blood code in `blood-i18n`, run:

```sh
# 1. Confirm pinned toolchain version (package.blood: toolchain: "0.0.25")
blood --version

# 2. Consult built-in compiler & stdlib guides for this exact release
blood guide list
blood guide overview
blood guide std
blood guide bytes
blood guide ownership
blood guide effects
blood guide testing
blood guide packages
blood guide perf
blood guide style
blood guide traps

# 3. Inspect live module & dependency signatures
blood map --sig 'std.text.*'
blood map --sig 'std.time.*'
blood map --sig 'std.json.*'
blood map --sig 'decimal.*'
blood map --sig 'html.*'
blood map --sig 'verify.*'
blood show decimal.Decimal
```

## 2. `caps: []` Zero-FFI Discipline

- Root `package.blood` declares `caps: []` with dependencies `decimal` and `html` (`test_deps: [verify]`).
- Never add `ffi:`, `allow_ffi`, `unsafe`, or host capability requirements (`needs { std.sys.Env }`, `.Fs`, `.Clock`, `.Net`, `.Stdio`) to library modules.
- Pass host-provided data explicitly as pure values (for example `detect_env_locale(env: std.sys.EnvMap)` accepts an already-captured `EnvMap` so the library itself stays `caps: []`).
- Keep `blood bench` routines inside `tests/bench_tests.blood` so downstream packages never pull `std.perf.Bencher`.
- Keep stdio examples inside `examples/` under `examples/package.blood` (`caps: [.Stdio]`) so root `blood check` keeps `i18n` strictly capability-free.

## 3. Verified `Blood 0.0.25` Safety & Performance Idioms

1. **Overflow-Safe Bounds Checks:** Default `@overflow(trap)` exits `101` on integer overflow even in `--release`. On untrusted offsets/lengths, always check `a > limit || b > limit - a` instead of `a + b > limit`.
2. **Signed Extreme Safety:** Use `std.i64.unsigned_abs(n)` before formatting signed integers so `std.i64.MIN` never traps.
3. **Zero-Allocation Hot Paths:** Expose buffer-reusing `*_into(..., mut out: std.bytes.Bytes)` variants alongside convenience string wrappers, and verify allocations stay zero via `@budget(max_heap_allocs: 0)` in tests.
4. **ASCII Boundary Slicing:** Validate ASCII subtags/delimiters before slicing `str` so UTF-8 character boundaries never split mid-codepoint.
5. **Test Tagging:** Tag VM tape fuzz tests `(seed: u64, mut t: std.Tape)` with `@tag("fuzz")` so native `--release --guard` and `--asan` pass `--skip-tag fuzz` while `blood test --fuzz 10s --tag fuzz` drives coverage-guided VM search.

## 4. CLDR & MessageFormat 2.0 Verification Workflow

- **CLDR Plurals & Formatting:** Verify 6-form plural rules (`Zero`, `One`, `Two`, `Few`, `Many`, `Other`), `PluralOperands` (`i, v, w, f, t, c`), Western `3,3` vs Indian `3,2` grouping, `parse_decimal`, ISO 4217 0/2/3 minor-unit currencies, and `RelativeStyle.Auto` (`yesterday`/`today`/`tomorrow`) in `tests/*_tests.blood`.
- **MF2 & XSS-Safe Rich Text:** Test `.input`, `.local`, `.match` multi-selector resolution, inline `{#bold}` / `{#link href=$url}` spans, and confirm `parts_to_html` / `format_mf2_html` escapes text and strips `javascript:`, `data:`, and `vbscript:` URLs via `html.Url.parse`.
- **CatalogAudit:** Test `AuditOptions { check_plural_branches: true, .. }` to catch missing CLDR plural branches (for example Polish 4-form `one`/`few`/`many`/`other`) and placeholder mismatches.

## 5. 0-Import WASM Proof & Runnable Examples

- `./scripts/verify-wasm.sh` copies `i18n` into an isolated temp workspace with a `wasm32-unknown-unknown` cdylib probe, compiles with `--release --opt z --frozen`, parses the binary WASM Import Section (`sec_id == 2`) in Python to assert `0` host imports, and executes `i18n_wasm_smoke()` in Node.js `WebAssembly.Instance`.
- `./scripts/verify-examples.sh` compiles and executes all 5 examples in `examples/01..05_*.blood` inside an isolated temp workspace (`blood check --frozen` + `blood run --frozen`) to verify zero broken public APIs.

## 6. 15-Language README Parity & Full Release Gate

Every change must pass `./scripts/gate.sh` (8 stages):
1. `python3 scripts/check-harness.py` + `bash -n scripts/*.sh .githooks/*` (verifies 3-role 100% ownership, zero overlaps, `<= 500` soft / `<= 650` hard line limits, zero `U+2014` em dashes, zero home paths, zero private downstream repo links, zero broken relative links/`#anchor` targets, 15-language README parity across `README.md` and 14 `docs/i18n/README.*.md` files, and `0.0.25`/`0.2.2` sync).
2. `blood check`
3. `blood lint --dead` (with all 10 `i18n.bench_*` `--entry` flags)
4. `blood test`
5. `blood test --release --guard --skip-tag fuzz`
6. `caps: []` / zero-FFI `package.blood` verification
7. `./scripts/verify-examples.sh`
8. `./scripts/verify-wasm.sh`

Deep verification before tagging:
```sh
blood test --fuzz 10s --tag fuzz
blood test --asan --skip-tag fuzz
blood bench --samples 5
```
