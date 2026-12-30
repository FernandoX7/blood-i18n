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
TOOL_MAX_LINES = 500
REPO_ROOT = SCRIPT_DIR.parent


class BytecodeHygieneTests(unittest.TestCase):
    def _audit_py_tree(self, paths: list[Path], max_lines: int, require_dwb: bool) -> None:
        for path in paths:
            rel = path.relative_to(REPO_ROOT).as_posix()
            src = path.read_text(encoding="utf-8")
            lines = src.splitlines()
            self.assertLessEqual(len(lines), max_lines, f"{rel}: {len(lines)} lines exceeds {max_lines}")
            if require_dwb:
                self.assertIn("dont_write_bytecode", src, f"{rel}: missing `sys.dont_write_bytecode = True`")
            for lineno, line in enumerate(lines, 1):
                self.assertEqual(line, line.rstrip(" \t"), f"{rel}:{lineno}: trailing whitespace")
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                compile(src, str(path), "exec")
            self.assertEqual(caught, [], f"{rel}: compile warnings: {caught}")

            tree = ast.parse(src, filename=str(path))
            imported: dict[str, int] = {}
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler):
                    self.assertIsNotNone(node.type, f"{rel}:{node.lineno}: bare except forbidden")
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        bound = alias.asname or alias.name.split(".")[0]
                        self.assertNotIn(bound, imported, f"{rel}:{node.lineno}: duplicate import {bound}")
                        imported[bound] = node.lineno
                elif isinstance(node, ast.ImportFrom) and node.module != "__future__":
                    for alias in node.names:
                        bound = alias.asname or alias.name
                        self.assertNotIn(bound, imported, f"{rel}:{node.lineno}: duplicate import {bound}")
                        imported[bound] = node.lineno
            used = {
                node.id
                for node in ast.walk(tree)
                if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
            }
            unused = sorted(f"{name}:{line}" for name, line in imported.items() if name not in used)
            self.assertEqual(unused, [], f"{rel}: unused imports: {unused}")

    def test_no_pycache_or_pyc_in_scripts_and_tools(self) -> None:
        for base in (SCRIPT_DIR, REPO_ROOT / "tools"):
            if base.is_dir():
                self.assertEqual(list(base.rglob("__pycache__")), [], f"__pycache__ forbidden under {base.name}/")
                self.assertEqual(list(base.rglob("*.pyc")), [], f"*.pyc forbidden under {base.name}/")

    def test_scripts_and_tools_ast_hygiene_and_line_budget(self) -> None:
        self._audit_py_tree(sorted(SCRIPT_DIR.glob("*.py")), SCRIPT_MAX_LINES, require_dwb=False)
        tools_dir = REPO_ROOT / "tools"
        if tools_dir.is_dir():
            self._audit_py_tree(sorted(tools_dir.rglob("*.py")), TOOL_MAX_LINES, require_dwb=True)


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
