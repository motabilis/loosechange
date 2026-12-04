# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import io
import sys
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from revision_due import main, parse, report, status  # noqa: E402

TODAY = date(2026, 12, 4)
EXAMPLE = HERE / "revisions.example.md"
TEMPLATE = HERE.parent.parent / "templates" / "method-revision.md"


class RevisionDueTest(unittest.TestCase):
    def setUp(self):
        self.revisions = parse(EXAMPLE.read_text(encoding="utf-8"))

    def test_entries_are_split_at_date_lines(self):
        self.assertEqual([r.started for r in self.revisions],
                         ["2026-10-12", "2026-11-09", "2026-11-25", "2026-12-01"])

    def test_decision_text_closes_an_entry(self):
        self.assertEqual([r.open for r in self.revisions], [False, True, True, True])

    def test_comment_placeholder_is_not_a_decision(self):
        self.assertTrue(self.revisions[2].open)

    def test_status_wording(self):
        self.assertEqual(status(self.revisions[1], TODAY), "overdue 11 days")
        self.assertEqual(status(self.revisions[2], TODAY), "due in 5 days")
        self.assertEqual(status(self.revisions[3], TODAY), "no review date")
        self.assertEqual(status(self.revisions[2], date(2026, 12, 9)), "due today")
        self.assertEqual(status(self.revisions[2], date(2026, 12, 8)), "due in 1 day")
        self.assertEqual(status(self.revisions[2], date(2026, 12, 10)), "overdue 1 day")

    def test_report_for_the_example(self):
        self.assertEqual(
            report(self.revisions, TODAY),
            "Method revisions: 3 open, 1 overdue, 1 closed (as of 2026-12-04)\n"
            "  overdue 11 days   2026-11-23  Reviews take priority over new work each morning.\n"
            "  due in 5 days     2026-12-09  Add one line to the agent instructions pointing at the existing dat...\n"
            "  no review date    ----------  Post the review queue count in the team channel every morning.\n"
            "Look at each one that is overdue or undated: keep it, adjust it, or drop it.",
        )

    def test_nothing_needing_attention_has_no_closing_line(self):
        text = report(self.revisions[:1] + self.revisions[2:3], TODAY)
        self.assertNotIn("Look at each one", text)

    def test_unfilled_template_is_one_open_undated_entry(self):
        revisions = parse(TEMPLATE.read_text(encoding="utf-8"))
        self.assertEqual(len(revisions), 1)
        self.assertTrue(revisions[0].open)
        self.assertIsNone(revisions[0].look_again)

    def test_empty_log(self):
        self.assertEqual(report([], TODAY), "Method revisions: 0 open, 0 overdue, 0 closed (as of 2026-12-04)")

    def run_main(self, *args):
        with redirect_stdout(io.StringIO()):
            return main([str(EXAMPLE), *args])

    def test_exit_status(self):
        self.assertEqual(self.run_main("--today", "2026-12-04"), 0)
        self.assertEqual(self.run_main("--today", "2026-12-04", "--strict"), 1)


if __name__ == "__main__":
    unittest.main()
