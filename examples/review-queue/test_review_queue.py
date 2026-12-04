# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from review_queue import analyze, load, main, parse_time, report, reviewer_load  # noqa: E402

NOW = parse_time("2026-12-04T12:00:00Z")
EXAMPLE = str(HERE / "prs.example.json")


class ReviewQueueTest(unittest.TestCase):
    def setUp(self):
        self.pulls = load(json.loads((HERE / "prs.example.json").read_text(encoding="utf-8")))

    def test_drafts_approved_and_changes_requested_are_not_waiting(self):
        waiting, _, _, _ = analyze(self.pulls, limit=5, per_reviewer=3)
        self.assertEqual(sorted(p.number for p in waiting), [41, 44, 45, 46, 47, 48])

    def test_reviewer_load_counts_each_request_and_unassigned(self):
        waiting, _, _, _ = analyze(self.pulls, limit=5, per_reviewer=3)
        self.assertEqual(
            reviewer_load(waiting),
            [("asha", 4), ("ben", 1), ("platform", 1), ("unassigned", 1)],
        )

    def test_report_for_the_example(self):
        self.assertEqual(
            report(self.pulls, NOW, limit=5, per_reviewer=3),
            "Review queue: 6 waiting (limit 5)\n"
            '  oldest: #41 "Show last-run status for exports", open 4 days\n'
            "  by reviewer: asha 4, ben 1, platform 1, unassigned 1\n"
            "  waiting on authors after review: 1\n"
            "Over the per-reviewer limit of 3: asha\n"
            "The queue is over the limit. Stop starting new work and review.",
        )

    def test_queue_at_the_limit_is_not_over(self):
        text = report(self.pulls, NOW, limit=6, per_reviewer=4)
        self.assertNotIn("over the limit", text)
        self.assertNotIn("per-reviewer", text)

    def test_empty_queue(self):
        self.assertEqual(report([], NOW, 5, 3), "Review queue: 0 waiting (limit 5)")

    def test_one_day_is_singular(self):
        pulls = load([{"number": 1, "title": "t", "createdAt": "2026-12-03T11:00:00Z"}])
        self.assertIn("open 1 day", report(pulls, NOW, 5, 3))

    def test_missing_optional_fields_default_to_waiting(self):
        pulls = load([{"number": 1, "title": "t", "createdAt": "2026-12-04T11:00:00Z", "reviewDecision": None}])
        self.assertTrue(pulls[0].waiting_for_review)

    def run_main(self, *args):
        with redirect_stdout(io.StringIO()):
            return main([EXAMPLE, "--now", "2026-12-04T12:00:00Z", *args])

    def test_exit_status(self):
        self.assertEqual(self.run_main(), 0)
        self.assertEqual(self.run_main("--strict"), 1)
        self.assertEqual(self.run_main("--strict", "--limit", "6", "--per-reviewer", "4"), 0)
        # The queue is within its limit but one reviewer is over theirs.
        self.assertEqual(self.run_main("--strict", "--limit", "6"), 1)


if __name__ == "__main__":
    unittest.main()
