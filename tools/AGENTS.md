# `tools/` Agent Map

Path-scoped rules for the offline, stdlib-only Unicode CLDR v48 (`tools/cldrgen/`) and conformance (`tools/conformancegen/`) generators.

## Non-Discoverable Invariants

1. **Role Ownership Split:**
   - `core-standards-engineer`: `tools/cldrgen/` (generator scripts, `cldr-lock.json`, compact IR `data/cldr-48.2.3-ir.json.gz`).
   - `docs-qa-release-auditor`: `tools/AGENTS.md`, `tools/conformancegen/` (`conformancegen.py`, `conformance-lock.json`, offline MF2 WG & CLDR v48 snapshots).
2. **Offline Determinism & SHA-256 Pinning:**
   - Both generators must remain 100% Python standard library (`python3 -B`, zero third-party packages, zero `__pycache__` or `*.pyc`).
   - Upstream Unicode archives/suites are pinned by exact SHA-256 in `cldr-lock.json` and `conformance-lock.json`; normal builds, CI, and `./scripts/gate.sh` never access the network.
   - `cldrgen.py --check` verifies all 12 generated `pkg/i18n/data/{cldr,unicode}_*.blood` modules (UAX #15 NFD/CCC/NFC delegate to `std.text`) + 3 `.bdat` profiles (16-section BDAT v1); `conformancegen.py --check` verifies byte-for-byte reproducibility of `pkg/i18n/tests/conformance_{mf2,cldr,text}_data.blood`.
3. **WASM Budget & Exclusion from Package Staging:**
   - Generated `--profile core` tables in `pkg/i18n/data/cldr_*.blood` must keep the 0-import `wasm32-unknown-unknown` probe `<= 360,000` B (`./scripts/verify-wasm.sh`), split string pools by feature for tree-shaking, and pass `blood lint --json` (`lexicon: true`) with `0` findings.
   - `tools/` is excluded from library `.blood` scans (`scripts/check-arch.py`, `scripts/arch_localizer.py`, `scripts/verify-examples.sh`, `scripts/verify-wasm.sh`).
4. **File Size & Hygiene:**
   - Keep every `.py` module `<= 500` lines soft target (`<= 650` hard limit), with zero `U+2014` em dashes and zero local home paths.
