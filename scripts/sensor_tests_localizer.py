"""Adversarial regression tests for `arch_localizer.py` and `service Localizer` rules."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from arch_localizer import check_localizer_purity  # noqa: E402


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ARCH = _load_module("check_arch_loc_mod", SCRIPT_DIR / "check-arch.py")

VALID_LOCALIZER_SRC = (
    "namespace i18n\n"
    "pub service Localizer {\n"
    "    fn locale() -> Locale;\n"
    "    fn t(key: str, args: [ArgEntry]) -> str fails { Error };\n"
    "}\n"
    "pub layer Localizer.Catalog(locale: Locale, catalog: CompiledCatalog): Localizer {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.Static(locale: Locale): Localizer {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.Keys(locale: Locale): Localizer {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.Pseudo(mode: PseudoMode): Localizer needs { Localizer } {\n"
    "    fn locale() -> Locale { Localizer.locale() }\n"
    "}\n"
)


def _make_localizer_repo(tmp: Path) -> Path:
    for d in ("tests", "examples", "scripts", ".githooks", "locale", "catalog"):
        (tmp / d).mkdir()
    consts = "\n".join(f"pub const {c}: u64 = 1u64" for c in ARCH.REQUIRED_DOS_CONSTANTS)
    lint_cmd = "blood lint --dead \\\n  --entry i18n.bench_sample\nblood lint --json\n"
    files = {
        "package.blood": 'Package {\n  name: "i18n"\n  version: "0.3.0"\n  toolchain: "0.0.26"\n  caps: []\n}\n',
        "blood-lint.json": '{"lexicon": true}\n',
        "examples/package.blood": (
            'Package {\n  name: "ex"\n  version: "0.3.0"\n  toolchain: "0.0.26"\n  caps: [.Stdio]\n'
            '  deps: [Dep { name: "i18n", source: .Path { path: ".." } }]\n}\n'
        ),
        "i18n.blood": f'namespace i18n\npub const VERSION: str = "0.3.0"\n{consts}\n',
        "locale/locale.blood": "namespace i18n\npub fn ok() -> u64 { 1u64 }\n",
        "message_parts.blood": "namespace i18n\npub fn check_url(s: str) { let _ = html.Url.parse(s) }\n",
        "catalog/localizer.blood": VALID_LOCALIZER_SRC,
        "tests/bench_tests.blood": "namespace i18n\npub fn bench_sample(mut b: std.perf.Bencher) {}\n",
        "scripts/gate.sh": f"#!/usr/bin/env bash\n{lint_cmd}",
        ".githooks/pre-commit": f"#!/usr/bin/env bash\n{lint_cmd}",
        "examples/01_demo.blood": "namespace ex.demo\npub fn main() {}\n",
        "scripts/verify-examples.sh": 'toolchain: "0.0.26"\nrun_and_assert "ex.demo.main" "ok"\n',
        "scripts/verify-wasm.sh": (
            'WASM_MAX_BYTES="${WASM_MAX_BYTES:-360000}"\n'
            'toolchain: "0.0.26"\nversion: "0.3.0"\nif len(data) > max_bytes:\n  pass\n'
        ),
    }
    for rel, body in files.items():
        (tmp / rel).write_text(body, encoding="utf-8")
    return tmp


class LocalizerSensorTests(unittest.TestCase):
    def test_positive_control_passes_purity_and_main(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_localizer_repo(Path(td))
            errs: list[str] = []
            check_localizer_purity(errs, root)
            self.assertEqual(errs, [])
            self.assertEqual(ARCH.main(root), 0)

    def test_rejects_layer_with_host_service_leak(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_localizer_repo(Path(td))
            (root / "catalog" / "pseudo.blood").write_text(
                "namespace i18n\n"
                "pub layer Localizer.Bad: Localizer needs { std.sys.Fs } {\n"
                "    fn locale() -> Locale { Localizer.locale() }\n"
                "}\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            check_localizer_purity(errs, root)
            self.assertTrue(any("std.sys.Fs" in e and "Localizer.Bad" in e for e in errs), errs)

    def test_rejects_service_localizer_op_with_host_service_leak(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_localizer_repo(Path(td))
            bad_src = VALID_LOCALIZER_SRC.replace(
                "fn locale() -> Locale;",
                "fn locale() -> Locale needs { std.sys.Clock };",
                1,
            )
            (root / "catalog" / "localizer.blood").write_text(bad_src, encoding="utf-8")
            errs: list[str] = []
            check_localizer_purity(errs, root)
            self.assertTrue(any("std.sys.Clock" in e for e in errs), errs)

    def test_rejects_core_module_referencing_localizer_or_pseudo(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_localizer_repo(Path(td))
            for leak in (
                "pub fn bad() needs { Localizer } {}",
                "pub fn bad(m: PseudoMode) -> str { pseudolocalize(m, \"hi\") }",
            ):
                (root / "locale" / "locale.blood").write_text(
                    f"namespace i18n\n{leak}\n", encoding="utf-8"
                )
                errs: list[str] = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any("core-layer violation" in e for e in errs), (leak, errs))

    def test_requires_localizer_modules_classified_and_rejects_unclassified(self) -> None:
        for mod in ("catalog/localizer.blood", "catalog/pseudo.blood", "catalog/audit_report.blood"):
            self.assertIn(mod, ARCH.MESSAGE_MODULES)
        with tempfile.TemporaryDirectory() as td:
            root = _make_localizer_repo(Path(td))
            orig = ARCH.MESSAGE_MODULES
            try:
                ARCH.MESSAGE_MODULES = orig - {"catalog/localizer.blood"}
                errs: list[str] = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(
                    any("catalog/localizer.blood: unclassified library module" in e for e in errs),
                    errs,
                )
            finally:
                ARCH.MESSAGE_MODULES = orig
