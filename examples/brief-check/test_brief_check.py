# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from brief_check import check, parse, report  # noqa: E402

GOOD = (HERE / "brief.example.md").read_text(encoding="utf-8")
TEMPLATE = (HERE.parent.parent / "templates" / "change-brief.md").read_text(encoding="utf-8")


class BriefCheckTest(unittest.TestCase):
    def test_complete_brief_passes(self):
        result = check(GOOD)
        self.assertTrue(result.complete, result.problems)
        self.assertEqual(result.values["Owner"], "A. Rivera")
        self.assertIn("Risk tier: Low.", report(result))

    def test_unfilled_template_reports_every_required_field(self):
        result = check(TEMPLATE)
        self.assertEqual(len(result.problems), 5)
        for label in ("Need", "Change", "Examination", "What would change our mind", "Owner"):
            self.assertTrue(any(p.startswith(f"{label} is missing") for p in result.problems), label)

    def test_first_occurrence_wins_so_the_template_example_is_ignored(self):
        self.assertEqual(parse(TEMPLATE)["Owner"], "")

    def test_html_comments_do_not_count_as_content(self):
        result = check(GOOD.replace("Unit tests for the status query.", "<!-- how? -->").replace(
            "Manual check against last night's runs. Ask two support staff on Friday whether they used it.", ""))
        self.assertEqual(result.problems, [
            "Examination is missing: how will behavior, architectural fit, and usefulness be checked?"
        ])

    def test_placeholder_counts_as_missing(self):
        result = check(GOOD.replace("**Owner:** A. Rivera", "**Owner:** TBD"))
        self.assertEqual(result.problems, ["Owner is missing: which one person answers for this change?"])

    def test_owner_to_be_named_counts_as_missing(self):
        result = check(GOOD.replace("**Owner:** A. Rivera", "**Owner:** to be named"))
        self.assertEqual(result.problems, ["Owner is missing: which one person answers for this change?"])

    def test_two_owners_are_rejected(self):
        result = check(GOOD.replace("A. Rivera", "A. Rivera and B. Chen"))
        self.assertIn("more than one person", result.problems[0])

    def test_group_owner_is_rejected(self):
        result = check(GOOD.replace("A. Rivera", "The platform team"))
        self.assertIn("names a group", result.problems[0])

    def test_handle_is_one_owner(self):
        self.assertTrue(check(GOOD.replace("A. Rivera", "@arivera")).complete)

    def test_unknown_risk_tier_is_rejected(self):
        result = check(GOOD.replace("**Risk tier:** Low.", "**Risk tier:** Trivial."))
        self.assertEqual(result.problems, ["Risk tier should start with low, medium, or high."])

    def test_risk_tier_and_ai_involvement_are_optional(self):
        text = "\n".join(
            line for line in GOOD.splitlines()
            if not line.startswith(("**Risk tier", "**AI involvement"))
        )
        self.assertTrue(check(text).complete)

    def test_heading_form_is_recognized(self):
        text = (
            "## Need\nSupport cannot see which export failed.\n\n"
            "## Change\nShow last-run status.\n\n"
            "## Examination\nUnit tests and a manual check.\n\n"
            "## What would change our mind\nSupport still opens the logs.\n\n"
            "## Owner\nA. Rivera\n"
        )
        result = check(text)
        self.assertTrue(result.complete, result.problems)
        self.assertEqual(result.values["Change"], "Show last-run status.")

    def test_the_worked_loop_briefs_are_complete(self):
        briefs = sorted((HERE.parent / "worked-loop").glob("*-change-brief.md"))
        self.assertEqual(len(briefs), 2)
        for brief in briefs:
            result = check(brief.read_text(encoding="utf-8"))
            self.assertTrue(result.complete, f"{brief.name}: {result.problems}")

    def test_problem_report_counts_and_lists(self):
        text = report(check("**Need:** Something real.\n"))
        self.assertTrue(text.startswith("Change brief: 4 problems"))


if __name__ == "__main__":
    unittest.main()
