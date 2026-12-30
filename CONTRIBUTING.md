# Contributing to blood-i18n

Thank you for helping improve `blood-i18n`. Every contribution must preserve the library's core guarantees: zero FFI, zero `std.Unsafe`, `caps: []`, deterministic Unicode/CLDR behavior, and bounded DoS-safe parsing.

## Prerequisites

- Blood `0.0.28` (automatically selected by `workspace.blood` via `toolchain: "0.0.28"`).
- `python3` and `bash` for hygiene, harness, and WASM binary checks.
- Optional: `wasm-ld` (LLVM `lld`) and `node` for the 0-import `wasm32-unknown-unknown` verification lane.

Enable the repository's git hooks once per clone:

```sh
git config core.hooksPath .githooks
```

## Live-Blood Ground-Truth Protocol

Before writing or refactoring non-trivial Blood code, query the active compiler rather than guessing syntax or stdlib APIs:

```sh
blood --version
blood guide overview
blood guide std
blood map --sig 'std.<module>.*'
blood show <symbol>
```

See [AGENTS.md](AGENTS.md) and [.agents/skills/blood-ground-truth/SKILL.md](.agents/skills/blood-ground-truth/SKILL.md) for the agent-agnostic workflow and full compiler checklist.

## Engineering Rules

1. **Zero Capabilities (`caps: []`):** Never add host capabilities (`std.sys.Env`, `std.sys.Fs`, etc.), FFI (`ffi:`, `extern service`, `std.ffi.*`, `std.os.*`), or `std.Unsafe` to `pkg/i18n/package.blood` or any library module.
2. **Overflow & DoS Bounds:** All untrusted parsers must enforce explicit length/depth/item limits (`MAX_*` constants in `pkg/i18n/i18n.blood`) and overflow-safe bounds checks (`a > limit || b > limit - a`).
3. **File-Size Modularity:** Keep `.blood`, `.py`, and `.sh` files at `<= 500` lines soft target (`<= 650` lines hard limit).
4. **Hygiene:** Never include em dashes (`U+2014`) or local user home directory paths in code, scripts, or docs.
5. **15-Language Documentation Parity:** If you update `README.md` features, badges, or benchmarks, keep all 14 translated READMEs under `docs/i18n/` synchronized and passing `python3 -B scripts/check-harness.py`, `python3 -B scripts/check-arch.py`, and `python3 -B scripts/test-sensors.py`.

## Verification Gates

Run the full 8-stage gate (harness, architecture, sensor regression tests, CLDR/conformance determinism, `blood check`, `blood lint --dead` + `lexicon: true` + `arch_docs.py`, tests, `--release --guard`, examples + `.bdat` E2E, `i18n.gen` codegen, and dual 0-import WASM) before opening a pull request:

```sh
./scripts/gate.sh
```

For deeper testing after touching parsers, numeric routines, or formatters:

```sh
# Coverage-guided VM fuzzing across all 35 fuzz targets (core + all 4 companions)
blood test --fuzz 10s --tag fuzz

# Native AddressSanitizer and UndefinedBehaviorSanitizer suites
blood test --asan --skip-tag fuzz
blood test --ubsan --skip-tag fuzz

# Statistical microbenchmarks (-O3)
blood bench --samples 10
```

## Commit Format

Commits must follow [Conventional Commits](https://www.conventionalcommits.org/):

```text
<type>(<scope>): <concise imperative summary>
```

Allowed types: `feat`, `fix`, `perf`, `refactor`, `test`, `docs`, `build`, `ci`, `chore`, `revert`, `style`.
