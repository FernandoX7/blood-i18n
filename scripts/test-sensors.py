#!/usr/bin/env python3
"""Permanent regression test suite for blood-i18n deterministic sensors and git hooks."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import sensor_tests_arch  # noqa: E402
import sensor_tests_ci  # noqa: E402
import sensor_tests_harness  # noqa: E402


class BytecodeHygieneTests(unittest.TestCase):
    def test_no_pycache_or_pyc_in_scripts(self) -> None:
        self.assertFalse((SCRIPT_DIR / "__pycache__").exists(), "scripts/__pycache__ must not be created")
        self.assertEqual(list(SCRIPT_DIR.rglob("*.pyc")), [], "no *.pyc files allowed under scripts/")


def main() -> int:
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for mod in (sensor_tests_arch, sensor_tests_harness, sensor_tests_ci):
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
