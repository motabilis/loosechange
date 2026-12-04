# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from ceremony_cost import Meeting, load_meetings, report, total_hours_per_week  # noqa: E402


class CeremonyCostTest(unittest.TestCase):
    def test_hours_per_week(self):
        standup = Meeting("Daily stand-up", minutes=15, people=7, per_week=5)
        self.assertAlmostEqual(standup.hours_per_week, 8.75)

    def test_fortnightly_meeting(self):
        planning = Meeting("Sprint planning", minutes=120, people=7, per_week=0.5)
        self.assertAlmostEqual(planning.hours_per_week, 7.0)

    def test_hours_per_year(self):
        standup = Meeting("Daily stand-up", minutes=15, people=7, per_week=5)
        self.assertAlmostEqual(standup.hours_per_year(46), 402.5)

    def test_example_file_total(self):
        data = json.loads((HERE / "meetings.example.json").read_text(encoding="utf-8"))
        meetings = load_meetings(data)
        # 8.75 + 7 + 7 + 4.5 + 3.5
        self.assertAlmostEqual(total_hours_per_week(meetings), 30.75)

    def test_report_orders_by_cost_and_flags_missing_purpose(self):
        data = json.loads((HERE / "meetings.example.json").read_text(encoding="utf-8"))
        text = report(load_meetings(data), weeks=46)
        rows = text.splitlines()
        self.assertTrue(rows[2].startswith("Daily stand-up"))
        self.assertIn("No purpose stated: Backlog refinement", text)

    def test_negative_values_are_rejected(self):
        with self.assertRaises(ValueError):
            load_meetings([{"name": "Bad", "minutes": -5, "people": 3, "per_week": 1}])

    def test_missing_field_is_rejected(self):
        with self.assertRaises(KeyError):
            load_meetings([{"name": "Incomplete", "minutes": 30}])


if __name__ == "__main__":
    unittest.main()
