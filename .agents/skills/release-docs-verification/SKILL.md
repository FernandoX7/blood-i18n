---
name: release-docs-verification
description: "Run and maintain the 8-stage release gate, blood-lint.json lexicon gate, 0-import wasm32-unknown-unknown + byte-size budget proof, isolated examples, 15-language README parity, docs/stale-claims.txt, fuzz/ASan/bench runs, and AI harness checks."
---

# Release, Documentation & Verification Playbook

## 1. Standard 8-Stage Gate

Every PR and release change must pass `./scripts/gate.sh`:

1. `python3 -B scripts/check-harness.py` + `python3 -B scripts/check-arch.py` + `python3 -B scripts/test-sensors.py` + `tools/cldrgen/cldrgen.py --check` + `tools/conformancegen/conformancegen.py --check` + `bash -n scripts/*.sh .githooks/*`
2. `blood check`
3. `blood lint --dead` (all `bench_*` via `--entry i18n.<fn>`) + `blood lint --json` (`count == 0`, `lexicon: true`) + `python3 -B scripts/arch_docs.py` (`100% ///` docstrings on all `pub` items/fields/variants/ops)
4. `blood test` (dev + VM fuzz seeds across `workspace.blood` members `pkg/i18n` and `pkg/i18n_{time,http,ui,tui}`)
5. `blood test --release --guard --skip-tag fuzz`
6. `workspace.blood` & `pkg/i18n/package.blood` `caps: []` / zero-FFI check
7. `./scripts/verify-examples.sh` (all 12 examples + `docs/GUIDE.md` snippet/CLI check + 37-locale `cldr48-core.bdat`, 12-locale global `cldr48-full.bdat`, and 6-locale `--locales` subset E2E) & `./scripts/verify-codegen.sh`
8. `./scripts/verify-wasm.sh` (dual full `<= 360,000` B + minimal core-only `<= 90,000` B `wasm32-unknown-unknown` `--release --opt z --lto full --frozen` cdylibs, `0` host imports, strict Node.js execution in CI)

## 2. Deep Verification (Before Tagging or After Parser/Perf Changes)

```sh
blood test --fuzz 10s --tag fuzz
blood test --asan --skip-tag fuzz
blood test --ubsan --skip-tag fuzz
blood bench --samples 10
blood bench --compare REF   # exits 1 on 0 hits in Blood 0.0.26
```

Never fabricate benchmark numbers. Every performance figure in `README.md` or `docs/i18n/` must come from a live `blood bench --samples 10` run on the pinned Blood `0.0.26` toolchain.

## 3. 15-Language Documentation Parity & Stale Claims

- `README.md` plus all 14 `docs/i18n/README.<lang>.md` files (`es`, `zh-hans`, `hi`, `fr`, `de`, `ja`, `pt-br`, `nl`, `ko`, `pl`, `it`, `ru`, `tr`, `id`) must stay synchronized:
  - Full cross-links to all other 14 READMEs.
  - `assets/blood-i18n-mark.svg` visual mark and links to `docs/GUIDE.md`, `docs/ARCHITECTURE.md`, `docs/CONFORMANCE.md`, and `docs/ROADMAP.md`.
  - `https://tinyblood.com/` in Used in Production (never link private proprietary repos).
  - Exact `toolchain` (`0.0.26`), `tag: "v<version>"` matching `pkg/i18n/package.blood`, `path: "pkg/i18n"`, and subfolder module paths (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/`, `gen/`).
- Record retired filenames, deprecated CLIs, removed Blood APIs, old skill names, or superseded toolchain pins in `docs/stale-claims.txt` so `scripts/check-harness.py` blocks regressions automatically.

## 4. AI Harness & CI Maintenance

- Keep root `AGENTS.md` `<= 100` lines and every nested `**/AGENTS.md` `<= 80` lines.
- Keep the repository 100% agent-agnostic: zero tool-specific instruction files or vendor config directories (`scripts/check-harness.py` rejects them mechanically).
- Keep all 4 roles in `.agents/roles/` covering 100% of repo files (including `workspace.blood`, `blood-lint.json`, `pkg/i18n` subfolders, and `pkg/i18n_{time,http,ui,tui}`) with zero overlaps, and keep every skill in `.agents/skills/<name>/SKILL.md` valid (`name` matches folder, concise `description` `<= 300` chars, body `<= 150` lines) and referenced in roles, `.agents/AGENTS.md`, and root `AGENTS.md`.
- Keep `.github/workflows/ci.yml` and `.github/workflows/release.yml` SHA-pinned (`uses: ...@<40-hex>`), `persist-credentials: false`, `timeout-minutes` set, and `BLOOD_VERSION` + `BLOOD_LINUX_X86_64_SHA256` synced with `workspace.blood`, `examples/package.blood`, and release `SHA256SUMS.txt` (`ci.yml`: `permissions: contents: read`; `release.yml`: tag-only `on.push.tags: ["v*"]` with scoped `contents: write`).
- Keep `.githooks/pre-commit` and `scripts/gate.sh` identical on `blood lint --dead --entry ...` flags. Do not place `.md` files inside `.githooks/`.
