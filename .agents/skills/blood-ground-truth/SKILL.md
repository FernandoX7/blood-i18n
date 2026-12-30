---
name: blood-ground-truth
description: "Check for the latest Blood release (update --check, UPGRADE.md, api-diff.txt), query live Blood 0.0.28+ compiler ground truth (guide, map, show, lexicon lint), and enforce caps: [] zero-FFI, subfolder pkg/ layout, overflow-safe bounds, zero-alloc *_into, and @tag(fuzz) idioms."
---

# Blood Live Ground-Truth, Toolchain Freshness & Safety Protocol

## 1. Latest Toolchain Check & Live Compiler Ground Truth (Mandatory First Step)

Blood is a fast-moving pre-alpha language with breaking changes between releases. Never guess syntax, stdlib APIs, package manifests, or compiler flags. At the start of every session, check for a newer Blood toolchain and query live compiler ground truth before editing `.blood`:

```sh
blood --version
blood update --check   # 0 current, 1 newer Blood release available, 2 error
blood guide upgrading
blood guide naming
blood guide style
blood guide std
blood guide bytes
blood guide ownership
blood guide effects
blood guide testing
blood guide packages
blood guide perf
blood guide traps

blood map --sig 'i18n.*'
blood map --sig 'std.text.*'
blood map --sig 'decimal.*'
blood map --sig 'html.*'
blood map --sig 'verify.*'
blood show std.Option.cloned std.NonEmptyVec std.bytes.Bytes.with_vec std.SecureMap.capacity_bytes
```

When upgrading Blood to a newer `X.Y.Z` release: read `UPGRADE.md`, `api-diff.txt`, and `SHA256SUMS.txt` from the release assets, run `blood toolchain install X.Y.Z`, `blood toolchain use X.Y.Z`, `blood pkg update`, `blood rewrite --to X.Y.Z --from OLD [--apply]`, and `blood lint --json`, sync `package.blood`, `examples/package.blood`, `scripts/verify-*.sh`, `.github/workflows/ci.yml` (including SHA-256), and all 15 READMEs, and record superseded versions/removed APIs in `docs/stale-claims.txt`.

## 2. Blood `0.0.28` Idioms, Breaking-Change Guards & `lexicon: true`

- **Official Lexicon (`blood-lint.json` `{"lexicon": true}`):** Keep zero warnings and zero advice findings under `blood lint --json` (no stutter, spell out `options`/`config`/`context`/`controller`/`error` across both `pub` and `priv` types/services/traits per `#12433`, `as_*` borrows / `to_*` copies / `into_*` consumes / `*_into` writes to destination, zero `unwired_export`, and never enable `blood_repo`/`affine`/`allow`).
- **Blood `pkg/` Subfolder Layout:** Group 3+ related modules into internal subfolders (`data/`, `locale/`, `number/`, `datetime/`, `text/`, `collation/`, `mf2/`, `catalog/`, `gen/`) under flat `namespace i18n` (and `namespace i18n.gen` in `gen/`) with zero child `package.blood` manifests.
- **High-Value `0.0.28` Stdlib & Language Primitives:**
  - `std.text.{combining_class, decompose, compose, mark_kind}` (`#11255`, Unicode 18.0.0 UAX #15 scalar tables shared with `std`).
  - `service` operation trailing default parameter values (`#11050`) and `std.Box<T: ?Discard>` + `into_inner` (`#10984`).
  - `std.Option.cloned(Option<view T>) -> Option<T>` for borrowed optional fields.
  - `std.NonEmptyVec<T>` for guaranteed non-empty sequences (e.g. fallback chains, MF2 variants).
  - `std.bytes.Bytes.with_vec` and `Vec<u8>` (replaces retired byte writer types) for zero-copy buffer mutations.
  - `std.SecureMap.capacity_bytes<K, V>` for byte-level HashDoS budgeting on untrusted maps.
  - `std.text.is_term_hazard` / `std.text.term_hazard_at` / `std.text.escape_term_hazards` for terminal-safe auditing/rendering.
- **Breaking-Change Audit Rules (`0.0.28`):**
  - Root `Grant` entries in `workspace.blood` and `package.blood` MUST declare `source: .Blood` (or `.Git { url, path? }`).
  - Ownership & repeat-fill: mutated literal/const owning locals settle as owned; `Vec`/`NonEmptyVec`/`Arena`/`buf`/`slice` repeat-fill requires `T: std.Clone`; owned `@interior_mut` rejects implicit acquires/copies; `wasm32` instances retire on trap (recreate on trap; never call `blood_free` unconditionally in JS `finally`).
  - Ecosystem & tooling: use `crypto.awslc` / `tls.awslc` for native AWS-LC crypto/TLS (`tls.Tls` capability); `ui.Input.Wheel` adds defaulted `notch`/`page`; `verify` VM fiber scheduler is seeded per `simulate` trial (`#12483`).
  - Pattern binding (`#7118`): `{ CONST }` in `match`/`is`/`let`/`catch` binds a local variable; write `{ CONST: CONST }` to match a `const` or unit variant.
  - Scalar views peel in patterns/`??`/`?` (`#9371`); `verify.Spec.refine*` requires `std.Storable`; non-prop `Tape` skips on `reject()`/`assume(false)` only on clean return (return early after rejecting).
  - `blood bench --compare REF` exits `1` on 0 matching hits.

## 3. `caps: []` Zero-FFI, Layering & Verified Safety Idioms

- Core `pkg/i18n/package.blood` declares `caps: []` (under root `workspace.blood`) with pure-Blood dependencies `decimal`, `html`, and test dependency `verify`.
- Never add `ffi:`, `allow_ffi`, `allow_callbacks`, `grants:`, `extern service`, `@export`, `@c_fn`, `c"..."`, `std.Unsafe`, `std.os.*`, `std.ffi.*`, `std.perf.Bencher`, or host services (`std.sys.*` other than pure data `std.sys.EnvMap`) to library modules.
- Preserve strict downward layering: core modules (`i18n.blood`, `locale/`, `plural*.blood`, `number/`, `units.blood`, `datetime/`, `display_names*.blood`, `list.blood`) must never reference `message*`, `mf2/`, `catalog/`, `html`, or `std.json`.
- **Overflow-Safe Bounds:** Default `@overflow(trap)` traps with exit `101` even in `--release`. Check `a > limit || b > limit - a` instead of `a + b > limit`.
- **Signed Extremes:** Call `std.i64.unsigned_abs(n)` before formatting signed integers so `std.i64.MIN` never traps.
- **Zero-Allocation Hot Paths:** Provide `*_into(..., mut out: std.bytes.Bytes)` writers guarded by `@budget(max_heap_allocs: 0)` tests.
- **VM Fuzz Tagging & Hygiene:** Annotate every `(seed: u64, mut t: std.Tape)` test with `@tag("fuzz")`, keep `.blood` files `<= 500` lines soft (`<= 650` hard), zero `U+2014` em dashes, and zero `blood lint --dead` findings.
