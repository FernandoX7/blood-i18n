"""Regression tests for blood_lexer.py, check-arch.py, and .githooks/pre-commit."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from blood_lexer import (  # noqa: E402
    mask_blood_for_fuzz_scan,
    strip_blood_comments_and_strings,
    strip_blood_comments_only,
)


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ARCH = _load_module("check_arch_mod", SCRIPT_DIR / "check-arch.py")


def _make_minimal_arch_repo(tmp: Path) -> Path:
    """Creates a minimal valid repo fixture for check-arch.py mutation tests."""
    for d in ("tests", "examples", "scripts", ".githooks", "locale"):
        (tmp / d).mkdir()
    consts = "\n".join(f"pub const {c}: u64 = 1u64" for c in ARCH.REQUIRED_DOS_CONSTANTS)
    lint_cmd = 'blood lint --dead \\\n  --entry i18n.bench_sample\nblood lint --json\n'
    files = {
        "package.blood": 'Package {\n  name: "i18n"\n  version: "0.3.0"\n  toolchain: "0.0.26"\n  caps: []\n}\n',
        "blood-lint.json": '{"lexicon": true}\n',
        "examples/package.blood": (
            'Package {\n  name: "ex"\n  version: "0.3.0"\n  toolchain: "0.0.26"\n  caps: [.Stdio]\n'
            '  deps: [Dep { name: "i18n", source: .Path { path: ".." } }]\n}\n'
        ),
        "i18n.blood": f'namespace i18n\npub const VERSION: str = "0.3.0"\n{consts}\npub fn ok_env(e: std.sys.EnvMap) -> u64 {{ 0u64 }}\n',
        "message_parts.blood": "namespace i18n\npub fn check_url(s: str) { let _ = html.Url.parse(s) }\n",
        "tests/bench_tests.blood": "namespace i18n\npriv  fn bench_helper() -> u64 { 1u64 }\npub fn bench_sample(mut b: std.perf.Bencher) {}\n",
        "scripts/gate.sh": f"#!/usr/bin/env bash\npython3 -B tools/cldrgen/cldrgen.py --check\n./scripts/verify-codegen.sh\n{lint_cmd}",
        ".githooks/pre-commit": f"#!/usr/bin/env bash\n{lint_cmd}",
        "examples/01_demo.blood": "namespace ex.demo\npub fn main() {}\n",
        "scripts/verify-examples.sh": 'toolchain: "0.0.26"\nrun_and_assert "ex.demo.main" "ok"\n',
        "scripts/verify-wasm.sh": 'WASM_MAX_BYTES="${WASM_MAX_BYTES:-360000}"\ntoolchain: "0.0.26"\nversion: "0.3.0"\nif len(data) > max_bytes:\n  pass\n',
    }
    for rel, body in files.items():
        (tmp / rel).write_text(body, encoding="utf-8")
    return tmp


class BloodLexerAndPurityTests(unittest.TestCase):
    def test_char_literals_quotes_and_braces_in_interpolation(self) -> None:
        src = (
            "namespace i18n\n"
            "pub fn a() { let q = '\"'; let x = std.Unsafe }\n"
            'pub fn b() { let s = "${f(\'}\') + std.Unsafe}" }\n'
            'pub fn c() { let s = "${f(\'\\u{7D}\') + std.ffi.call()}" }\n'
            "pub fn d() { let e = '\\'' ; let y = std.os.Libc }\n"
        )
        stripped = strip_blood_comments_and_strings(src)
        self.assertIn("std.Unsafe", stripped)
        self.assertIn("std.ffi.call", stripped)
        self.assertIn("std.os.Libc", stripped)
        self.assertEqual(stripped.count("std.Unsafe"), 2)

    def test_byte_c_raw_and_interpolated_strings(self) -> None:
        safe_src = (
            "namespace i18n\n"
            'let a = b"std.Unsafe extern service c\\"x\\""\n'
            'let b = r#"std.Unsafe @export @c_fn"#\n'
            'let c = r##"line1\nstd.Unsafe\nline3"##\n'
            'let d = "std.Unsafe $$unsafe"\n'
            "let r#region = 1u64\n"
            '// c"commented" std.Unsafe\n'
        )
        stripped = strip_blood_comments_and_strings(safe_src)
        for pat, _ in ARCH.FORBIDDEN_LIB_PATTERNS:
            self.assertIsNone(pat.search(stripped), f"unexpected match on safe source: {pat.pattern}")
        self.assertIn("r#region", stripped)

        cstr_stripped = strip_blood_comments_and_strings('let x = c"hello"\n')
        self.assertIn("__BLOOD_CSTR__", cstr_stripped)
        interp_stripped = strip_blood_comments_and_strings('let s = "hi ${foo("ok") + std.Unsafe}"\n')
        self.assertIn("std.Unsafe", interp_stripped)
        ident_interp = strip_blood_comments_and_strings('let s = "hi $unsafe"\n')
        self.assertIn("unsafe", ident_interp)

    def test_mask_blood_preserves_offsets_and_hides_fake_tests(self) -> None:
        src = (
            'namespace i18n // comment\n'
            'let a = r#"test "fake1" (seed: u64, mut t: std.Tape)"#\n'
            'let b = r#"line1\ntest "fake2" (seed: u64, mut t: std.Tape)\nline3"#\n'
            'let c = "x ${foo(\'}\') /* c */}"\n'
            '@tag("fuzz")\n'
            'test "real" (seed: u64, mut t: std.Tape) {}\n'
        )
        no_comments, masked = mask_blood_for_fuzz_scan(src)
        self.assertEqual(len(no_comments), len(src))
        self.assertEqual(len(masked), len(src))
        self.assertEqual(no_comments.count("\n"), src.count("\n"))
        self.assertEqual(masked.count("\n"), src.count("\n"))
        matches = list(ARCH.TEST_DECL_RE.finditer(masked))
        self.assertEqual(len(matches), 1)
        self.assertEqual(strip_blood_comments_only("a // b\nc"), "a \nc")

        # Unclosed `${` ending with `}` at EOF must never append a phantom brace
        for eof_src in ('let s = "${{}', 'let s = "${foo', 'let s = r#"unclosed'):
            nc, mk = mask_blood_for_fuzz_scan(eof_src)
            self.assertEqual(len(nc), len(eof_src), f"offset mismatch on {eof_src!r}")
            self.assertEqual(len(mk), len(eof_src), f"mask mismatch on {eof_src!r}")

    def test_purity_patterns_and_envmap_positive_control(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_minimal_arch_repo(Path(td))
            errors: list[str] = []
            ARCH.check_library_purity_and_layering(errors, root)
            self.assertEqual(errors, [])

            bad_snippets = [
                ("std.Unsafe", "pub fn f() needs { std.Unsafe } {}"),
                ("extern service", "extern service Foo {}"),
                ("std.ffi.*", "pub fn f() { let _ = std.ffi.ptr() }"),
                ("std.os.*", "pub fn f() { let _ = std.os.Libc }"),
                ("@export", '@export("x")\npub fn f() {}'),
                ("@c_fn", "@c_fn\npub fn f() {}"),
                ("@objc_block", '@objc_block("once")\npub fn f() {}'),
                ('c"..."', 'pub fn f() { let _ = c"abc" }'),
                ("std.sys.Env", "pub fn f(e: std.sys.Env) {}"),
                ("std.sys.EnvMapExtra", "pub fn f(e: std.sys.EnvMapExtra) {}"),
                ("std.perf.Bencher", "pub fn f(b: std.perf.Bencher) {}"),
                ("bare fn bench_", "fn bench_leak() {}"),
            ]
            for label, snippet in bad_snippets:
                (root / "locale" / "locale.blood").write_text(f"namespace i18n\n{snippet}\n", encoding="utf-8")
                errs: list[str] = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(errs, f"expected purity failure for {label}")

            (root / "locale" / "locale.blood").write_text(
                "namespace i18n\npub fn ok(e: std.sys.EnvMap) { let _ = b\"std.sys.Fs\" }\n"
                "priv  fn bench_local() {}\n",
                encoding="utf-8",
            )
            ok_errs: list[str] = []
            ARCH.check_library_purity_and_layering(ok_errs, root)
            self.assertEqual(ok_errs, [])

            # Empty whitespace/newline `test_caps` must pass; non-empty `test_caps` must fail
            pkg_orig = (root / "package.blood").read_text(encoding="utf-8")
            for tc_val, expect_err in (("[ ]", False), ("[\n]", False), ("[.Stdio]", True)):
                (root / "package.blood").write_text(
                    pkg_orig.replace("caps: []", f"caps: []\n  test_caps: {tc_val}"), encoding="utf-8"
                )
                m_errs: list[str] = []
                ARCH.check_manifest_contracts(m_errs, root)
                self.assertEqual(bool(m_errs), expect_err, f"test_caps={tc_val!r}: {m_errs}")
            (root / "package.blood").write_text(pkg_orig, encoding="utf-8")

            # blood-lint.json lexicon opt-in (no `allow` bypass) & mechanical WASM_MAX_BYTES budget
            lint_p = root / "blood-lint.json"
            for bad_cfg in (None, '{"lexicon": false}\n', '{"lexicon": true, "allow": ["banned_knob_name"]}\n', "{bad"):
                if bad_cfg is None:
                    lint_p.unlink()
                else:
                    lint_p.write_text(bad_cfg, encoding="utf-8")
                m_errs = []
                ARCH.check_manifest_contracts(m_errs, root)
                self.assertTrue(any("blood-lint.json" in e for e in m_errs), f"lexicon={bad_cfg!r}: {m_errs}")
            lint_p.write_text('{"lexicon": true}\n', encoding="utf-8")

            wasm_p = root / "scripts" / "verify-wasm.sh"
            wasm_orig = wasm_p.read_text(encoding="utf-8")
            for bad_wasm in (
                '# WASM_MAX_BYTES=360000\ntoolchain: "0.0.26"\nversion: "0.3.0"\n',
                'WASM_MAX_BYTES="${WASM_MAX_BYTES:-360000}"\ntoolchain: "0.0.26"\nversion: "0.3.0"\n',
            ):
                wasm_p.write_text(bad_wasm, encoding="utf-8")
                m_errs = []
                ARCH.check_manifest_contracts(m_errs, root)
                self.assertTrue(any("WASM_MAX_BYTES" in e for e in m_errs), (bad_wasm, m_errs))
            wasm_p.write_text(wasm_orig, encoding="utf-8")

    def test_core_layering_dos_bounds_and_url_parse(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_minimal_arch_repo(Path(td))
            for leak in (
                "pub fn bad() { let _ = html.Html; let _ = std.json.Cursor }",
                "pub fn bad() { let _ = format_message_html(); let _ = validate_template(); let _ = parse_mf2() }",
            ):
                (root / "locale" / "locale.blood").write_text(f"namespace i18n\n{leak}\n", encoding="utf-8")
                errs: list[str] = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any("core-layer violation" in e for e in errs), leak)

            for rel, content, needle in (
                ("locale/locale.blood", "namespace i18n.evil\npub fn ok() {}\n", "must declare flat `namespace i18n`"),
                ("locale/package.blood", 'Package { name: "sub" }\n', "child package.blood"),
                ("locale/orphan_mod.blood", "namespace i18n\n", "unclassified library module"),
            ):
                p = root / rel
                p.write_text(content, encoding="utf-8")
                errs = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any(needle in e for e in errs), (rel, errs))
                p.unlink()

            i18n_orig = (root / "i18n.blood").read_text(encoding="utf-8")
            for const_name in ("MAX_JSON_CATALOG_KEYS", "MAX_CATALOG_MAP_BYTES"):
                (root / "i18n.blood").write_text(
                    i18n_orig.replace(const_name, "MAX_OTHER"), encoding="utf-8"
                )
                errs = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any(const_name in e for e in errs))
            (root / "i18n.blood").write_text(i18n_orig, encoding="utf-8")

            (root / "message_parts.blood").write_text(
                "namespace i18n\n// html.Url.parse(s)\npub fn noop() {}\n", encoding="utf-8"
            )
            errs = []
            ARCH.check_library_purity_and_layering(errs, root)
            self.assertTrue(any("html.Url.parse" in e for e in errs))


class FuzzBenchmarkAndHookTests(unittest.TestCase):
    def test_fuzz_tags_multiline_stacked_and_missing(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_minimal_arch_repo(Path(td))
            (root / "tests" / "fuzz_ok.blood").write_text(
                "namespace i18n\n"
                'let fake = r#"line1\ntest "fake" (seed: u64, mut t: std.Tape)\nline3"#\n'
                'let fake2 = r#"test "fake2" (seed: u64, mut t: std.Tape)"#\n'
                '@tag(\n  "slow",\n  "fuzz"\n)\n'
                '@budget(max_heap_allocs: 0)\n'
                'test "stacked" (seed: u64, mut t: std.Tape) {}\n'
                '@tag(\n  "fuzz") test "inline_close" (seed: u64, mut t: std.Tape) {}\n'
                '@ tag("fuzz")\n'
                'test "space_after_at" (seed: u64, mut t: std.Tape) {}\n'
                '@tag(r#"fuzz"#)\n'
                'test r#"raw_name"# (seed: u64, mut t: std.Tape) {}\n'
                'test "non_tape" () {}\n',
                encoding="utf-8",
            )
            errs: list[str] = []
            ARCH.check_fuzz_tags(errs, root)
            self.assertEqual(errs, [])

            (root / "tests" / "fuzz_bad.blood").write_text(
                "namespace i18n\n"
                '@tag("slow")\n'
                'test "missing_tag" (seed: u64, mut t: std.Tape) {}\n'
                '@skip(r#"see @tag("fuzz")"#)\n'
                'test "raw_attr_bypass" (seed: u64, mut t: std.Tape) {}\n'
                '@other(@tag("fuzz"))\n'
                'test "nested_tag_bypass" (seed: u64, mut t: std.Tape) {}\n'
                '@tag(b"fuzz")\n'
                'test "b_str_bypass" (seed: u64, mut t: std.Tape) {}\n'
                '@tag("not \\"fuzz\\"")\n'
                'test "escaped_substr_bypass" (seed: u64, mut t: std.Tape) {}\n'
                'test "multiline\nname" (seed: u64, mut t: std.Tape) {}\n'
                'test r#"raw "untagged""# (seed: u64, mut t: std.Tape) {}\n'
                'test r"raw0_untagged" (seed: u64, mut t: std.Tape) {}\n',
                encoding="utf-8",
            )
            errs = []
            ARCH.check_fuzz_tags(errs, root)
            self.assertEqual(len(errs), 8, errs)
            self.assertTrue(all('missing `@tag("fuzz")`' in e for e in errs))

    def test_benchmarks_priv_whitespace_bare_fn_and_duplicates(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_minimal_arch_repo(Path(td))
            errs: list[str] = []
            ARCH.check_benchmarks_and_lint_sync(errs, root)
            self.assertEqual(errs, [])

            # Bare `fn bench_bare` and same-line `@inline pub fn bench_attr` must be detected
            (root / "tests" / "bench_tests.blood").write_text(
                "namespace i18n\npriv  fn bench_helper() {}\n"
                "pub fn bench_sample(mut b: std.perf.Bencher) {}\n"
                "fn bench_bare(mut b: std.perf.Bencher) {}\n"
                "@inline pub fn bench_attr(mut b: std.perf.Bencher) {}\n",
                encoding="utf-8",
            )
            errs = []
            ARCH.check_benchmarks_and_lint_sync(errs, root)
            self.assertTrue(any("i18n.bench_bare" in e and "i18n.bench_attr" in e for e in errs), errs)

            # Duplicate --entry flags and missing `blood lint --json` must fail
            dup = (
                "#!/usr/bin/env bash\nblood lint --dead \\\n"
                "  --entry i18n.bench_sample \\\n  --entry i18n.bench_sample \\\n"
                "  --entry i18n.bench_bare \\\n  --entry i18n.bench_attr\n"
            )
            (root / "scripts" / "gate.sh").write_text(dup, encoding="utf-8")
            (root / ".githooks" / "pre-commit").write_text(dup, encoding="utf-8")
            errs = []
            ARCH.check_benchmarks_and_lint_sync(errs, root)
            self.assertTrue(any("duplicate `--entry`" in e for e in errs))
            self.assertEqual(sum("blood lint --json" in e for e in errs), 2, errs)

    def test_pre_commit_runs_blood_checks_on_staged_blood_deletion(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            for cmd in (["git", "init", "-q"], ["git", "config", "user.email", "t@e.com"], ["git", "config", "user.name", "T"]):
                subprocess.run(cmd, cwd=tmp, check=True)
            for d in ("scripts", ".githooks", "bin"):
                (tmp / d).mkdir()
            shutil.copy2(REPO_ROOT / ".githooks" / "pre-commit", tmp / ".githooks" / "pre-commit")
            sensors_log = tmp / "sensors.log"
            for rel, body in (
                ("scripts/check-harness.py", "print('ok')\n"),
                ("scripts/check-arch.py", "print('ok')\n"),
                ("scripts/test-sensors.py", f"import pathlib; pathlib.Path({str(sensors_log)!r}).write_text('ran\\n', encoding='utf-8')\n"),
                ("scripts/noop.sh", "#!/usr/bin/env bash\ntrue\n"),
                ("dummy.blood", "namespace i18n\n"),
                ("rename_me.blood", "namespace i18n\npub fn x() -> u64 { 1u64 }\n"),
                ("notes.md", "# ok\n"),
            ):
                (tmp / rel).write_text(body, encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=tmp, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=tmp, check=True)

            log_file = tmp / "blood.log"
            fake_blood = tmp / "bin" / "blood"
            fake_blood.write_text(
                f'#!/usr/bin/env bash\nprintf "%s\\n" "$*" >> "{log_file}"\n'
                'if [[ "$*" == "lint --json" ]]; then\n'
                '  if [[ -n "${FAKE_LINT_JSON:-}" ]]; then printf "%s\\n" "$FAKE_LINT_JSON"; else printf \'%s\\n\' \'{"count":0,"findings":[]}\'; fi\n'
                '  exit "${FAKE_LINT_RC:-0}"\nfi\n',
                encoding="utf-8",
            )
            fake_blood.chmod(fake_blood.stat().st_mode | stat.S_IXUSR)
            env = {**os.environ, "PATH": f"{tmp / 'bin'}:{os.environ['PATH']}", "PYTHONDONTWRITEBYTECODE": "1"}

            # Positive control: staged markdown edit should NOT invoke blood
            (tmp / "notes.md").write_text("# updated\n", encoding="utf-8")
            subprocess.run(["git", "add", "notes.md"], cwd=tmp, check=True)
            subprocess.run(["bash", ".githooks/pre-commit"], cwd=tmp, env=env, capture_output=True, check=True)
            self.assertFalse(log_file.exists())

            # Adversarial control: staged .blood deletion invokes check + lint --dead + lint --json
            subprocess.run(["git", "rm", "-q", "dummy.blood"], cwd=tmp, check=True)
            subprocess.run(["bash", ".githooks/pre-commit"], cwd=tmp, env=env, capture_output=True, check=True)
            logged = log_file.read_text(encoding="utf-8")
            self.assertIn("check", logged)
            self.assertIn("lint --dead", logged)
            self.assertIn("lint --json", logged)
            self.assertFalse(sensors_log.exists())

            # Adversarial control 2: `git mv *.blood -> *.txt`, sensor edit, and blood-lint.json lexicon fail
            subprocess.run(["git", "commit", "-q", "-m", "rm dummy"], cwd=tmp, check=True)
            log_file.unlink()
            subprocess.run(["git", "mv", "rename_me.blood", "rename_me.txt"], cwd=tmp, check=True)
            subprocess.run(["bash", ".githooks/pre-commit"], cwd=tmp, env=env, capture_output=True, check=True)
            self.assertIn("lint --dead", log_file.read_text(encoding="utf-8"))

            (tmp / "scripts" / "check-arch.py").write_text("print('ok2')\n", encoding="utf-8")
            subprocess.run(["git", "add", "scripts/check-arch.py"], cwd=tmp, check=True)
            subprocess.run(["bash", ".githooks/pre-commit"], cwd=tmp, env=env, capture_output=True, check=True)
            self.assertTrue(sensors_log.exists())

            subprocess.run(["git", "commit", "-q", "-m", "mv and sensor"], cwd=tmp, check=True)
            log_file.unlink()
            (tmp / "blood-lint.json").write_text('{"lexicon": true}\n', encoding="utf-8")
            subprocess.run(["git", "add", "blood-lint.json"], cwd=tmp, check=True)
            subprocess.run(["bash", ".githooks/pre-commit"], cwd=tmp, env=env, capture_output=True, check=True)
            self.assertIn("lint --json", log_file.read_text(encoding="utf-8"))

            # Lexicon advice (exit 0, count=1), warning (exit 1, count=1), and schema-missing `{}` MUST fail pre-commit
            bad_json = '{"count":1,"findings":[{"rule":"banned_knob_name","message":"use options","span":{"file":"a.blood","line":3}}]}'
            for payload, rc, needle in ((bad_json, "0", "[banned_knob_name]"), (bad_json, "1", "[banned_knob_name]"), ("{}", "0", "count=None")):
                res = subprocess.run(
                    ["bash", ".githooks/pre-commit"], cwd=tmp,
                    env={**env, "FAKE_LINT_JSON": payload, "FAKE_LINT_RC": rc}, capture_output=True, text=True, check=False,
                )
                self.assertNotEqual(res.returncode, 0, f"pre-commit allowed {payload} (rc={rc})")
                self.assertIn(needle, res.stderr)
