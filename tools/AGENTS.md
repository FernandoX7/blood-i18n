# `tools/` Agent Map

Path-scoped rules for the offline, stdlib-only Unicode CLDR v48 code generator (`tools/cldrgen/`).

## Non-Discoverable Invariants

1. **Role Ownership Split:**
   - `core-standards-engineer`: `tools/cldrgen/` (generator scripts, `cldr-lock.json`, compact IR `data/cldr-48.2.3-ir.json.gz`).
   - `docs-qa-release-auditor`: `tools/AGENTS.md`.
2. **Offline Determinism & SHA-256 Pinning:**
   - `tools/cldrgen/` must remain 100% Python standard library (`python3 -B`, zero third-party packages, zero `__pycache__` or `*.pyc`).
   - Upstream Unicode CLDR JSON archives are pinned by exact SHA-256 in `tools/cldrgen/cldr-lock.json`; normal builds, CI, and `./scripts/gate.sh` never access the network.
   - `python3 -B tools/cldrgen/cldrgen.py --check` verifies the lockfile SHA-256s and proves byte-for-byte reproducibility of all 6 generated `data/cldr_*.blood` modules plus `core`, `full`, and subset `.bdat` binary packs.
3. **WASM Budget & Exclusion from Package Staging:**
   - Generated `--profile core` tables in `data/cldr_*.blood` must keep the 0-import `wasm32-unknown-unknown` probe `<= 360,000` B (`./scripts/verify-wasm.sh`), split string pools by feature for tree-shaking, and pass `blood lint --json` (`lexicon: true`) with `0` findings.
   - `tools/` is excluded from library `.blood` scans (`scripts/check-arch.py`, `scripts/arch_localizer.py`, `scripts/verify-examples.sh`, `scripts/verify-wasm.sh`).
4. **File Size & Hygiene:**
   - Keep every `.py` module `<= 500` lines soft target (`<= 650` hard limit), with zero `U+2014` em dashes and zero local home paths.
