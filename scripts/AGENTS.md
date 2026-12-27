# `scripts/` Agent Map

Path-scoped rules for deterministic verification sensors, release gates, and git hook integration.

## Non-Discoverable Invariants

1. **Sensor Split:**
   - `scripts/check-harness.py`: AI harness, 3-role ownership, vendor-file ban, `AGENTS.md` line caps (`<= 100` root, `<= 80` nested), progressive skill schema, `docs/stale-claims.txt`, Markdown links/anchors, CI SHA pins, and 15-README parity.
   - `scripts/check-arch.py`: Pure-Blood `caps: []` / zero-FFI / zero-`std.Unsafe`, core-to-message layering, `tests/bench_tests.blood` `--entry` lockstep, `@tag("fuzz")` enforcement, DoS bounds constants, `html.Url.parse` guard, and `examples/` isolation.
2. **Single Gate & Hook Lockstep:**
   - `scripts/gate.sh` is the canonical 8-stage verifier executed locally and in CI.
   - `.githooks/pre-commit` MUST run both `check-harness.py` and `check-arch.py` and match `scripts/gate.sh` on every `blood lint --dead --entry ...` flag.
   - Never place `.md` or non-shell files inside `.githooks/` because `gate.sh` and `pre-commit` run `bash -n .githooks/*`.
3. **Portability & Size:**
   - Use only stock `python3` stdlib and POSIX/bash tools; zero third-party Python deps.
   - Keep every `.py`, `.sh`, and `.githooks/*` file `<= 500` lines soft (`<= 650` hard), passing `bash -n`, with zero `U+2014` em dashes or local home paths.
