"""Adversarial regression tests for `arch_localizer.py` and pure `Localizer` + `DataProvider` rules."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

from sensor_tests_workspace import make_full_workspace_fixture  # noqa: E402

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from arch_localizer import (  # noqa: E402
    check_data_provider_purity,
    check_localizer_purity,
    check_mf2_functions_purity,
    check_pure_services,
)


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
    "pub layer Localizer.CatalogWithProviders(locale: Locale, catalog: CompiledCatalog): Localizer needs { DataProvider, Mf2Functions } {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.CatalogWithFunctions(locale: Locale, catalog: CompiledCatalog): Localizer needs { Mf2Functions } {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.Static(locale: Locale): Localizer {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.StaticWithData(locale: Locale): Localizer needs { DataProvider } {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.Keys(locale: Locale): Localizer {\n"
    "    fn locale() -> Locale { locale.clone() }\n"
    "}\n"
    "pub layer Localizer.Pseudo(mode: PseudoMode): Localizer needs { Localizer } {\n"
    "    fn locale() -> Locale { Localizer.locale() }\n"
    "}\n"
)

VALID_DATA_PROVIDER_SRC = (
    "namespace i18n\n"
    "pub service DataProvider {\n"
    "    fn cldr_version() -> str;\n"
    "}\n"
    "pub layer DataProvider.Baked: DataProvider {\n"
    "    fn cldr_version() -> str { CLDR_VERSION }\n"
    "}\n"
    "pub layer DataProvider.Blob(provider: BlobProvider): DataProvider {\n"
    "    fn cldr_version() -> str { provider.cldr_version() }\n"
    "}\n"
)

VALID_MF2_FUNCTIONS_SRC = (
    "namespace i18n\n"
    "pub service Mf2Functions {\n"
    "    fn has_function(name: str) -> bool;\n"
    "}\n"
    "pub layer Mf2Functions.Empty: Mf2Functions {\n"
    "    fn has_function(_name: str) -> bool { false }\n"
    "}\n"
    "pub layer Mf2Functions.Registry(registry: FunctionRegistry): Mf2Functions {\n"
    "    fn has_function(name: str) -> bool { registry.contains(name) }\n"
    "}\n"
)


def _make_pure_services_repo(tmp: Path) -> Path:
    root = make_full_workspace_fixture(tmp, version="1.0.0")
    (root / "tools").mkdir()
    (root / "pkg" / "i18n" / "catalog" / "localizer.blood").write_text(VALID_LOCALIZER_SRC, encoding="utf-8")
    (root / "pkg" / "i18n" / "data" / "provider.blood").write_text(VALID_DATA_PROVIDER_SRC, encoding="utf-8")
    (root / "pkg" / "i18n" / "mf2" / "mf2_functions.blood").write_text(VALID_MF2_FUNCTIONS_SRC, encoding="utf-8")
    return root


class PureServicesSensorTests(unittest.TestCase):
    def test_positive_control_passes_purity_and_main(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            for fn in (check_localizer_purity, check_data_provider_purity, check_mf2_functions_purity, check_pure_services):
                errs: list[str] = []
                fn(errs, root)
                self.assertEqual(errs, [], fn.__name__)
            self.assertEqual(ARCH.main(root), 0)

    def test_rejects_localizer_host_service_leaks(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            (root / "pkg" / "i18n" / "catalog" / "pseudo.blood").write_text(
                "namespace i18n\n"
                "pub layer Localizer.Bad: Localizer needs { std.sys.Fs } {\n"
                "    fn locale() -> Locale { Localizer.locale() }\n"
                "}\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            check_localizer_purity(errs, root)
            self.assertTrue(any("std.sys.Fs" in e and "Localizer.Bad" in e for e in errs), errs)

            bad_src = VALID_LOCALIZER_SRC.replace(
                "fn locale() -> Locale;",
                "fn locale() -> Locale needs { std.sys.Clock };",
                1,
            )
            (root / "pkg" / "i18n" / "catalog" / "localizer.blood").write_text(bad_src, encoding="utf-8")
            errs = []
            check_localizer_purity(errs, root)
            self.assertTrue(any("std.sys.Clock" in e for e in errs), errs)

    def test_localizer_may_use_data_provider_but_data_provider_cannot_use_localizer_or_host(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            (root / "pkg" / "i18n" / "catalog" / "pseudo.blood").write_text(
                "namespace i18n\n"
                "pub layer Localizer.WithData: Localizer needs { Localizer, DataProvider } {\n"
                "    fn locale() -> Locale { Localizer.locale() }\n"
                "}\n",
                encoding="utf-8",
            )
            ok_errs: list[str] = []
            check_pure_services(ok_errs, root)
            self.assertEqual(ok_errs, [])

            for leak_svc in ("std.sys.Fs", "std.sys.Net", "Localizer"):
                bad_dp = VALID_DATA_PROVIDER_SRC.replace(
                    "pub layer DataProvider.Blob(provider: BlobProvider): DataProvider {",
                    f"pub layer DataProvider.Blob(provider: BlobProvider): DataProvider needs {{ {leak_svc} }} {{",
                    1,
                )
                (root / "pkg" / "i18n" / "data" / "provider.blood").write_text(bad_dp, encoding="utf-8")
                errs: list[str] = []
                check_data_provider_purity(errs, root)
                self.assertTrue(any(leak_svc in e and "DataProvider.Blob" in e for e in errs), (leak_svc, errs))

            bad_op = VALID_DATA_PROVIDER_SRC.replace(
                "fn cldr_version() -> str;",
                "fn cldr_version() -> str needs { std.sys.Clock };",
                1,
            )
            (root / "pkg" / "i18n" / "data" / "provider.blood").write_text(bad_op, encoding="utf-8")
            errs = []
            check_data_provider_purity(errs, root)
            self.assertTrue(any("std.sys.Clock" in e for e in errs), errs)

    def test_rejects_missing_data_provider_layers_and_unexpected_services(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            (root / "pkg" / "i18n" / "data" / "provider.blood").write_text(
                "namespace i18n\npub service DataProvider { fn cldr_version() -> str; }\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            check_data_provider_purity(errs, root)
            self.assertTrue(any("DataProvider.Baked" in e for e in errs), errs)
            self.assertTrue(any("DataProvider.Blob" in e for e in errs), errs)

            (root / "pkg" / "i18n" / "data" / "provider.blood").write_text(
                VALID_DATA_PROVIDER_SRC
                + "pub service Sneaky { fn x() -> u64; }\n"
                + "pub layer BadHost: std.sys.Fs { fn x() -> u64 { 0u64 } }\n",
                encoding="utf-8",
            )
            errs = []
            check_pure_services(errs, root)
            self.assertTrue(any("unexpected library service `Sneaky`" in e for e in errs), errs)
            self.assertTrue(any("forbidden non-library service `std.sys.Fs`" in e for e in errs), errs)

            # Companion ZonedFunctions & LocalizedHeadersApp positive/negative layer enforcement.
            zoned_p = root / "pkg" / "i18n_time" / "mf2_zoned.blood"
            zoned_orig = zoned_p.read_text(encoding="utf-8")
            zoned_p.write_text("namespace i18n.time\npub layer ZonedFunctions(): i18n.Mf2Functions needs { std.sys.Fs } {}\n", encoding="utf-8")
            errs = []
            check_pure_services(errs, root)
            self.assertTrue(any("std.sys.Fs" in e for e in errs), errs)
            zoned_p.write_text("namespace i18n.time\n", encoding="utf-8")
            errs = []
            check_pure_services(errs, root)
            self.assertTrue(any("ZonedFunctions" in e for e in errs), errs)
            zoned_p.write_text(zoned_orig, encoding="utf-8")

            mw_p = root / "pkg" / "i18n_http" / "middleware.blood"
            mw_orig = mw_p.read_text(encoding="utf-8")
            mw_p.write_text("namespace i18n.http\npub layer LocalizedHeadersApp(): http.App needs { http.App, std.sys.Net } {}\n", encoding="utf-8")
            errs = []
            check_pure_services(errs, root)
            self.assertTrue(any("forbidden service `std.sys.Net`" in e for e in errs), errs)
            mw_p.write_text("namespace i18n.http\npub layer OtherApp(): http.App needs { http.App } {}\n", encoding="utf-8")
            errs = []
            check_pure_services(errs, root)
            self.assertTrue(any("forbidden non-library service `http.App`" in e for e in errs), errs)
            mw_p.write_text(mw_orig, encoding="utf-8")

    def test_tools_dir_excluded_and_core_modules_and_blob_cap_enforced(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            # Stray .blood file under tools/ must NOT be scanned as a library module.
            (root / "tools" / "scratch.blood").write_text(
                "namespace scratch\npub service HostOnly { fn f() needs { std.sys.Fs }; }\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            ARCH.check_library_purity_and_layering(errs, root)
            check_pure_services(errs, root)
            self.assertEqual(errs, [])

            # Core modules (including data/provider.blood) cannot reference Localizer or PseudoMode.
            for leak in (
                "pub fn bad() needs { Localizer } {}",
                "pub fn bad(m: PseudoMode) -> str { pseudolocalize(m, \"hi\") }",
            ):
                (root / "pkg" / "i18n" / "locale" / "locale.blood").write_text(f"namespace i18n\n{leak}\n", encoding="utf-8")
                errs = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any("core-layer violation" in e for e in errs), (leak, errs))
            (root / "pkg" / "i18n" / "locale" / "locale.blood").write_text("namespace i18n\npub fn ok() -> u64 { 1u64 }\n", encoding="utf-8")

            # Missing MAX_DATA_BLOB_BYTES or cldrgen --check in gate.sh must fail.
            i18n_p = root / "pkg" / "i18n" / "i18n.blood"
            i18n_orig = i18n_p.read_text(encoding="utf-8")
            i18n_p.write_text(i18n_orig.replace("MAX_DATA_BLOB_BYTES", "MAX_OTHER"), encoding="utf-8")
            errs = []
            ARCH.check_library_purity_and_layering(errs, root)
            self.assertTrue(any("MAX_DATA_BLOB_BYTES" in e for e in errs), errs)

            gate_p = root / "scripts" / "gate.sh"
            gate_p.write_text(gate_p.read_text(encoding="utf-8").replace("tools/cldrgen/cldrgen.py --check", "true"), encoding="utf-8")
            errs = []
            ARCH.check_benchmarks_and_lint_sync(errs, root)
            self.assertTrue(any("cldrgen.py --check" in e for e in errs), errs)

    def test_requires_data_and_localizer_modules_classified(self) -> None:
        for mod in (
            "catalog/localizer.blood", "catalog/localizer_layers.blood", "catalog/pseudo.blood",
            "catalog/audit_report.blood", "mf2/mf2_functions.blood", "mf2/mf2_lex.blood",
            "mf2/mf2_parse_values.blood", "mf2/mf2_datetime.blood", "mf2/mf2_unit_list.blood", "mf2/mf2_diag.blood",
        ):
            self.assertIn(mod, ARCH.MESSAGE_MODULES)
        for mod in (
            "locale/bidi.blood",
            "data/cldr_plurals.blood", "data/cldr_locale.blood", "data/cldr_currencies.blood",
            "data/cldr_numbers.blood", "data/cldr_dates.blood", "data/cldr_display.blood",
            "data/blob.blood", "data/provider.blood",
        ):
            self.assertIn(mod, ARCH.CORE_MODULES)
        self.assertNotIn("display_names_data.blood", ARCH.CORE_MODULES)
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            orig = ARCH.CORE_MODULES
            try:
                ARCH.CORE_MODULES = orig - {"data/provider.blood"}
                errs: list[str] = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any("pkg/i18n/data/provider.blood: unclassified library module" in e for e in errs), errs)
            finally:
                ARCH.CORE_MODULES = orig

    def test_mf2_functions_purity_layering_and_required_layers(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            mf2_p = root / "pkg" / "i18n" / "mf2" / "mf2_functions.blood"
            # Missing required built-in layers must fail.
            mf2_p.write_text(
                "namespace i18n\npub service Mf2Functions { fn has_function(name: str) -> bool; }\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            check_mf2_functions_purity(errs, root)
            self.assertTrue(any("Mf2Functions.Empty" in e for e in errs), errs)
            self.assertTrue(any("Mf2Functions.Registry" in e for e in errs), errs)

            # Host services & Localizer forbidden inside Mf2Functions, while DataProvider is allowed.
            for leak_svc in ("std.sys.Fs", "std.sys.Net", "Localizer"):
                bad_mf2 = VALID_MF2_FUNCTIONS_SRC.replace(
                    "pub layer Mf2Functions.Empty: Mf2Functions {",
                    f"pub layer Mf2Functions.Empty: Mf2Functions needs {{ {leak_svc} }} {{",
                    1,
                )
                mf2_p.write_text(bad_mf2, encoding="utf-8")
                errs = []
                check_mf2_functions_purity(errs, root)
                self.assertTrue(any(leak_svc in e and "Mf2Functions.Empty" in e for e in errs), (leak_svc, errs))

            ok_mf2 = VALID_MF2_FUNCTIONS_SRC.replace(
                "pub layer Mf2Functions.Empty: Mf2Functions {",
                "pub layer Mf2Functions.Empty: Mf2Functions needs { DataProvider } {",
                1,
            )
            mf2_p.write_text(ok_mf2, encoding="utf-8")
            ok_errs: list[str] = []
            check_pure_services(ok_errs, root)
            self.assertEqual(ok_errs, [])

            # Core modules cannot reference Mf2Functions, FormatResult, TMS metadata, or i18n.gen.
            for leak in (
                "pub fn bad() needs { Mf2Functions } {}",
                "pub fn bad() -> Option<FormatResult> { .None }",
                "pub fn bad() -> Option<PlaceholderType> { .None }",
                "pub fn bad() { let _ = i18n.gen.CodegenOptions.default() }",
            ):
                (root / "pkg" / "i18n" / "locale" / "locale.blood").write_text(f"namespace i18n\n{leak}\n", encoding="utf-8")
                errs = []
                ARCH.check_library_purity_and_layering(errs, root)
                self.assertTrue(any("core-layer violation" in e for e in errs), (leak, errs))

    def test_gen_modules_namespace_purity_and_gate_codegen_check(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = _make_pure_services_repo(Path(td))
            gen_dir = root / "pkg" / "i18n" / "gen"
            gen_dir.mkdir()
            (gen_dir / "model.blood").write_text("namespace i18n.gen\npub const X: u64 = 1u64\n", encoding="utf-8")
            ok_errs: list[str] = []
            ARCH.check_library_purity_and_layering(ok_errs, root)
            self.assertEqual(ok_errs, [])

            # Wrong namespace in gen/ must fail.
            (gen_dir / "model.blood").write_text("namespace i18n\npub const X: u64 = 1u64\n", encoding="utf-8")
            ns_errs: list[str] = []
            ARCH.check_library_purity_and_layering(ns_errs, root)
            self.assertTrue(any("namespace i18n.gen" in e for e in ns_errs), ns_errs)

            # Host capability / FFI inside gen/ must fail.
            (gen_dir / "model.blood").write_text("namespace i18n.gen\npub fn bad() needs { std.sys.Fs } {}\n", encoding="utf-8")
            cap_errs: list[str] = []
            ARCH.check_library_purity_and_layering(cap_errs, root)
            self.assertTrue(any("std.sys.*" in e for e in cap_errs), cap_errs)

            # Missing verify-codegen.sh in gate.sh must fail.
            gate_p = root / "scripts" / "gate.sh"
            gate_p.write_text(gate_p.read_text(encoding="utf-8").replace("./scripts/verify-codegen.sh\n", ""), encoding="utf-8")
            gate_errs: list[str] = []
            ARCH.check_benchmarks_and_lint_sync(gate_errs, root)
            self.assertTrue(any("verify-codegen.sh" in e for e in gate_errs), gate_errs)
