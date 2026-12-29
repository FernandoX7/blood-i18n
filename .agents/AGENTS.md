# `.agents` Harness Map

Agent-agnostic AAIF `AGENTS.md` + `agentskills.io` progressive-disclosure harness for `blood-i18n` (`Blood 0.0.26`, `caps: []`, `blood-lint.json` `{"lexicon": true}`).

## Specialist Roles (`.agents/roles/`)

Every file in the repo has exactly one owner (zero overlap, enforced by `scripts/check-harness.py`):

- [`core-standards-engineer.md`](roles/core-standards-engineer.md): Pure-Blood `i18n.blood`, `data/`, `tools/cldrgen/`, `locale/`, `plural*.blood`, `number/`, `units.blood`, `measure*.blood`, `datetime/`, `text/`, `collation/`, `display_names.blood`, `list.blood`, and their 12 test suites.
- [`message-catalog-engineer.md`](roles/message-catalog-engineer.md): `message.blood`, `message_parts.blood`, `mf2/`, `catalog/` (`Catalog`, ARB/XLIFF 2.0/PO, `CatalogAudit`, `Localizer`, `Translator`), `gen/` (`i18n.gen`), and all 7 message/MF2/Localizer/TMS/codegen test suites.
- [`docs-qa-release-auditor.md`](roles/docs-qa-release-auditor.md): Manifests (`package.blood`, `package.lock`, `blood-lint.json`), root & nested `AGENTS.md` (including `tools/AGENTS.md`), `.agents/`, `.githooks/`, `.github/`, `assets/`, `docs/`, `examples/`, `scripts/`, `tests/bench_tests.blood`, and `tests/verify_fuzz*.blood`.

## Progressive Skills (`.agents/skills/`)

Startup discovery reads only YAML frontmatter (`name` + `description <= 300` chars); full procedures load on demand (`<= 150` lines per `SKILL.md`):

- [`blood-ground-truth/SKILL.md`](skills/blood-ground-truth/SKILL.md): Live `blood 0.0.26` ground-truth protocol, `caps: []` zero-FFI discipline, `lexicon: true`, and `0.0.26` stdlib/safety idioms.
- [`cldr-data-pipeline/SKILL.md`](skills/cldr-data-pipeline/SKILL.md): Offline SHA-256-pinned CLDR v48 codegen (`tools/cldrgen/`), baked `data/cldr_*.blood`, zero-copy `.bdat` packs, and pure `service DataProvider`.
- [`cldr-mf2-standards/SKILL.md`](skills/cldr-mf2-standards/SKILL.md): BCP 47, CLDR v48 plurals/symbols/months, `decimal.Decimal`, ISO 4217, MF2, XSS-safe HTML, and `CatalogAudit` verification.
- [`release-docs-verification/SKILL.md`](skills/release-docs-verification/SKILL.md): 8-stage release gate, 0-import WASM + size budget, examples, 15-language README parity, and harness/CI hygiene.

## Deterministic Enforcement

- `python3 -B scripts/check-harness.py`: 3-role ownership, vendor ban, `AGENTS.md` line caps, skills, `docs/stale-claims.txt`, links, CI security, and 15-README parity.
- `python3 -B scripts/check-arch.py`: `caps: []`, zero FFI/`std.Unsafe`, `blood-lint.json` `{"lexicon": true}`, subfolder/service purity (`Localizer` + `DataProvider`), WASM byte-size budget, benchmark `--entry` lockstep, `@tag("fuzz")`, and `examples/` isolation.
- `python3 -B scripts/test-sensors.py`: Permanent adversarial regression suite covering both sensors, YAML/CI pure-Python fallback, and `.githooks/pre-commit`.
