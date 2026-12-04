# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from change_size import (  # noqa: E402
    DEFAULT_IGNORES,
    over_threshold,
    parse_numstat,
    report,
    summarize,
)

NUMSTAT = "10\t2\tsrc/app.py\n300\t0\tpackage-lock.json\n-\t-\tlogo.png\n5\t5\tdocs/readme.md\n"


class ParseNumstatTest(unittest.TestCase):
    def test_parses_added_and_deleted(self):
        changes = parse_numstat(NUMSTAT)
        self.assertEqual(changes[0].path, "src/app.py")
        self.assertEqual(changes[0].lines, 12)

    def test_binary_files_count_as_zero_lines(self):
        binary = parse_numstat(NUMSTAT)[2]
        self.assertEqual((binary.path, binary.lines), ("logo.png", 0))

    def test_skips_malformed_lines(self):
        self.assertEqual(parse_numstat("not a numstat line\n\n"), [])


class SummarizeTest(unittest.TestCase):
    def test_lock_files_are_not_counted(self):
        summary = summarize(parse_numstat(NUMSTAT), DEFAULT_IGNORES)
        self.assertEqual(summary.lines, 22)
        self.assertEqual(summary.files, 3)
        self.assertEqual([c.path for c in summary.ignored], ["package-lock.json"])

    def test_directory_patterns_match_nested_paths(self):
        changes = parse_numstat("50\t0\tvendor/lib/thing.js\n1\t1\tsrc/a.py\n")
        summary = summarize(changes, DEFAULT_IGNORES)
        self.assertEqual(summary.lines, 2)

    def test_extra_ignore_patterns(self):
        summary = summarize(parse_numstat(NUMSTAT), DEFAULT_IGNORES + ["docs/*"])
        self.assertEqual(summary.lines, 12)


class ThresholdTest(unittest.TestCase):
    def setUp(self):
        self.summary = summarize(parse_numstat(NUMSTAT), DEFAULT_IGNORES)

    def test_under_threshold(self):
        self.assertFalse(over_threshold(self.summary, max_lines=400, max_files=15))
        self.assertNotIn("Could it be split?", report(self.summary, 400, 15))

    def test_over_line_threshold(self):
        self.assertTrue(over_threshold(self.summary, max_lines=20, max_files=15))
        self.assertIn("Could it be split?", report(self.summary, 20, 15))

    def test_over_file_threshold(self):
        self.assertTrue(over_threshold(self.summary, max_lines=400, max_files=2))

    def test_threshold_is_exclusive(self):
        self.assertFalse(over_threshold(self.summary, max_lines=22, max_files=3))


if __name__ == "__main__":
    unittest.main()
