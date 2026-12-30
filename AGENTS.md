# blood-i18n Agent Map

Pure-Blood (`0.0.28`) workspace (`v1.3.0`, `workspace.blood` `members: ["pkg/*"]`, `blood-lint.json` `{"lexicon": true}`): core `i18n` (`pkg/i18n/`, `caps: []`, 0-import `wasm32-unknown-unknown <= 360,000` B) plus companions `i18n.time` (`[.Fs]`), `i18n.http` (`[.Clock, .Fs, .Net, .Process, .Random, .Scheduler]`), `i18n.ui` (`[]`), and `i18n.tui` (`[.Env]`).

**Live-Blood Ground Truth & Freshness:** Never guess Blood syntax, stdlib APIs, or flags. Run `blood --version` and `blood update --check` at session start, then query `blood guide <topic>`, `blood map --sig 'i18n.*'`, and `blood show <symbol>` before editing `.blood` code. See [docs/ROADMAP.md](docs/ROADMAP.md) for the `v1.0.0` SemVer stability policy.

## Boundaries

| Scope | ALWAYS (Autonomous) | ASK FIRST (Confirm) | NEVER (Hard Stop) |
|---|---|---|---|
| **Code & Caps** | Keep `pkg/i18n` `caps: []`, zero FFI/Unsafe, `lexicon: true`, `a > limit \|\| b > limit - a`, and `std.i64.unsigned_abs`. | Add/bump deps, `toolchain`, or `version`; break exported `i18n.*` APIs. | Add host capabilities/FFI/`std.Unsafe`/`std.perf.Bencher` to `pkg/i18n` or child `package.blood` in subfolders; leak `std.sys.*` into `i18n.{http,ui,tui}`. |
| **Roles & Harness** | Stay within one of the 4 roles in `.agents/roles/`; update nested `AGENTS.md` or `docs/stale-claims.txt` when invariants change. | Change 4-role ownership boundaries or relax harness/arch gates. | Add vendor-specific agent files/dirs; bloat root `AGENTS.md` past 100 lines. |
| **Tests & Gates** | Run `./scripts/gate.sh`; keep `@tag("fuzz")` on VM tape fuzzers, `@budget(max_heap_allocs: 0)` guards, and WASM budget intact. | Change CI SHA pins, workflow permissions, or release tags. | Skip, delete, or weaken existing tests/budgets; commit private repo links. |

## Exact Verification Commands

```sh
./scripts/gate.sh                      # Full 8-stage gate (harness, arch, sensors, cldrgen+conformancegen, check, lint, test, guard, examples, codegen, wasm32)
python3 -B scripts/check-harness.py    # AI harness, 4-role ownership, vendor ban, AGENTS.md caps, stale claims, links, CI & 15-README parity
python3 -B scripts/check-arch.py       # Workspace/companion isolation, caps: [], lexicon, subfolder/service purity, WASM budget, bench sync, fuzz & examples
python3 -B scripts/test-sensors.py     # Permanent adversarial regression suite for sensors, YAML/CI fallback & pre-commit hook
python3 -B tools/cldrgen/cldrgen.py --check # Offline SHA-256 lock + byte-for-byte determinism for CLDR v48 Blood tables & BDAT packs
python3 -B tools/conformancegen/conformancegen.py --check # Offline SHA-256 lock + byte-for-byte check for MF2 WG & CLDR v48 conformance
blood test --fuzz 10s --tag fuzz       # Coverage-guided VM fuzzing across all fuzz targets
blood test --asan --skip-tag fuzz      # Native AddressSanitizer suite
blood bench --samples 10               # Statistical microbenchmarks (-O3; use --compare for diffs)
```

One-time local hook setup: `git config core.hooksPath .githooks`

## Scoped Subtree Maps (`AGENTS.md`)

| Path | Non-Discoverable Scope |
|---|---|
| [pkg/i18n/AGENTS.md](pkg/i18n/AGENTS.md) | Core `i18n` `caps: []` purity, zero FFI, subfolder layout, downward core layering, and WASM budget. |
| [pkg/i18n/tests/AGENTS.md](pkg/i18n/tests/AGENTS.md) | Test ownership split, `@tag("fuzz")` & `Tape` rules, `bench_*` `--entry` lockstep, and `@budget` guards. |
| [pkg/i18n_time/AGENTS.md](pkg/i18n_time/AGENTS.md) | `i18n.time` (`caps: [.Fs]` confined to `load_zone*`), overflow-safe DST civil resolution & `:time:zoned`. |
| [pkg/i18n_http/AGENTS.md](pkg/i18n_http/AGENTS.md) | `i18n.http` negotiation security (`//` open-redirect guard), `Vary` merging, `hreflang` & `Localizer` middleware. |
| [pkg/i18n_ui/AGENTS.md](pkg/i18n_ui/AGENTS.md) | `i18n.ui` (`caps: []` zero C/FFI), `RichDoc`, RTL mirroring, `safe_link_href`, and localized `ui.Alert`. |
| [pkg/i18n_tui/AGENTS.md](pkg/i18n_tui/AGENTS.md) | `i18n.tui` (`caps: [.Env]`), `escape_term_hazards`, strict OSC 8 URL sanitization, and `tui.View` RTL helpers. |
| [.agents/AGENTS.md](.agents/AGENTS.md) | Zero-overlap 4-role ownership model, progressive skills index, and harness enforcement. |
| [examples/AGENTS.md](examples/AGENTS.md) | Standalone `examples/` capability contract and full workspace staging in `scripts/verify-examples.sh`. |
| [docs/AGENTS.md](docs/AGENTS.md) | 15-language README parity rules, factual Blood `0.0.28` benchmark sourcing, and `docs/stale-claims.txt`. |
| [scripts/AGENTS.md](scripts/AGENTS.md) | Modular deterministic sensors, workspace/service/lexicon/WASM guards, `test-sensors.py`, and `gate.sh` lockstep. |
| [tools/AGENTS.md](tools/AGENTS.md) | Offline stdlib-only CLDR v48 & conformance generators (`tools/`), SHA-256 locks, and staging exclusion. |
| [.github/AGENTS.md](.github/AGENTS.md) | CI toolchain/SHA256 pin sync, 40-char Action SHA pinning, and least-privilege workflow rules. |

## Progressive Skills (`.agents/skills/`)

- [`blood-ground-truth`](.agents/skills/blood-ground-truth/SKILL.md): Live Blood `0.0.28` compiler queries, `caps: []` zero-FFI discipline, `lexicon: true`, overflow-safe & zero-alloc idioms.
- [`cldr-data-pipeline`](.agents/skills/cldr-data-pipeline/SKILL.md): Offline SHA-256-pinned CLDR v48 codegen (`tools/cldrgen/`), baked `pkg/i18n/data/cldr_*.blood`, `.bdat` packs, and pure `service DataProvider`.
- [`cldr-mf2-standards`](.agents/skills/cldr-mf2-standards/SKILL.md): BCP 47, RFC 9110/4647, CLDR v48 plurals/months/symbols, `decimal.Decimal`/ISO 4217, MF2, XSS-safe HTML & `CatalogAudit`.
- [`release-docs-verification`](.agents/skills/release-docs-verification/SKILL.md): 8-stage release gate, 0-import WASM + byte-size budget, examples, 15-README parity, fuzz/ASan/bench & harness checks.
