---
name: release-docs-verification
description: "Run and maintain the 8-stage release gate, 0-import wasm32-unknown-unknown proof, isolated runnable examples, 15-language README parity, docs/stale-claims.txt, fuzz/ASan/bench runs, and AI harness checks. Use when updating docs, examples, CI, scripts, benchmarks, or preparing a release."
---

# Release, Documentation & Verification Playbook

## 1. Standard 8-Stage Gate

Every PR and release change must pass `./scripts/gate.sh`:

1. `python3 -B scripts/check-harness.py` + `python3 -B scripts/check-arch.py` + `python3 -B scripts/test-sensors.py` + `bash -n scripts/*.sh .githooks/*`
2. `blood check`
3. `blood lint --dead` (with every `tests/bench_tests.blood` `fn bench_*` registered via `--entry i18n.<fn>`)
4. `blood test` (dev + VM fuzz seeds)
5. `blood test --release --guard --skip-tag fuzz`
6. `package.blood` `caps: []` / zero-FFI check
7. `./scripts/verify-examples.sh` (isolated workspace compiling & asserting stdout for all `examples/01..05_*.blood`)
8. `./scripts/verify-wasm.sh` (`wasm32-unknown-unknown` `--release --opt z --frozen` cdylib checked in Python + Node.js for `0` host imports and smoke pass `0x18100200`)

## 2. Deep Verification (Before Tagging or After Parser/Perf Changes)

```sh
blood test --fuzz 10s --tag fuzz
blood test --asan --skip-tag fuzz
blood bench --samples 5
```

Never fabricate benchmark numbers. Every performance figure in `README.md` or `docs/i18n/` must come from a live `blood bench --samples 5` run on the pinned Blood toolchain.

## 3. 15-Language Documentation Parity & Stale Claims

- `README.md` plus all 14 `docs/i18n/README.<lang>.md` files (`es`, `zh-hans`, `hi`, `fr`, `de`, `ja`, `pt-br`, `nl`, `ko`, `pl`, `it`, `ru`, `tr`, `id`) must stay synchronized:
  - Full cross-links to all other 14 READMEs.
  - `assets/blood-i18n-mark.svg` visual mark.
  - `https://tinyblood.com/` in Used in Production (never link private proprietary repos).
  - Exact `toolchain` and `tag: "v<version>"` matching `package.blood`.
- Record retired filenames, deprecated CLIs, old skill names, or superseded toolchain pins in `docs/stale-claims.txt` so `scripts/check-harness.py` blocks regressions automatically.

## 4. AI Harness & CI Maintenance

- Keep root `AGENTS.md` `<= 100` lines and every nested `**/AGENTS.md` `<= 80` lines.
- Keep the repository 100% agent-agnostic: zero tool-specific instruction files or vendor config directories (`scripts/check-harness.py` rejects them mechanically).
- Keep all 3 roles in `.agents/roles/` covering 100% of repo files with zero overlaps, and keep every skill in `.agents/skills/<name>/SKILL.md` valid (`name` matches folder, concise `description` `<= 300` chars, body `<= 150` lines) and referenced in roles, `.agents/AGENTS.md`, and root `AGENTS.md`.
- Keep `.github/workflows/ci.yml` SHA-pinned (`uses: ...@<40-hex>`), `permissions: contents: read`, `persist-credentials: false`, `timeout-minutes` set, and `BLOOD_VERSION` synced with `package.blood` and `examples/package.blood`.
- Keep `.githooks/pre-commit` and `scripts/gate.sh` identical on `blood lint --dead --entry ...` flags. Do not place `.md` files inside `.githooks/`.
