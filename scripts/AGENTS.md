# `scripts/` Agent Map

Path-scoped rules for deterministic verification sensors, sensor regression tests, release gates, and git hooks on Blood `0.0.28`.

## Non-Discoverable Invariants

1. **Modular Sensor Layout (stdlib-only, `<= 400` lines enforced per `.py` module):**
   - Entrypoints: `check-harness.py`, `check-arch.py`, `test-sensors.py` (each sets `sys.dont_write_bytecode = True` before local imports).
   - Shared helpers: `blood_lexer.py`, `arch_docs.py`, `arch_localizer.py`, `arch_workspace.py`, `yaml_frontmatter.py`, `yaml_flow.py`, `yaml_subset.py`, `ci_audit.py`, `markdown_links.py`, and test modules `sensor_tests_{arch,harness,ci,localizer,workspace}.py`.
2. **Zero-Bytecode Discipline:**
   - Never leave `__pycache__/` or `*.pyc` artifacts; shell scripts MUST export `PYTHONDONTWRITEBYTECODE=1` and invoke `python3 -B`.
3. **Workspace, Capability, Subfolder, Pure-Service, Lexicon & WASM Budget Enforcement:**
   - `arch_workspace.py` enforces `workspace.blood` (`toolchain`, `members: ["pkg/*"]`, allowed `grants` with `source: .Blood`, zero grants targeting `i18n`), `examples/package.blood` & `scripts/verify-examples.sh` `grants` (`source: .Blood`), per-member `pkg/*/package.blood` isolation (no `toolchain:`, `pkg/i18n` `caps: []`), companion source purity (`std.sys.Fs` only in `pkg/i18n_time/`, zero `std.sys.*` services in `i18n.http`/`i18n.ui`/`i18n.tui`), and version sync (`1.3.1`).
   - `check-arch.py` recursively scans `pkg/i18n/` internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/`, `gen/`), enforces `Localizer`/`DataProvider`/`Mf2Functions`/`ZonedFunctions` purity via `arch_localizer.py`, checks `@tag("fuzz")` across `pkg/*/tests/`, and checks `WASM_MAX_BYTES` + `cldrgen.py --check` + `verify-codegen.sh` + all examples.
4. **Single Gate & Hook Lockstep:**
   - `scripts/gate.sh` runs `check-harness.py`, `check-arch.py`, `test-sensors.py`, `cldrgen.py --check`, and `conformancegen.py --check` in `[1/8]`, followed by `blood check`, `blood lint --dead` + `blood lint --json` + `arch_docs.py`, tests, `--release --guard`, `pkg/i18n/package.blood` `caps: []` check, `verify-examples.sh`, `verify-codegen.sh`, and `verify-wasm.sh`.
   - `.githooks/pre-commit` MUST match `scripts/gate.sh` on every `blood lint --dead --entry ...` flag, run `blood lint --json` + `scripts/arch_docs.py`, and trigger on `workspace.blood`, `pkg/*/package.blood`, `tools/`, `pkg/i18n/data/`, `pkg/i18n/tests/conformance_*`, and `*.blood`.
   - Never place `.md` or non-shell files inside `.githooks/`.
5. **Fallback Parity & URL-Host Safety:**
   - `ci_audit.py` + `yaml_subset.py` MUST enforce CI/release `BLOOD_VERSION` + `BLOOD_LINUX_X86_64_SHA256` sync, write-permission, flow `jobs: { ... }`, anchor/alias, job-level `timeout-minutes`, SHA-pin, and `persist-credentials: false` rules even without `ruby` or `PyYAML`.
   - `markdown_links.py` MUST validate external URLs (`img.shields.io` badge-row detection, `https://tinyblood.com/` check) via `urllib.parse.urlparse` scheme/hostname/path checks (never raw domain substring matching; CodeQL CWE-20) and linear-time HTML attribute regexes.
