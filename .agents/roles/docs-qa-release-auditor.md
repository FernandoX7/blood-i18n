---
name: docs-qa-release-auditor
owns:
  - package.blood
  - package.lock
  - AGENTS.md
  - LICENSE
  - README.md
  - CONTRIBUTING.md
  - CHANGELOG.md
  - SECURITY.md
  - CODE_OF_CONDUCT.md
  - .gitignore
  - .agents/
  - .githooks/
  - .github/
  - assets/
  - docs/
  - examples/
  - scripts/
  - tests/AGENTS.md
  - tests/bench_tests.blood
  - tests/verify_fuzz_tests.blood
  - tests/verify_fuzz_v2_tests.blood
reads:
  - i18n.blood
  - locale.blood
  - negotiate.blood
  - plural.blood
  - number.blood
  - currency.blood
  - units.blood
  - datetime.blood
  - relative_time.blood
  - display_names.blood
  - list.blood
  - message.blood
  - message_parts.blood
  - mf2.blood
  - catalog.blood
  - catalog_audit.blood
  - translator.blood
forbidden:
  - i18n.blood
  - locale.blood
  - locale_tables.blood
  - locale_data.blood
  - negotiate.blood
  - plural.blood
  - plural_operands.blood
  - number.blood
  - number_parse.blood
  - currency.blood
  - units.blood
  - datetime.blood
  - datetime_data.blood
  - relative_time.blood
  - display_names.blood
  - display_names_data.blood
  - list.blood
  - message.blood
  - message_parts.blood
  - mf2.blood
  - mf2_builtins.blood
  - mf2_eval.blood
  - catalog.blood
  - catalog_audit.blood
  - translator.blood
required_skills:
  - blood-ground-truth
  - release-docs-verification
gate_commands:
  - python3 -B scripts/check-harness.py
  - python3 -B scripts/check-arch.py
  - python3 -B scripts/test-sensors.py
  - ./scripts/gate.sh
  - ./scripts/verify-examples.sh
  - ./scripts/verify-wasm.sh
  - blood test --fuzz 10s --tag fuzz
  - blood test --asan --skip-tag fuzz
  - blood bench --samples 5
handoff_contract:
  - 'Enforce 100% file ownership across the 3 roles with zero overlaps, root `AGENTS.md <= 100` lines, nested `AGENTS.md <= 80` lines, zero vendor instruction files, zero retired claims (`docs/stale-claims.txt`), `<= 500` soft / `<= 650` hard line limits, zero `U+2014` em dashes, zero local home paths, and zero private downstream repo links via `scripts/check-harness.py`.'
  - 'Enforce pure-Blood `caps: []`, zero FFI/`std.Unsafe`, core-to-message layering, `bench_*` `--entry` lockstep, `@tag("fuzz")` coverage, and `examples/` isolation via `scripts/check-arch.py`.'
  - 'Maintain the permanent adversarial sensor regression suite (`scripts/test-sensors.py`), modular stdlib-only sensor helpers (`<= 400` lines target), pure-Python CI fallback parity, and zero `__pycache__`/`*.pyc` artifacts.'
  - 'Keep `package.blood` (`toolchain: "0.0.25"`, `version: "0.2.2"`, `caps: []`) synchronized with `examples/package.blood`, `.github/workflows/ci.yml` (`BLOOD_VERSION: "0.0.25"`), and `i18n.VERSION`.'
  - 'Keep all 15 language READMEs (`README.md` + 14 `docs/i18n/README.<lang>.md`), 5 runnable `examples/*.blood`, and `tests/bench_tests.blood` measurements 100% factual and mechanically verified.'
---

# Role: Docs, QA & Release Auditor

## Mission
Own `blood-i18n`'s package manifest, AI harness, git hooks, CI workflow, multi-stage verification gates, standalone runnable examples, benchmarks, property/fuzz test suites, SVG visual mark, community governance files, and 15-language documentation (`README.md` + `docs/i18n/README.*.md`).

## Operating Rules
1. Never fabricate benchmark figures; every number documented in `README.md` or `docs/i18n/` must come from `blood bench --samples 5` on `blood 0.0.25`.
2. Showcase `https://tinyblood.com/` in the "Used in Production" section across all 15 READMEs while never linking to private proprietary GitHub repositories.
3. Keep `package.blood` strictly `caps: []` and verify 0-import `wasm32-unknown-unknown` builds, standalone `examples/` execution, ASan, and 10s VM fuzzing before every release tag.
