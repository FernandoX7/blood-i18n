# `tests/` Agent Map

Path-scoped rules for unit, property (`pkg/verify`), `@budget`, `@tag("fuzz")`, and `blood bench` suites.

## Non-Discoverable Invariants

1. **Role Ownership Split:**
   - `core-standards-engineer`: `locale_tests.blood`, `negotiate_tests.blood`, `plural_tests.blood`, `number_tests.blood`, `currency_tests.blood`, `units_datetime_list_tests.blood`, `display_parse_tests.blood`.
   - `message-catalog-engineer`: `message_catalog_tests.blood`, `mf2_translator_tests.blood`.
   - `docs-qa-release-auditor`: `bench_tests.blood`, `verify_fuzz_tests.blood`, `verify_fuzz_v2_tests.blood`, `AGENTS.md`.
2. **Benchmark Lockstep (`bench_tests.blood`):**
   - `std.perf.Bencher` and `fn bench_*` may exist ONLY in `tests/bench_tests.blood` (never in root `*.blood`).
   - Every non-`priv` benchmark (`fn bench_*` or `std.perf.Bencher` param) MUST be listed as `--entry i18n.<fn>` in BOTH `scripts/gate.sh` and `.githooks/pre-commit` (enforced by `scripts/check-arch.py`).
3. **VM Fuzz Tagging (`@tag("fuzz")`):**
   - Every `test "..." (..., std.Tape)` target MUST carry `@tag("fuzz")` (enforced by `scripts/check-arch.py`).
   - Native guard (`blood test --release --guard --skip-tag fuzz`) and ASan (`blood test --asan --skip-tag fuzz`) skip fuzzers; run `blood test --fuzz 10s --tag fuzz` to exercise them.
4. **Zero-Alloc & Line Budgets:**
   - Never relax `@budget(max_heap_allocs: 0)` guards or delete failing assertions.
   - Keep every `tests/*.blood` file `<= 500` lines soft (`<= 650` hard) and free of `U+2014` em dashes.
