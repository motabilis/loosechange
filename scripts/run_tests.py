#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Run the tests for every code sample under examples/.

Each sample lives in its own directory, so tests are discovered per directory.
Exits 0 when all tests pass, 1 when any fail or when no tests are found.

Usage: python scripts/run_tests.py
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def main() -> int:
    suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    for directory in sorted(p for p in EXAMPLES.rglob("*") if p.is_dir()):
        if any(directory.glob("test_*.py")):
            suite.addTests(loader.discover(str(directory), pattern="test_*.py", top_level_dir=str(directory)))
    if suite.countTestCases() == 0:
        print("No tests found under examples/.", file=sys.stderr)
        return 1
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
