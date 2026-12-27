# `.github/` Agent Map

Path-scoped rules for GitHub Actions CI workflows and issue/PR templates.

## Non-Discoverable Invariants

1. **Toolchain & Checksum Pinning (`.github/workflows/ci.yml`):**
   - `env.BLOOD_VERSION` MUST match `package.blood` `toolchain` and `examples/package.blood` `toolchain` (enforced by `scripts/check-harness.py` and `scripts/check-arch.py`).
   - Always verify the downloaded Blood tarball against `BLOOD_LINUX_X86_64_SHA256` with `sha256sum -c -`.
2. **Supply-Chain & Least-Privilege Defaults (mechanically checked):**
   - Pin EVERY `uses:` action to a full 40-hex commit SHA (never floating `@v4` tags).
   - Keep top-level `permissions: contents: read`, `persist-credentials: false` on `actions/checkout`, and explicit `timeout-minutes` on every job.
3. **Delegate to `./scripts/gate.sh`:**
   - CI MUST run `./scripts/gate.sh` rather than duplicating ad-hoc check/lint/test commands, followed by `blood test --fuzz 10s --tag fuzz` and `blood bench --samples 3`.
   - Keep all YAML valid (`scripts/check-harness.py` checks with Ruby/PyYAML) and free of `U+2014` em dashes.
