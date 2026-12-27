# `.agents` Harness Map

100% agent-agnostic AI harness for `blood-i18n` (`Blood 0.0.25`, `caps: []`) following open AAIF `AGENTS.md` and `agentskills.io` progressive-disclosure conventions. Works natively with Antigravity (`agy`), Codex, Claude Code, OpenCode (Grok, DeepSeek, BYOK), Cursor, and Copilot without vendor-specific instruction files.

## Specialist Roles (`.agents/roles/`)

Every tracked and untracked file in the repo has exactly one owner (zero overlap, enforced by `scripts/check-harness.py`):

- [`core-standards-engineer.md`](roles/core-standards-engineer.md): Pure-Blood BCP 47, negotiation, CLDR v48 plurals, exact numbers/currencies, units, dates, lists, `DisplayNames`, POSIX helpers, and their 7 test suites.
- [`message-catalog-engineer.md`](roles/message-catalog-engineer.md): Unicode MF2, unified ICU1/MF2 dispatcher, rich `MessagePart` + XSS-safe `html.Html`, JSON `Catalog`, `CatalogAudit`, `Translator`, and both message/MF2 test suites.
- [`docs-qa-release-auditor.md`](roles/docs-qa-release-auditor.md): Manifests (`package.blood`, `package.lock`), root & nested `AGENTS.md`, `.agents/`, `.githooks/`, `.github/`, `assets/`, `docs/`, `examples/`, `scripts/`, `tests/bench_tests.blood`, and `tests/verify_fuzz*.blood`.

## Progressive Skills (`.agents/skills/`)

Startup discovery reads only YAML frontmatter (`name` + `description <= 300` chars); full procedures load on demand (`<= 150` lines per `SKILL.md`):

- [`blood-ground-truth/SKILL.md`](skills/blood-ground-truth/SKILL.md): Live `blood 0.0.25` ground-truth protocol, `caps: []` zero-FFI discipline, and overflow/zero-alloc idioms.
- [`cldr-mf2-standards/SKILL.md`](skills/cldr-mf2-standards/SKILL.md): BCP 47, CLDR v48 plurals, `decimal.Decimal`, ISO 4217, MF2, XSS-safe HTML, and `CatalogAudit` verification.
- [`release-docs-verification/SKILL.md`](skills/release-docs-verification/SKILL.md): 8-stage release gate, 0-import WASM proof, examples, 15-language README parity, and harness/CI hygiene.

## Deterministic Enforcement

Prefer mechanical sensors over prose:
- `python3 scripts/check-harness.py`: Enforces 3-role 100% ownership, zero vendor instruction files/dirs, root `AGENTS.md <= 100` lines, nested `AGENTS.md <= 80` lines, skill schema, `docs/stale-claims.txt`, links/anchors, CI SHA pins, and 15-README parity.
- `python3 scripts/check-arch.py`: Enforces `caps: []`, zero FFI/`std.Unsafe`, core-to-message layering, benchmark `--entry` completeness, `@tag("fuzz")` coverage, and `examples/` isolation.
