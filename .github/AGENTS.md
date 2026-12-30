# `.github/` Agent Map

Path-scoped rules for GitHub Actions CI workflows and issue/PR templates on Blood `0.0.28`.

## Non-Discoverable Invariants

1. **Toolchain & Checksum Pinning (`.github/workflows/{ci,release}.yml`):**
   - `env.BLOOD_VERSION` (`0.0.28`) and `env.BLOOD_LINUX_X86_64_SHA256` MUST stay synchronized across `ci.yml`, `release.yml`, `workspace.blood`, and `examples/package.blood` (enforced by `scripts/ci_audit.py` and `scripts/arch_workspace.py`).
   - Always verify the downloaded Blood tarball against the release `SHA256SUMS.txt` (`BLOOD_LINUX_X86_64_SHA256`) with `sha256sum -c -`.
2. **Supply-Chain & Least-Privilege Defaults (mechanically checked):**
   - Pin EVERY `uses:` action to a full 40-hex commit SHA (never floating `@v4` tags).
   - Keep `ci.yml` top-level `permissions: contents: read`, `persist-credentials: false` on `actions/checkout`, and explicit `timeout-minutes` on every job.
   - `.github/workflows/release.yml` is strictly tag-triggered (`on.push.tags: ["v*"]`, never `pull_request`), allowed scoped `permissions: contents: write` by `scripts/ci_audit.py` solely to verify `cldrgen.py --check`, smoke-test `cldr48-{core,full}.bdat`, and upload `.bdat` + `SHA256SUMS.txt` assets to the GitHub Release.
3. **Delegate to `./scripts/gate.sh` & Sanitizers:**
   - CI MUST run `./scripts/gate.sh` (harness, arch, `scripts/test-sensors.py`, `blood check`, `blood lint --dead` + `lexicon: true` + `arch_docs.py`, tests, `--release --guard`, examples, codegen, and dual 0-import WASM + byte-size budget), `blood test --fuzz 10s --tag fuzz`, `blood bench --samples 3`, and a parallel `sanitizers` job (`--asan` + `--ubsan`).
