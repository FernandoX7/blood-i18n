---
name: blood-ground-truth
description: "Query live Blood 0.0.25 compiler ground truth (guide, map, show) and enforce caps: [] zero-FFI, overflow-safe bounds, unsigned_abs, zero-alloc *_into, and @tag(fuzz) idioms. Use before writing or modifying any .blood code or package manifests."
---

# Blood `0.0.25` Live Ground-Truth & Safety Protocol

## 1. Live Compiler Ground Truth (Mandatory Before Editing `.blood`)

Never guess Blood syntax, stdlib APIs, package manifests, or compiler flags. Query the pinned `blood 0.0.25` toolchain first:

```sh
blood --version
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

blood map --sig 'std.text.*'
blood map --sig 'std.time.*'
blood map --sig 'std.json.*'
blood map --sig 'decimal.*'
blood map --sig 'html.*'
blood map --sig 'verify.*'
blood show decimal.Decimal
```

Use `blood map --sig 'i18n.*'` to inspect live package exports rather than relying on prose inventories.

## 2. `caps: []` Zero-FFI & Pure-Blood Discipline

- Root `package.blood` declares `caps: []` with pure-Blood dependencies `decimal`, `html`, and test dependency `verify`.
- Never add `ffi:`, `allow_ffi`, `allow_callbacks`, `grants:`, `extern service`, `@export`, `@c_fn`, `c"..."`, `std.Unsafe`, `std.os.*`, `std.ffi.*`, `std.perf.Bencher`, or host services (`std.sys.*` other than pure data `std.sys.EnvMap`) to root library modules.
- Pass host values explicitly as pure data (for example `detect_env_locale(env: std.sys.EnvMap)` accepts an already-captured `EnvMap`).
- Keep benchmarks strictly in `tests/bench_tests.blood` and stdio demos strictly in `examples/` (`examples/package.blood`).
- Preserve strict downward layering: core modules (`locale*`, `negotiate`, `plural*`, `number*`, `currency`, `units`, `datetime*`, `relative_time`, `display_names*`, `list`) must never reference upper-layer messaging, catalog, HTML, or JSON modules.

## 3. Verified Safety & Performance Idioms

1. **Overflow-Safe Bounds:** Default `@overflow(trap)` traps with exit `101` even in `--release`. On untrusted offsets/lengths, check `a > limit || b > limit - a` instead of `a + b > limit`.
2. **Signed Extremes:** Call `std.i64.unsigned_abs(n)` before formatting signed integers so `std.i64.MIN` never traps.
3. **Zero-Allocation Hot Paths:** Provide buffer-reusing `*_into(..., mut out: std.bytes.Bytes)` writers alongside string wrappers and guard them with `@budget(max_heap_allocs: 0)` tests.
4. **ASCII Boundary Slicing:** Validate ASCII delimiters/subtags before slicing `str` so UTF-8 codepoints never split mid-sequence.
5. **VM Fuzz Tagging:** Annotate every `(seed: u64, mut t: std.Tape)` fuzz test with `@tag("fuzz")` so `--release --guard --skip-tag fuzz` and `--asan --skip-tag fuzz` exclude it while `blood test --fuzz 10s --tag fuzz` drives coverage-guided search.
6. **Module Size & Hygiene:** Keep every `.blood` file `<= 500` lines soft target (`<= 650` hard limit), zero `U+2014` em dashes, and zero `blood lint --dead` findings.
