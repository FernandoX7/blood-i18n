"""Adversarial regression tests for `arch_workspace.py`, companion isolation, and workspace rules."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from arch_workspace import check_companion_purity, check_workspace_and_manifests  # noqa: E402
from markdown_links import check_markdown_links, check_readme_parity  # noqa: E402


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ARCH = _load_module("check_arch_ws_mod", SCRIPT_DIR / "check-arch.py")


def make_full_workspace_fixture(tmp: Path, version: str = "1.0.0") -> Path:
    """Builds a minimal valid multi-package workspace fixture matching `blood-i18n` layout."""
    for d in (
        "pkg/i18n/locale", "pkg/i18n/catalog", "pkg/i18n/data", "pkg/i18n/mf2", "pkg/i18n/tests",
        "pkg/i18n_time/tests", "pkg/i18n_http/tests", "pkg/i18n_ui/tests", "pkg/i18n_tui/tests",
        "examples", "scripts", ".githooks",
    ):
        (tmp / d).mkdir(parents=True)
    consts = "\n".join(f"pub const {c}: u64 = 1u64" for c in ARCH.REQUIRED_DOS_CONSTANTS)
    lint_cmd = "blood lint --dead \\\n  --entry i18n.bench_sample\nblood lint --json\n"
    files = {
        "workspace.blood": (
            'Workspace {\n  toolchain: "0.0.28"\n  members: ["pkg/*"]\n  grants: [\n'
            '    Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }\n'
            '    Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs] }\n'
            '    Grant { source: .Blood, via: ["http", "tls.io"], caps: [.Fs, .Net] }\n'
            '    Grant { source: .Blood, via: ["tui", "terminal"], caps: [.Env], allow_ffi: true }\n  ]\n}\n'
        ),
        "blood-lint.json": '{"lexicon": true}\n',
        "pkg/i18n/package.blood": (
            f'Package {{\n  name: "i18n"\n  version: "{version}"\n  caps: []\n'
            '  deps: [\n    Dep { name: "decimal", source: .Blood }\n    Dep { name: "html", source: .Blood }\n  ]\n'
            '  test_deps: [\n    Dep { name: "verify", source: .Blood }\n  ]\n}\n'
        ),
        "pkg/i18n_time/package.blood": (
            f'Package {{\n  name: "i18n.time"\n  version: "{version}"\n  caps: [.Fs]\n'
            '  deps: [\n    Dep { name: "i18n" }\n    Dep { name: "time", source: .Blood, caps: [.Fs] }\n  ]\n}\n'
        ),
        "pkg/i18n_http/package.blood": (
            f'Package {{\n  name: "i18n.http"\n  version: "{version}"\n'
            '  caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler]\n'
            '  deps: [\n    Dep { name: "i18n" }\n'
            '    Dep { name: "http", source: .Blood, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }\n'
            '    Dep { name: "html", source: .Blood }\n  ]\n}\n'
        ),
        "pkg/i18n_ui/package.blood": (
            f'Package {{\n  name: "i18n.ui"\n  version: "{version}"\n  caps: []\n'
            '  deps: [\n    Dep { name: "i18n" }\n'
            '    Dep { name: "ui", source: .Blood, allow_ffi: true, allow_callbacks: ["blood_ui_live_relayout_cb"] }\n'
            '    Dep { name: "ui.tokens", source: .Blood }\n    Dep { name: "html", source: .Blood }\n  ]\n}\n'
        ),
        "pkg/i18n_tui/package.blood": (
            f'Package {{\n  name: "i18n.tui"\n  version: "{version}"\n  caps: [.Env]\n'
            '  deps: [\n    Dep { name: "i18n" }\n'
            '    Dep { name: "tui", source: .Blood, caps: [.Env], allow_ffi: true }\n'
            '    Dep { name: "ui.tokens", source: .Blood }\n    Dep { name: "html", source: .Blood }\n  ]\n}\n'
        ),
        "pkg/i18n/i18n.blood": f'namespace i18n\npub const VERSION: str = "{version}"\n{consts}\npub fn ok_env(e: std.sys.EnvMap) -> u64 {{ 0u64 }}\n',
        "pkg/i18n/locale/locale.blood": "namespace i18n\npub fn ok() -> u64 { 1u64 }\n",
        "pkg/i18n/message_parts.blood": "namespace i18n\npub fn check_url(s: str) { let _ = html.Url.parse(s) }\n",
        "pkg/i18n_time/time.blood": f'namespace i18n.time\npub const VERSION: str = "{version}"\npub fn load_zone() needs {{ std.sys.Fs }} {{}}\n',
        "pkg/i18n_time/mf2_zoned.blood": "namespace i18n.time\npub layer ZonedFunctions(tz: time.TimeZone, zone_id: str): i18n.Mf2Functions {}\n",
        "pkg/i18n_http/lib.blood": f'namespace i18n.http\npub const VERSION: str = "{version}"\n',
        "pkg/i18n_http/middleware.blood": "namespace i18n.http\npub layer LocalizedHeadersApp(): http.App needs { http.App } {}\n",
        "pkg/i18n_ui/lib.blood": f'namespace i18n.ui\npub const VERSION: str = "{version}"\n',
        "pkg/i18n_tui/lib.blood": f'namespace i18n.tui\npub const VERSION: str = "{version}"\n',
        "pkg/i18n/tests/bench_tests.blood": "namespace i18n\npriv  fn bench_helper() -> u64 { 1u64 }\npub fn bench_sample(mut b: std.perf.Bencher) {}\n",
        "examples/package.blood": (
            f'Package {{\n  name: "ex"\n  version: "{version}"\n  toolchain: "0.0.28"\n'
            '  caps: [.Stdio, .Fs, .Clock, .Net, .Process, .Random, .Scheduler, .Env]\n'
            '  deps: [\n'
            '    Dep { name: "i18n", source: .Path { path: "../pkg/i18n" } }\n'
            '    Dep { name: "i18n.time", source: .Path { path: "../pkg/i18n_time" }, caps: [.Fs] }\n'
            '    Dep { name: "i18n.http", source: .Path { path: "../pkg/i18n_http" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }\n'
            '    Dep { name: "i18n.ui", source: .Path { path: "../pkg/i18n_ui" } }\n'
            '    Dep { name: "i18n.tui", source: .Path { path: "../pkg/i18n_tui" }, caps: [.Env] }\n'
            '  ]\n  grants: [\n'
            '    Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }\n'
            '    Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs] }\n'
            '    Grant { source: .Blood, via: ["http", "tls.io"], caps: [.Fs, .Net] }\n'
            '    Grant { source: .Blood, via: ["tui", "terminal"], caps: [.Env], allow_ffi: true }\n'
            '  ]\n}\n'
        ),
        "examples/01_demo.blood": "namespace ex.demo\npub fn main() {}\n",
        "scripts/gate.sh": (
            "#!/usr/bin/env bash\n"
            "python3 -B scripts/check-harness.py\n"
            "python3 -B scripts/check-arch.py\n"
            "python3 -B scripts/test-sensors.py\n"
            "python3 -B tools/cldrgen/cldrgen.py --check\n"
            "python3 -B tools/conformancegen/conformancegen.py --check\n"
            "blood check\n"
            f"{lint_cmd}"
            "python3 -B scripts/arch_docs.py\n"
            "blood test --release --guard --skip-tag fuzz\n"
            "./scripts/verify-examples.sh\n"
            "./scripts/verify-codegen.sh\n"
            "./scripts/verify-wasm.sh\n"
        ),
        ".githooks/pre-commit": f"#!/usr/bin/env bash\nif grep -Eq '(^examples/)'; then ./scripts/verify-examples.sh; fi\n{lint_cmd}",
        "scripts/verify-examples.sh": (
            'Workspace {\n  toolchain: "0.0.28"\n  members: ["pkg/*", "examples"]\n  grants: [\n'
            '    Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }\n'
            '    Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs] }\n'
            '    Grant { source: .Blood, via: ["http", "tls.io"], caps: [.Fs, .Net] }\n'
            '    Grant { source: .Blood, via: ["tui", "terminal"], caps: [.Env], allow_ffi: true }\n  ]\n}\n'
            'run_and_assert "ex.demo.main" "ok"\n'
        ),
        "scripts/verify-wasm.sh": f'WASM_MAX_BYTES="${{WASM_MAX_BYTES:-360000}}"\ntoolchain: "0.0.28"\nversion: "{version}"\nif len(data) > max_bytes:\n  pass\n',
        "scripts/verify-codegen.sh": f'toolchain: "0.0.28"\nversion: "{version}"\n',
    }
    for rel, body in files.items():
        (tmp / rel).write_text(body, encoding="utf-8")
    return tmp


class WorkspaceIsolationTests(unittest.TestCase):
    def test_valid_workspace_passes_and_rejects_grant_and_member_violations(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = make_full_workspace_fixture(Path(td))
            errs: list[str] = []
            check_workspace_and_manifests(errs, root)
            check_companion_purity(errs, root)
            self.assertEqual(errs, [])

            # Grant targeting i18n or enabling allow_ffi on non-terminal grant must fail.
            ws_p = root / "workspace.blood"
            ws_orig = ws_p.read_text(encoding="utf-8")
            for needle, repl in (
                ('Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }', 'Grant { source: .Blood, via: ["i18n", "schedule"], caps: [.Clock] }'),
                ('Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs] }', 'Grant { source: .Blood, via: ["http", "tls"], caps: [.Fs], allow_ffi: true }'),
                ('members: ["pkg/*"]', 'members: ["pkg/i18n"]'),
            ):
                ws_p.write_text(ws_orig.replace(needle, repl), encoding="utf-8")
                m_errs: list[str] = []
                check_workspace_and_manifests(m_errs, root)
                self.assertTrue(m_errs, f"workspace mutation not caught: {repl}")
            ws_p.write_text(ws_orig, encoding="utf-8")

    def test_grant_source_required_on_workspace_and_examples(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = make_full_workspace_fixture(Path(td))
            good_grant = 'Grant { source: .Blood, via: ["http", "schedule"], caps: [.Clock] }'
            bad_grants = (
                'Grant { via: ["http", "schedule"], caps: [.Clock] }',
                'Grant { source: .Git { url: "https://example.com" }, via: ["http", "schedule"], caps: [.Clock] }',
                'Grant { source: .Git { url: "source: .Blood" }, via: ["http", "schedule"], caps: [.Clock] }',
                'Grant { source: .Blood { path: "x" }, via: ["http", "schedule"], caps: [.Clock] }',
                'Grant { source: .Blood.Sub, via: ["http", "schedule"], caps: [.Clock] }',
                'Grant { source: .Blood(123), via: ["http", "schedule"], caps: [.Clock] }',
            )
            for rel in ("workspace.blood", "examples/package.blood", "scripts/verify-examples.sh"):
                p = root / rel
                orig = p.read_text(encoding="utf-8")
                for bad in bad_grants:
                    p.write_text(orig.replace(good_grant, bad), encoding="utf-8")
                    errs: list[str] = []
                    check_workspace_and_manifests(errs, root)
                    self.assertTrue(any(rel in e and "source: .Blood" in e for e in errs), (rel, bad, errs))
                p.write_text(orig, encoding="utf-8")

    def test_member_manifest_escalation_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = make_full_workspace_fixture(Path(td))

            # Member manifests must not declare toolchain:, extra members, or escalate caps/deps.
            rogue = root / "pkg" / "rogue"
            rogue.mkdir()
            (rogue / "package.blood").write_text('Package { name: "rogue" }\n', encoding="utf-8")
            m_errs = []
            check_workspace_and_manifests(m_errs, root)
            self.assertTrue(any("unexpected workspace member" in e for e in m_errs), m_errs)
            (rogue / "package.blood").unlink()
            rogue.rmdir()

            tui_pkg = root / "pkg" / "i18n_tui" / "package.blood"
            tui_orig = tui_pkg.read_text(encoding="utf-8")
            for bad_tui in (
                tui_orig.replace('version: "1.0.0"', 'version: "1.0.0"\n  toolchain: "0.0.28"'),
                tui_orig.replace('Dep { name: "html", source: .Blood }', 'Dep { name: "terminal", source: .Blood, caps: [.Env] }'),
                tui_orig.replace('Dep { name: "i18n" }', 'Dep { name: "i18n", allow_ffi: true }'),
            ):
                tui_pkg.write_text(bad_tui, encoding="utf-8")
                m_errs = []
                check_workspace_and_manifests(m_errs, root)
                self.assertTrue(m_errs, f"i18n_tui manifest violation not caught: {bad_tui}")
            tui_pkg.write_text(tui_orig, encoding="utf-8")

            ui_pkg = root / "pkg" / "i18n_ui" / "package.blood"
            ui_orig = ui_pkg.read_text(encoding="utf-8")
            ui_pkg.write_text(ui_orig.replace("caps: []", "caps: [.Fs]"), encoding="utf-8")
            m_errs = []
            check_workspace_and_manifests(m_errs, root)
            self.assertTrue(any("i18n_ui/package.blood" in e for e in m_errs), m_errs)
            ui_pkg.write_text(ui_orig, encoding="utf-8")

    def test_companion_source_purity_fuzz_tags_and_readme_path_parity(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = make_full_workspace_fixture(Path(td))
            # std.sys.Fs outside time.blood in i18n_time and any std.sys.* in i18n_http/ui/tui must fail.
            for rel, snippet in (
                ("pkg/i18n_time/zone_names.blood", "namespace i18n.time\npub fn leak() needs { std.sys.Fs } {}\n"),
                ("pkg/i18n_http/leak.blood", "namespace i18n.http\npub fn leak() needs { std.sys.Net } {}\n"),
                ("pkg/i18n_ui/leak.blood", "namespace i18n.ui\npub fn leak() { let _ = std.Unsafe }\n"),
                ("pkg/i18n_tui/leak.blood", "namespace i18n.tui\npub fn leak() needs { std.sys.Env } {}\n"),
                ("pkg/i18n_tui/wrong_ns.blood", "namespace i18n\npub fn bad() {}\n"),
                ("pkg/i18n_http/sub/package.blood", 'Package { name: "sub" }\n'),
            ):
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(snippet, encoding="utf-8")
                errs: list[str] = []
                check_companion_purity(errs, root)
                self.assertTrue(errs, f"companion purity leak not caught in {rel}: {errs}")
                p.unlink()

            # Untagged std.Tape fuzzer in a companion test suite must be caught by check_fuzz_tags.
            fuzz_p = root / "pkg" / "i18n_time" / "tests" / "bad_fuzz.blood"
            fuzz_p.write_text('namespace i18n.time\ntest "untagged" (seed: u64, mut t: std.Tape) {}\n', encoding="utf-8")
            f_errs: list[str] = []
            ARCH.check_fuzz_tags(f_errs, root)
            self.assertTrue(any("i18n_time/tests/bad_fuzz.blood" in e for e in f_errs), f_errs)
            fuzz_p.unlink()

            # check_readme_parity must require `path: "pkg/i18n"`, `toolchain: "0.0.28"`, and `tag: "v1.0.0"`.
            (root / "assets").mkdir()
            (root / "docs" / "i18n").mkdir(parents=True)
            (root / "assets" / "blood-i18n-mark.svg").write_text("<svg/>\n", encoding="utf-8")
            langs = ("es", "zh-hans", "hi", "fr", "de", "ja", "pt-br", "nl", "ko", "pl", "it", "ru", "tr", "id")
            all_links_root = " ".join(f"[{lg}](docs/i18n/README.{lg}.md)" for lg in langs)
            base_body = '![mark](assets/blood-i18n-mark.svg) https://tinyblood.com/ toolchain: "0.0.28" tag: "v1.0.0" '
            (root / "README.md").write_text(f"{base_body}{all_links_root}\n", encoding="utf-8")
            for lg in langs:
                others = " ".join(f"[{o}](README.{o}.md)" for o in langs if o != lg)
                (root / "docs" / "i18n" / f"README.{lg}.md").write_text(
                    f'![mark](../../assets/blood-i18n-mark.svg) https://tinyblood.com/ toolchain: "0.0.28" '
                    f'tag: "v1.0.0" path: "pkg/i18n" [en](../../README.md) {others}\n',
                    encoding="utf-8",
                )
            r_files = ["README.md"] + [f"docs/i18n/README.{lg}.md" for lg in langs]
            r_errs: list[str] = []
            r_links = check_markdown_links(r_files, r_errs, root)
            check_readme_parity(r_links, r_errs, root)
            self.assertTrue(any('README.md: must cite `path: "pkg/i18n"`' in e for e in r_errs), r_errs)
