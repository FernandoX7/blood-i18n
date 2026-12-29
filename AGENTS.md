# blood-i18n Agent Map

Pure-Blood (`0.0.26`) i18n/l10n library (`Package { name: "i18n", version: "0.5.0", caps: [] }`) with Blood Lexicon enforcement (`blood-lint.json` `{"lexicon": true}`), Blood `pkg/` internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/` under flat `namespace i18n`, plus `gen/` under `namespace i18n.gen`), targeting native macOS/Linux, Blood VM, and 0-import `wasm32-unknown-unknown` (`<= 360,000` B).

**Live-Blood Ground Truth & Freshness:** Never guess Blood syntax, stdlib APIs, or flags. At the start of every session run `blood --version` and `blood update --check` (plus check the latest `anomalyco/blood` release `UPGRADE.md` / `api-diff.txt`), then query `blood guide <topic>`, `blood map --sig 'i18n.*'`, and `blood show <symbol>` before editing `.blood` code. See [docs/ROADMAP.md](docs/ROADMAP.md) for the public pre-1.0 roadmap.

## Boundaries

| Scope | ALWAYS (Autonomous) | ASK FIRST (Confirm) | NEVER (Hard Stop) |
|---|---|---|---|
| **Code & Caps** | Keep `caps: []`, zero FFI, zero `std.Unsafe`, `blood-lint.json` `{"lexicon": true}`, `a > limit \|\| b > limit - a`, and `std.i64.unsigned_abs`. | Add/bump deps, `toolchain`, or `version`; break exported `i18n.*` APIs. | Add host capabilities (`.Stdio`, `.Fs`, `.Net`, `.Clock`, `std.sys.Env`, etc.), child `package.blood` in subfolders, `ffi:`, `extern service`, `std.Unsafe`, or `std.perf.Bencher` to library `*.blood`. |
| **Roles & Harness** | Stay within one role in `.agents/roles/`; update nested `AGENTS.md` or `docs/stale-claims.txt` when invariants change. | Change 3-role ownership boundaries or relax harness/arch gates. | Add vendor-specific agent files/dirs; bloat root `AGENTS.md` past 100 lines. |
| **Tests & Gates** | Run `./scripts/gate.sh`; keep `@tag("fuzz")` on VM tape fuzzers, `@budget(max_heap_allocs: 0)` guards, and WASM byte budget intact. | Change CI SHA pins, workflow permissions, or release tags. | Skip, delete, or weaken existing tests/budgets; commit private repo links. |

## Exact Verification Commands

```sh
./scripts/gate.sh                      # Full 8-stage gate (harness, arch, sensor tests, cldrgen+conformancegen --check, check, lint --dead + lexicon JSON, test, guard, examples, 0-import wasm32 + budget)
python3 -B scripts/check-harness.py    # AI harness, vendor ban, AGENTS.md caps, stale claims, links, CI & 15-README parity
python3 -B scripts/check-arch.py       # Pure-Blood caps: [], lexicon opt-in, subfolder/service purity, WASM budget, bench --entry sync, @tag("fuzz") & examples
python3 -B scripts/test-sensors.py     # Permanent adversarial regression suite for sensors, YAML/CI fallback & pre-commit hook
python3 -B tools/cldrgen/cldrgen.py --check # Offline SHA-256 lock + byte-for-byte determinism check for CLDR v48 Blood tables & BDAT packs
python3 -B tools/conformancegen/conformancegen.py --check # Offline SHA-256 lock + byte-for-byte check for MF2 WG & CLDR v48 conformance tables
blood test --fuzz 10s --tag fuzz       # Coverage-guided VM fuzzing across all 22 fuzz targets
blood test --asan --skip-tag fuzz      # Native AddressSanitizer suite
blood bench --samples 5                # Statistical microbenchmarks (-O3; use --compare for diffs)
```

One-time local hook setup: `git config core.hooksPath .githooks`

## Scoped Subtree Maps (`AGENTS.md`)

Read the nearest subtree `AGENTS.md` when working inside these directories:

| Path | Non-Discoverable Scope |
|---|---|
| [.agents/AGENTS.md](.agents/AGENTS.md) | Zero-overlap 3-role ownership model (subfolder layout), progressive skills index, and harness enforcement. |
| [tests/AGENTS.md](tests/AGENTS.md) | Test ownership split, `@tag("fuzz")` & Blood `0.0.26` `Tape` rules, `bench_*` `--entry` lockstep, and `@budget` guards. |
| [examples/AGENTS.md](examples/AGENTS.md) | Isolated `caps: [.Stdio]` package contract and recursive subfolder staging in `scripts/verify-examples.sh`. |
| [docs/AGENTS.md](docs/AGENTS.md) | 15-language README parity rules, factual Blood `0.0.26` benchmark sourcing, and `docs/stale-claims.txt`. |
| [scripts/AGENTS.md](scripts/AGENTS.md) | Modular deterministic sensors, subfolder/service/lexicon/WASM-budget guards, `test-sensors.py`, and `gate.sh`/`pre-commit` lockstep. |
| [tools/AGENTS.md](tools/AGENTS.md) | Offline stdlib-only CLDR v48 generator (`tools/cldrgen/`), SHA-256 lock, `.bdat` reproducibility, and package-staging exclusion. |
| [.github/AGENTS.md](.github/AGENTS.md) | CI toolchain/SHA256 pin sync, 40-char Action SHA pinning, and least-privilege workflow rules. |

## Progressive Skills (`.agents/skills/`)

Load metadata at startup; read the full `SKILL.md` only when the task matches:

- [`blood-ground-truth`](.agents/skills/blood-ground-truth/SKILL.md): Live Blood `0.0.26` compiler queries, `caps: []` zero-FFI discipline, `lexicon: true`, overflow-safe & zero-alloc idioms.
- [`cldr-data-pipeline`](.agents/skills/cldr-data-pipeline/SKILL.md): Offline SHA-256-pinned CLDR v48 codegen (`tools/cldrgen/`), baked `data/cldr_*.blood`, `.bdat` packs, and pure `service DataProvider`.
- [`cldr-mf2-standards`](.agents/skills/cldr-mf2-standards/SKILL.md): BCP 47, RFC 9110/4647, CLDR v48 plurals/months/symbols, `decimal.Decimal`/ISO 4217, MF2, XSS-safe HTML & `CatalogAudit`.
- [`release-docs-verification`](.agents/skills/release-docs-verification/SKILL.md): 8-stage release gate, 0-import WASM + byte-size budget, examples, 15-README parity, fuzz/ASan/bench & harness checks.
