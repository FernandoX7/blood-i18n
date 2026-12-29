# `examples/` Agent Map

Path-scoped rules for the standalone runnable Blood `0.0.26` examples package (`examples/package.blood`).

## Non-Discoverable Invariants

1. **Capability Isolation (`caps: [.Stdio]`):**
   - `examples/package.blood` is intentionally separate from root `package.blood` (`caps: []`) and references `i18n` via `Dep { name: "i18n", source: .Path { path: ".." } }`.
   - Never add `.Stdio` to root `package.blood` or import `std.sys.Stdio` into library `*.blood`.
2. **Version & Toolchain Sync:**
   - `examples/package.blood` `version` and `toolchain` MUST stay identical to root `package.blood` (enforced by `scripts/check-arch.py`).
3. **Isolated Verification Contract (`scripts/verify-examples.sh`):**
   - `scripts/verify-examples.sh` stages root and nested library subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/`) into an isolated workspace so examples validate the exact `pkg/` module structure.
   - Every `examples/[0-9][0-9]_*.blood` namespace MUST be compiled (`blood check --frozen`) and stdout-asserted in `scripts/verify-examples.sh` (enforced by `scripts/check-arch.py`).
   - If you edit an example's output or add a new example, update `scripts/verify-examples.sh` in the same change and run `./scripts/verify-examples.sh`.
