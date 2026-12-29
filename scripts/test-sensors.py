#!/usr/bin/env python3
"""Permanent regression test suite for blood-i18n deterministic sensors and git hooks."""

from __future__ import annotations

import ast
from pathlib import Path
import sys
import unittest
import warnings

sys.dont_write_bytecode = True

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import sensor_tests_arch  # noqa: E402
import sensor_tests_ci  # noqa: E402
import sensor_tests_harness  # noqa: E402
import sensor_tests_localizer  # noqa: E402
import sensor_tests_workspace  # noqa: E402

SCRIPT_MAX_LINES = 400


class BytecodeHygieneTests(unittest.TestCase):
    def test_no_pycache_or_pyc_in_scripts(self) -> None:
        self.assertFalse((SCRIPT_DIR / "__pycache__").exists(), "scripts/__pycache__ must not be created")
        self.assertEqual(list(SCRIPT_DIR.rglob("*.pyc")), [], "no *.pyc files allowed under scripts/")

    def test_scripts_ast_hygiene_and_line_budget(self) -> None:
        for path in sorted(SCRIPT_DIR.glob("*.py")):
            src = path.read_text(encoding="utf-8")
            lines = src.splitlines()
            self.assertLessEqual(
                len(lines), SCRIPT_MAX_LINES, f"{path.name}: {len(lines)} lines exceeds {SCRIPT_MAX_LINES}"
            )
            for lineno, line in enumerate(lines, 1):
                self.assertEqual(line, line.rstrip(" \t"), f"{path.name}:{lineno}: trailing whitespace")
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                compile(src, str(path), "exec")
            self.assertEqual(caught, [], f"{path.name}: compile warnings: {caught}")

            tree = ast.parse(src, filename=str(path))
            imported: dict[str, int] = {}
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler):
                    self.assertIsNotNone(node.type, f"{path.name}:{node.lineno}: bare except forbidden")
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        bound = alias.asname or alias.name.split(".")[0]
                        self.assertNotIn(bound, imported, f"{path.name}:{node.lineno}: duplicate import {bound}")
                        imported[bound] = node.lineno
                elif isinstance(node, ast.ImportFrom) and node.module != "__future__":
                    for alias in node.names:
                        bound = alias.asname or alias.name
                        self.assertNotIn(bound, imported, f"{path.name}:{node.lineno}: duplicate import {bound}")
                        imported[bound] = node.lineno
            used = {
                node.id
                for node in ast.walk(tree)
                if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
            }
            unused = sorted(f"{name}:{line}" for name, line in imported.items() if name not in used)
            self.assertEqual(unused, [], f"{path.name}: unused imports: {unused}")


def main() -> int:
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for mod in (sensor_tests_arch, sensor_tests_harness, sensor_tests_ci, sensor_tests_localizer, sensor_tests_workspace):
        suite.addTests(loader.loadTestsFromModule(mod))
    suite.addTests(loader.loadTestsFromTestCase(BytecodeHygieneTests))

    runner = unittest.TextTestRunner(verbosity=1, stream=sys.stdout)
    result = runner.run(suite)
    if not result.wasSuccessful():
        return 1
    print(f"[test-sensors] ok ({result.testsRun} sensor regression tests passed, 0 __pycache__)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
