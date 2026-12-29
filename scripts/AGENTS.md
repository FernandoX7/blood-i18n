# `scripts/` Agent Map

Path-scoped rules for deterministic verification sensors, sensor regression tests, release gates, and git hooks on Blood `0.0.26`.

## Non-Discoverable Invariants

1. **Modular Sensor Layout (stdlib-only, `<= 400` lines enforced per `.py` module):**
   - Entrypoints: `check-harness.py`, `check-arch.py`, `test-sensors.py` (each sets `sys.dont_write_bytecode = True` before local imports).
   - Shared helpers: `blood_lexer.py`, `arch_localizer.py`, `yaml_frontmatter.py`, `yaml_flow.py`, `yaml_subset.py`, `ci_audit.py`, `markdown_links.py`, and test modules `sensor_tests_{arch,harness,ci,localizer}.py`.
2. **Zero-Bytecode Discipline:**
   - Never leave `__pycache__/` or `*.pyc` artifacts; shell scripts MUST export `PYTHONDONTWRITEBYTECODE=1` and invoke `python3 -B`.
3. **Subfolder, Pure-Service, Lexicon & WASM Budget Enforcement:**
   - `check-arch.py` recursively scans root and internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/`, `gen/`), skips `tools/`, rejects child `package.blood` manifests inside subfolders, verifies root `blood-lint.json` (`{"lexicon": true}`), enforces purity for `service Localizer`, `service DataProvider`, and `service Mf2Functions` via `arch_localizer.py`, and requires `WASM_MAX_BYTES` in `scripts/verify-wasm.sh` plus `cldrgen.py --check` and `verify-codegen.sh` in `scripts/gate.sh`.
   - `scripts/verify-examples.sh` and `scripts/verify-wasm.sh` stage all library `.blood` files recursively (excluding `tools/`); `verify-wasm.sh` fails if `i18n_probe.wasm` exceeds `WASM_MAX_BYTES` (`360,000` B).
4. **Single Gate & Hook Lockstep:**
   - `scripts/gate.sh` runs `check-harness.py`, `check-arch.py`, `test-sensors.py`, `tools/cldrgen/cldrgen.py --check`, and `tools/conformancegen/conformancegen.py --check` in stage `[1/8]`, followed by `blood check`, `blood lint --dead` + `blood lint --json` (zero lexicon findings), tests, `--release --guard`, examples, and 0-import WASM + byte budget.
   - `.githooks/pre-commit` MUST run `check-harness.py` and `check-arch.py`, run `test-sensors.py` when `scripts/`, `.githooks/`, or `docs/stale-claims.txt` are staged, run `tools/cldrgen/cldrgen.py --check` and `tools/conformancegen/conformancegen.py --check` when `tools/`, `data/`, or `tests/conformance_*` are staged, trigger `blood check`, `blood lint --dead`, and `blood lint --json` (zero lexicon findings) on staged `*.blood`, `package.*`, or `blood-lint.json`, and match `scripts/gate.sh` on every `blood lint --dead --entry ...` flag.
   - Never place `.md` or non-shell files inside `.githooks/` because `gate.sh` and `pre-commit` run `bash -n .githooks/*`.
5. **Fallback Parity:**
   - `ci_audit.py` + `yaml_subset.py` MUST enforce CI write-permission, flow `jobs: { ... }`, anchor/alias, job-level `timeout-minutes`, SHA-pin, and `persist-credentials: false` rules even when neither `ruby` nor `PyYAML` is installed.
