# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from risk_tier import classify, load_rules, report, suggest  # noqa: E402


class RiskTierTest(unittest.TestCase):
    def setUp(self):
        data = json.loads((HERE.parent / "rules.example.json").read_text(encoding="utf-8"))
        self.rules, self.default = load_rules(data)

    def test_unmatched_path_gets_default(self):
        finding = classify("src/reports/summary.py", self.rules, self.default)
        self.assertEqual(finding.tier, "medium")

    def test_documentation_is_low(self):
        self.assertEqual(classify("docs/guide.md", self.rules, self.default).tier, "low")

    def test_payments_is_high_with_reason(self):
        finding = classify("src/payments/refund.py", self.rules, self.default)
        self.assertEqual((finding.tier, finding.reason), ("high", "moves money"))

    def test_highest_matching_rule_wins(self):
        # Matches both "*.md" (low) and "src/auth/*" (high).
        finding = classify("src/auth/NOTES.md", self.rules, self.default)
        self.assertEqual(finding.tier, "high")

    def test_windows_separators_are_normalized(self):
        finding = classify("src\\auth\\login.py", self.rules, self.default)
        self.assertEqual(finding.tier, "high")

    def test_overall_is_highest_of_all_paths(self):
        overall, findings = suggest(
            ["docs/guide.md", "src/reports/summary.py", "migrations/0042_add_index.sql"],
            self.rules,
            self.default,
        )
        self.assertEqual(overall, "high")
        self.assertEqual(len(findings), 3)
        self.assertIn("migrations/0042_add_index.sql", report(overall, findings))

    def test_documentation_only_change_is_low(self):
        overall, _ = suggest(["README.md", "docs/a.md"], self.rules, self.default)
        self.assertEqual(overall, "low")

    def test_no_paths_is_low(self):
        self.assertEqual(suggest(["", "  "], self.rules, self.default), ("low", []))

    def test_unknown_tier_is_rejected(self):
        with self.assertRaises(ValueError):
            load_rules({"rules": [{"pattern": "*", "tier": "critical"}]})


if __name__ == "__main__":
    unittest.main()
