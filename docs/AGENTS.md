# `docs/` Agent Map

Path-scoped rules for the developer guide (`docs/GUIDE.md`), architecture reference (`docs/ARCHITECTURE.md`), 14 localized READMEs (`docs/i18n/README.<lang>.md`), conformance scorecard (`docs/CONFORMANCE.md`), public roadmap (`docs/ROADMAP.md`), and retired-claim registry (`docs/stale-claims.txt`).

## Non-Discoverable Invariants

1. **15-Language README Parity (`scripts/check-harness.py`):**
   - Root `README.md` plus all 14 `docs/i18n/README.<lang>.md` files (`es`, `zh-hans`, `hi`, `fr`, `de`, `ja`, `pt-br`, `nl`, `ko`, `pl`, `it`, `ru`, `tr`, `id`) must all cross-link each other.
   - Every README must include `assets/blood-i18n-mark.svg`, link `https://tinyblood.com/` in Used in Production (zero private repo links), link `docs/GUIDE.md`, `docs/ARCHITECTURE.md`, `docs/CONFORMANCE.md`, and `docs/ROADMAP.md`, and pin the exact `toolchain` (`0.0.26`), `tag: "v<version>"`, and `path: "pkg/i18n"` from `workspace.blood` + `pkg/i18n/package.blood`.
   - Keep module paths in the "What It Does" table synchronized with `pkg/i18n/` internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/`, `gen/`) plus the 4 companion packages (`i18n.time`, `i18n.http`, `i18n.ui`, `i18n.tui`), and keep all relative links and `#anchor` fragments valid across all 15 files.
2. **Public Guides & Roadmap (`docs/{GUIDE,ARCHITECTURE,ROADMAP}.md`):**
   - Keep all `docs/*.md` files public-facing (cookbook, design reference, SemVer `1.0.0` stability policy, milestones, and conformance scorecards). Never commit private prompts, internal planning trackers, or sibling repository references.
3. **Factual Benchmarks Only:**
   - Never invent or extrapolate timing numbers; update benchmark tables only from live `blood bench` runs on the pinned Blood `0.0.26` toolchain.
4. **Retired Claims (`docs/stale-claims.txt`):**
   - `scripts/check-harness.py` scans all active docs, harness files, workflows, hooks, and shell scripts against `docs/stale-claims.txt` (excluding `CHANGELOG.md` history).
   - Mechanically bans vendor instruction files, deprecated CLIs, superseded pre-`0.0.26` Blood versions, and removed Blood APIs/daemons so agents never regress to stale prose.
