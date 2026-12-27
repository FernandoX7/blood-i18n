# `.agents`: `blood-i18n` AI Harness

> **MANDATORY LIVE-BLOOD GROUND-TRUTH PROTOCOL:** Never guess Blood syntax, stdlib APIs, package names, or compiler flags. Before writing non-trivial Blood code or optimizing hot paths, every session MUST read [.agents/skills/blood-i18n-contributor/SKILL.md](skills/blood-i18n-contributor/SKILL.md) and query the live compiler (`blood --version`, `blood guide <topic>`, `blood map --sig`, `blood show`).

This directory defines `blood-i18n`'s zero-overlap 3-role AI harness targeting **Blood `0.0.25`** (`package.blood` `toolchain: "0.0.25"`, `caps: []`). Every `.blood`, `.py`, `.sh`, and extensionless hook under `.githooks/` must stay `<= 500` lines soft target (`<= 650` lines hard gate, enforced by `scripts/check-harness.py`).

## Structure

- `roles/`: 3 disjoint specialist roles with YAML frontmatter (`name`, `owns`, `reads`, `forbidden`, `required_skills`, `gate_commands`, `handoff_contract`):
  - [`core-standards-engineer.md`](roles/core-standards-engineer.md): BCP 47 `Locale` + RTL directionality (`locale*.blood`), RFC 9110/4647 negotiation (`negotiate.blood`), 6-form CLDR v48 plurals (`plural*.blood`), overflow-safe number formatting & parsing (`number*.blood`), ISO 4217 currencies (`currency.blood`), SI/IEC units (`units.blood`), civil date/time + relative time (`datetime*.blood`, `relative_time.blood`), lists (`list.blood`), `Intl.DisplayNames` (`display_names*.blood`), POSIX locale helpers (`i18n.blood`), and the 7 corresponding test suites in `tests/`.
  - [`message-catalog-engineer.md`](roles/message-catalog-engineer.md): Unicode MessageFormat 2.0 parser, evaluator & builtins (`mf2*.blood`), unified ICU1/MF2 dispatcher (`message.blood`), framework-agnostic `MessagePart` + XSS-safe `html.Html` renderer (`message_parts.blood`), JSON `Catalog` loader (`catalog.blood`), CLDR-aware `CatalogAudit` (`catalog_audit.blood`), ergonomic `Translator` (`translator.blood`), and the 2 message/catalog/MF2 test suites in `tests/`.
  - [`docs-qa-release-auditor.md`](roles/docs-qa-release-auditor.md): Manifest/lock (`package.blood`, `package.lock`), root guides & community docs (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `LICENSE`, `.gitignore`), `.agents/`, `.githooks/`, `.github/`, `assets/`, `docs/` (14 translated READMEs in `docs/i18n/`), `examples/`, `scripts/`, `tests/bench_tests.blood`, and the 2 `verify` fuzz suites (`tests/verify_fuzz*.blood`).
- `skills/`: Contributor playbooks:
  - [`blood-i18n-contributor/SKILL.md`](skills/blood-i18n-contributor/SKILL.md): Blood `0.0.25` live-truth protocol, `caps: []` zero-FFI discipline, CLDR verification workflow, MF2 testing, 0-import `wasm32-unknown-unknown` proof, runnable examples verification, and 15-language README parity checks.

## Mechanical Enforcement

Run `python3 scripts/check-harness.py` (invoked automatically by `.githooks/pre-commit` and stage `[1/8]` of `./scripts/gate.sh`) to verify:
- 100% ownership of all tracked and non-ignored untracked files across the 3 roles with zero overlap.
- Zero orphaned skills, zero broken relative Markdown links or `#anchor` targets, and 15-language README parity.
- Zero em dashes (`U+2014`), zero local home paths, zero private downstream repo references, and synced `0.0.25` / `0.2.2` versions.
