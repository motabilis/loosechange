#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Add up what recurring meetings cost in person-hours.

Reads a JSON list of meetings and prints the person-hours each one takes per
week and per year. The number is half of the question. The other half, whether
the meeting's purpose is worth that much, is for the team to answer.

Usage:
    python ceremony_cost.py meetings.json [--weeks-per-year 46]
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Meeting:
    name: str
    minutes: float
    people: int
    per_week: float
    purpose: str = ""

    @property
    def hours_per_week(self) -> float:
        return self.minutes / 60 * self.people * self.per_week

    def hours_per_year(self, weeks: float) -> float:
        return self.hours_per_week * weeks


def load_meetings(data: list[dict]) -> list[Meeting]:
    """Build meetings from parsed JSON. Raises ValueError on bad values."""
    meetings = []
    for item in data:
        meeting = Meeting(
            name=item["name"],
            minutes=float(item["minutes"]),
            people=int(item["people"]),
            per_week=float(item["per_week"]),
            purpose=item.get("purpose", ""),
        )
        if meeting.minutes < 0 or meeting.people < 0 or meeting.per_week < 0:
            raise ValueError(f"{meeting.name}: values must not be negative")
        meetings.append(meeting)
    return meetings


def total_hours_per_week(meetings: list[Meeting]) -> float:
    return sum(meeting.hours_per_week for meeting in meetings)


def report(meetings: list[Meeting], weeks: float) -> str:
    ordered = sorted(meetings, key=lambda m: m.hours_per_week, reverse=True)
    width = max([len(m.name) for m in ordered] + [len("Meeting")])
    lines = [
        f"{'Meeting':<{width}}  {'h/week':>7}  {'h/year':>7}  Purpose",
        f"{'-' * width}  {'-' * 7}  {'-' * 7}  {'-' * 7}",
    ]
    for meeting in ordered:
        purpose = meeting.purpose or "(none stated)"
        lines.append(
            f"{meeting.name:<{width}}  {meeting.hours_per_week:>7.1f}  "
            f"{meeting.hours_per_year(weeks):>7.0f}  {purpose}"
        )
    total = total_hours_per_week(meetings)
    lines.append(f"{'Total':<{width}}  {total:>7.1f}  {total * weeks:>7.0f}")
    unstated = [m.name for m in ordered if not m.purpose]
    if unstated:
        lines.append("")
        lines.append("No purpose stated: " + ", ".join(unstated))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="path to a JSON list of meetings")
    parser.add_argument("--weeks-per-year", type=float, default=46)
    args = parser.parse_args(argv)

    try:
        with open(args.file, encoding="utf-8") as handle:
            meetings = load_meetings(json.load(handle))
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not load meetings: {error}", file=sys.stderr)
        return 2

    print(report(meetings, args.weeks_per_year))
    return 0


if __name__ == "__main__":
    sys.exit(main())
