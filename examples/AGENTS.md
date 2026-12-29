# `examples/` Agent Map

Path-scoped rules for the standalone runnable Blood `0.0.26` examples package (`examples/package.blood`) covering `i18n` and all 4 first-party companion packages.

## Non-Discoverable Invariants

1. **Capability Isolation (`examples/package.blood`):**
   - `examples/package.blood` is intentionally separate from `workspace.blood` (`pkg/*`) and declares `caps: [.Stdio, .Fs, .Clock, .Net, .Process, .Random, .Scheduler, .Env]` plus `grants:` for `http` and `tui`, referencing `pkg/i18n*` via `source: .Path { path: "../pkg/<member>" }`.
   - Never add `.Stdio` to `pkg/i18n/package.blood` or import `std.sys.Stdio` into library `*.blood`.
2. **Version & Toolchain Sync:**
   - `examples/package.blood` `version` (`1.0.0`) and `toolchain` (`0.0.26`) MUST stay identical to `workspace.blood` and `pkg/*/package.blood` (enforced by `scripts/arch_workspace.py`).
3. **Isolated Verification Contract (`scripts/verify-examples.sh`):**
   - `scripts/verify-examples.sh` stages all 5 `pkg/*` workspace members into `$TMP_DIR/pkg/` and `examples/` into `$TMP_DIR/examples/`, strips `toolchain:` and `grants:` from `$TMP_DIR/examples/package.blood`, emits `$TMP_DIR/workspace.blood` with workspace `grants:`, compiles (`blood check --frozen`), and asserts stdout for every `examples/[0-9][0-9]_*.blood` entry.
   - If you edit an example's output or add a new example, update `scripts/verify-examples.sh` in the same change and run `./scripts/verify-examples.sh`.
