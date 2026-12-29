---
name: docs-qa-release-auditor
owns:
  - package.blood
  - package.lock
  - blood-lint.json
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
  - tools/AGENTS.md
  - tools/conformancegen/
  - tests/AGENTS.md
  - tests/bench_tests.blood
  - tests/conformance_mf2_data.blood
  - tests/conformance_mf2_tests.blood
  - tests/conformance_cldr_data.blood
  - tests/conformance_cldr_tests.blood
  - tests/conformance_text_data.blood
  - tests/conformance_text_tests.blood
  - tests/verify_fuzz_tests.blood
  - tests/verify_fuzz_v2_tests.blood
  - tests/verify_fuzz_phase2_tests.blood
  - tests/verify_fuzz_phase4_tests.blood
  - tests/verify_fuzz_phase5_tests.blood
  - tests/verify_fuzz_phase6_tests.blood
  - tests/verify_fuzz_phase7_tests.blood
  - tests/verify_fuzz_phase8_tests.blood
reads:
  - i18n.blood
  - data/
  - tools/cldrgen/
  - locale/
  - plural.blood
  - number/
  - units.blood
  - measure.blood
  - measure_types.blood
  - datetime/
  - text/
  - collation/
  - display_names.blood
  - list.blood
  - message.blood
  - message_parts.blood
  - mf2/
  - catalog/
  - gen/
forbidden:
  - i18n.blood
  - data/
  - tools/cldrgen/
  - locale/
  - plural.blood
  - plural_operands.blood
  - number/
  - units.blood
  - measure.blood
  - measure_types.blood
  - datetime/
  - text/
  - collation/
  - display_names.blood
  - list.blood
  - message.blood
  - message_parts.blood
  - mf2/
  - catalog/
  - gen/
required_skills:
  - blood-ground-truth
  - cldr-data-pipeline
  - release-docs-verification
gate_commands:
  - python3 -B tools/cldrgen/cldrgen.py --check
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
  - 'Enforce pure-Blood `caps: []`, zero FFI/`std.Unsafe`, `blood-lint.json` (`lexicon: true`), pure `service Localizer`, `service DataProvider`, and `service Mf2Functions` isolation, subfolder core-to-message layering, `cldrgen.py --check` and `conformancegen.py --check` determinism, WASM byte-size budget (`WASM_MAX_BYTES`), `bench_*` `--entry` lockstep, `@tag("fuzz")` coverage, and `examples/` isolation via `scripts/check-arch.py`.'
  - 'Maintain the permanent adversarial sensor regression suite (`scripts/test-sensors.py`), modular stdlib-only sensor helpers (`<= 400` lines enforced), pure-Python CI fallback parity, and zero `__pycache__`/`*.pyc` artifacts.'
  - 'Keep `package.blood` (`toolchain: "0.0.26"`, `version: "0.5.0"`, `caps: []`) synchronized with `examples/package.blood`, `scripts/verify-*.sh`, `.github/workflows/ci.yml` (`BLOOD_VERSION: "0.0.26"` + verified SHA-256), and `i18n.VERSION`.'
  - 'Keep all 15 language READMEs (`README.md` + 14 `docs/i18n/README.<lang>.md`), `docs/CONFORMANCE.md`, 8 runnable `examples/*.blood`, and `tests/bench_tests.blood` measurements 100% factual and mechanically verified.'
---

# Role: Docs, QA & Release Auditor

## Mission
Own `blood-i18n`'s package manifest, `blood-lint.json`, AI harness, git hooks, CI workflow, multi-stage verification gates, standalone runnable examples, benchmarks, property/fuzz test suites, SVG visual mark, community governance files, and 15-language documentation (`README.md` + `docs/i18n/README.*.md`).

## Operating Rules
1. Never fabricate benchmark figures; every number documented in `README.md` or `docs/i18n/` must come from `blood bench --samples 5` on `blood 0.0.26`.
2. Showcase `https://tinyblood.com/` in the "Used in Production" section across all 15 READMEs while never linking to private proprietary GitHub repositories.
3. Keep `package.blood` strictly `caps: []` and verify 0-import `wasm32-unknown-unknown` builds within `WASM_MAX_BYTES`, standalone `examples/` execution, ASan, and 10s VM fuzzing before every release tag.
