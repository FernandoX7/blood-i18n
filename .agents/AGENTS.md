# `.agents` Harness Map

Agent-agnostic AAIF `AGENTS.md` + `agentskills.io` progressive-disclosure harness for the `blood-i18n` workspace (`Blood 0.0.28`, `v1.2.1`, core `pkg/i18n` `caps: []`, `blood-lint.json` `{"lexicon": true}`).

## Specialist Roles (`.agents/roles/`)

Every file in the repo has exactly one owner (zero overlap, enforced by `scripts/check-harness.py`):

- [`core-standards-engineer.md`](roles/core-standards-engineer.md): Core `pkg/i18n/{i18n,plural,plural_operands,units,measure,measure_types,display_names,list}.blood`, `pkg/i18n/{data,locale,number,datetime,text,collation}/`, `tools/cldrgen/`, and all 13 core test suites in `pkg/i18n/tests/`.
- [`message-catalog-engineer.md`](roles/message-catalog-engineer.md): `pkg/i18n/{message,message_parts}.blood`, `pkg/i18n/{mf2,catalog,gen}/`, and all 8 message/MF2/Localizer/TMS/codegen test suites in `pkg/i18n/tests/`.
- [`ecosystem-bridges-engineer.md`](roles/ecosystem-bridges-engineer.md): First-party companion packages `pkg/i18n_time/`, `pkg/i18n_http/`, `pkg/i18n_ui/`, and `pkg/i18n_tui/`.
- [`docs-qa-release-auditor.md`](roles/docs-qa-release-auditor.md): `workspace.blood`, `package.lock`, `blood-lint.json`, `pkg/i18n/package.blood`, root & nested `AGENTS.md` (`pkg/i18n/`, `pkg/i18n/tests/`, `tools/`), `.agents/`, `.githooks/`, `.github/`, `assets/`, `docs/`, `examples/`, `scripts/`, `tools/conformancegen/`, and `pkg/i18n/tests/{bench_tests,conformance_*,verify_fuzz*}.blood`.

## Progressive Skills (`.agents/skills/`)

Startup discovery reads only YAML frontmatter (`name` + `description <= 300` chars); full procedures load on demand (`<= 150` lines per `SKILL.md`):

- [`blood-ground-truth/SKILL.md`](skills/blood-ground-truth/SKILL.md): Live `blood 0.0.28` ground-truth protocol, `caps: []` zero-FFI discipline, `lexicon: true`, and `0.0.28` stdlib/safety idioms.
- [`cldr-data-pipeline/SKILL.md`](skills/cldr-data-pipeline/SKILL.md): Offline SHA-256-pinned CLDR v48 codegen (`tools/cldrgen/`), baked `pkg/i18n/data/cldr_*.blood`, zero-copy `.bdat` packs, and pure `service DataProvider`.
- [`cldr-mf2-standards/SKILL.md`](skills/cldr-mf2-standards/SKILL.md): BCP 47, CLDR v48 plurals/symbols/months, `decimal.Decimal`, ISO 4217, MF2, XSS-safe HTML, and `CatalogAudit` verification.
- [`release-docs-verification/SKILL.md`](skills/release-docs-verification/SKILL.md): 8-stage release gate, 0-import WASM + size budget, examples, 15-language README parity, and harness/CI hygiene.

## Deterministic Enforcement

- `python3 -B scripts/check-harness.py`: 4-role ownership, vendor ban, `AGENTS.md` line caps, skills, `docs/stale-claims.txt`, links, CI security, and 15-README parity.
- `python3 -B scripts/check-arch.py`: `workspace.blood` + companion capability isolation (`arch_workspace.py`), `pkg/i18n` `caps: []`, `lexicon: true`, subfolder/service purity, WASM budget, benchmark `--entry` lockstep, `@tag("fuzz")`, and `examples/` isolation.
- `python3 -B scripts/test-sensors.py`: Permanent adversarial regression suite covering all sensors, YAML/CI pure-Python fallback, and `.githooks/pre-commit`.
