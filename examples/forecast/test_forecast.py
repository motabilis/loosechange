# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
import csv
import sys
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from forecast import load, percentile, report  # noqa: E402

TODAY = date(2026, 12, 4)


def example():
    with open(HERE / "needs.example.csv", encoding="utf-8", newline="") as handle:
        return load(csv.DictReader(handle))


class ForecastTest(unittest.TestCase):
    def test_nearest_rank_percentile(self):
        values = [1, 2, 2, 3, 4, 5, 6, 8, 11, 14, 20]
        self.assertEqual(percentile(values, 0.50), 5)   # rank ceil(5.5) = 6
        self.assertEqual(percentile(values, 0.85), 14)  # rank ceil(9.35) = 10
        self.assertEqual(percentile(values, 1.0), 20)
        self.assertEqual(percentile([7], 0.5), 7)

    def test_durations_are_calendar_days(self):
        needs = example()
        self.assertEqual(needs[0].days, 3)
        self.assertEqual(sorted(n.days for n in needs if n.finished),
                         [1, 2, 2, 2, 3, 4, 5, 6, 8, 11, 14])

    def test_report_for_the_example(self):
        self.assertEqual(
            report(example(), TODAY, min_sample=5),
            "Based on 11 needs finished between 2026-09-04 and 2026-11-20:\n"
            "  half took 4 days or fewer\n"
            "  85% took 11 days or fewer\n"
            "  the longest took 14 days\n"
            "A comparable need started on 2026-12-04 has an even chance of being done by "
            "2026-12-08 and an 85% chance by 2026-12-15.\n"
            "This assumes the next need resembles the recent ones. Check that before relying on it.\n"
            'In progress: 2 needs. Oldest: "Finance can export by cost center", started 15 days ago. '
            "That is longer than 85% of finished needs took. Find out why.",
        )

    def test_too_few_finished_needs_gives_no_forecast(self):
        text = report(example()[:3] + example()[-1:], TODAY, min_sample=5)
        self.assertTrue(text.startswith("Only 3 finished needs. That is too few to forecast from"))
        self.assertIn("In progress: 1 need.", text)
        self.assertNotIn("Find out why", text)

    def test_in_progress_within_the_usual_range_is_not_flagged(self):
        text = report(example(), date(2026, 11, 25), min_sample=5)
        self.assertIn("started 6 days ago.", text)
        self.assertNotIn("Find out why", text)

    def test_finished_before_started_is_rejected(self):
        with self.assertRaises(ValueError):
            load([{"need": "Bad", "started": "2026-10-02", "finished": "2026-10-01"}])

    def test_bad_date_is_rejected(self):
        with self.assertRaises(ValueError):
            load([{"need": "Bad", "started": "soon", "finished": ""}])


if __name__ == "__main__":
    unittest.main()
