---
name: docs-qa-release-auditor
owns:
  - workspace.blood
  - package.lock
  - blood-lint.json
  - pkg/i18n/package.blood
  - pkg/i18n/AGENTS.md
  - pkg/i18n/tests/AGENTS.md
  - pkg/i18n/tests/bench_tests.blood
  - pkg/i18n/tests/conformance_mf2_data.blood
  - pkg/i18n/tests/conformance_mf2_tests.blood
  - pkg/i18n/tests/conformance_cldr_data.blood
  - pkg/i18n/tests/conformance_cldr_tests.blood
  - pkg/i18n/tests/conformance_text_data.blood
  - pkg/i18n/tests/conformance_text_tests.blood
  - pkg/i18n/tests/verify_fuzz_tests.blood
  - pkg/i18n/tests/verify_fuzz_v2_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase2_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase4_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase5_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase6_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase7_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase8_tests.blood
  - pkg/i18n/tests/verify_fuzz_phase11_tests.blood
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
reads:
  - pkg/i18n/i18n.blood
  - pkg/i18n/data/
  - tools/cldrgen/
  - pkg/i18n/locale/
  - pkg/i18n/plural.blood
  - pkg/i18n/number/
  - pkg/i18n/units.blood
  - pkg/i18n/measure.blood
  - pkg/i18n/measure_types.blood
  - pkg/i18n/datetime/
  - pkg/i18n/text/
  - pkg/i18n/collation/
  - pkg/i18n/display_names.blood
  - pkg/i18n/list.blood
  - pkg/i18n/message.blood
  - pkg/i18n/message_parts.blood
  - pkg/i18n/mf2/
  - pkg/i18n/catalog/
  - pkg/i18n/gen/
  - pkg/i18n_time/
  - pkg/i18n_http/
  - pkg/i18n_ui/
  - pkg/i18n_tui/
forbidden:
  - pkg/i18n/i18n.blood
  - pkg/i18n/data/
  - tools/cldrgen/
  - pkg/i18n/locale/
  - pkg/i18n/plural.blood
  - pkg/i18n/plural_operands.blood
  - pkg/i18n/number/
  - pkg/i18n/units.blood
  - pkg/i18n/measure.blood
  - pkg/i18n/measure_types.blood
  - pkg/i18n/datetime/
  - pkg/i18n/text/
  - pkg/i18n/collation/
  - pkg/i18n/display_names.blood
  - pkg/i18n/list.blood
  - pkg/i18n/message.blood
  - pkg/i18n/message_parts.blood
  - pkg/i18n/mf2/
  - pkg/i18n/catalog/
  - pkg/i18n/gen/
  - pkg/i18n_time/
  - pkg/i18n_http/
  - pkg/i18n_ui/
  - pkg/i18n_tui/
required_skills:
  - blood-ground-truth
  - cldr-data-pipeline
  - release-docs-verification
gate_commands:
  - python3 -B tools/cldrgen/cldrgen.py --check
  - python3 -B tools/conformancegen/conformancegen.py --check
  - python3 -B scripts/check-harness.py
  - python3 -B scripts/check-arch.py
  - python3 -B scripts/test-sensors.py
  - ./scripts/gate.sh
  - ./scripts/verify-examples.sh
  - ./scripts/verify-wasm.sh
  - blood test --fuzz 10s --tag fuzz
  - blood test --asan --skip-tag fuzz
  - blood test --ubsan --skip-tag fuzz
  - blood bench --samples 10
handoff_contract:
  - 'Enforce 100% file ownership across the 4 roles with zero overlaps, root `AGENTS.md <= 100` lines, nested `AGENTS.md <= 80` lines, zero vendor instruction files, zero retired claims (`docs/stale-claims.txt`), `<= 500` soft / `<= 650` hard line limits, zero `U+2014` em dashes, zero local home paths, and zero private downstream repo links via `scripts/check-harness.py`.'
  - 'Enforce `workspace.blood` and companion capability isolation (`scripts/arch_workspace.py`), `pkg/i18n` `caps: []`, zero FFI/`std.Unsafe`, `blood-lint.json` (`lexicon: true`), pure `service Localizer`/`DataProvider`/`Mf2Functions`/`ZonedFunctions` isolation, subfolder core-to-message layering, `cldrgen.py --check` and `conformancegen.py --check` determinism, WASM byte-size budget (`WASM_MAX_BYTES`), `bench_*` `--entry` lockstep, `@tag("fuzz")` coverage, and `examples/` isolation via `scripts/check-arch.py`.'
  - 'Maintain the permanent adversarial sensor regression suite (`scripts/test-sensors.py`), modular stdlib-only sensor helpers (`<= 400` lines enforced), pure-Python CI fallback parity, and zero `__pycache__`/`*.pyc` artifacts.'
  - 'Keep `workspace.blood` (`toolchain: "0.0.28"`), `pkg/*/package.blood` (`version: "1.3.1"`), `examples/package.blood`, `scripts/verify-*.sh`, `.github/workflows/{ci,release}.yml` (`BLOOD_VERSION: "0.0.28"` + verified SHA-256), and `i18n.VERSION` synchronized.'
  - 'Keep all 15 language READMEs (`README.md` + 14 `docs/i18n/README.<lang>.md`), `docs/CONFORMANCE.md`, all runnable `examples/*.blood`, and `pkg/i18n/tests/bench_tests.blood` measurements 100% factual and mechanically verified.'
---

# Role: Docs, QA & Release Auditor

## Mission
Own `blood-i18n`'s workspace manifest, `blood-lint.json`, AI harness, git hooks, CI and release workflows (`ci.yml`, `release.yml`), multi-stage verification gates, standalone runnable examples, benchmarks, conformance & property/fuzz test suites, SVG visual mark, community governance files, and 15-language documentation (`README.md`, `docs/{GUIDE,ARCHITECTURE,CONFORMANCE,ROADMAP}.md`, and `docs/i18n/README.*.md`).

## Operating Rules
1. Never fabricate benchmark figures; every number documented in `README.md` or `docs/i18n/` must come from `blood bench --samples 10` on `blood 0.0.28`.
2. Showcase `https://tinyblood.com/` in the "Used in Production" section across all 15 READMEs while never linking to private proprietary GitHub repositories.
3. Keep `pkg/i18n/package.blood` strictly `caps: []` and verify 0-import `wasm32-unknown-unknown` builds within `WASM_MAX_BYTES`, standalone `examples/` execution, ASan/UBSan, and 10s VM fuzzing before every release tag.
