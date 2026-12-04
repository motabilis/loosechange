#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Forecast from how long recent needs took, with the uncertainty showing.

Reads a CSV of needs with the date work started and the date a useful result
was confirmed, and prints the range those needs took. It answers "when might
the next one be done?" from history, without estimating effort.

Usage:
    python forecast.py needs.csv [--today 2026-12-04] [--min-sample 5]

The CSV needs the columns need, started, finished. Dates are YYYY-MM-DD.
Leave finished empty for a need still in progress. Durations are calendar
days. Exits 0 on success, 2 when the file cannot be read.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Need:
    name: str
    started: date
    finished: date | None

    @property
    def days(self) -> int:
        assert self.finished is not None
        return (self.finished - self.started).days


def load(rows) -> list[Need]:
    """Build needs from CSV rows. Raises ValueError on bad dates or order."""
    needs = []
    for row in rows:
        name = (row.get("need") or "").strip()
        started = date.fromisoformat((row.get("started") or "").strip())
        finished_text = (row.get("finished") or "").strip()
        finished = date.fromisoformat(finished_text) if finished_text else None
        if finished is not None and finished < started:
            raise ValueError(f"{name}: finished before it started")
        needs.append(Need(name, started, finished))
    return needs


def percentile(sorted_values: list[int], fraction: float) -> int:
    """Nearest-rank percentile: the smallest value with at least that share at or below it."""
    rank = max(math.ceil(fraction * len(sorted_values)), 1)
    return sorted_values[rank - 1]


def days(count: int) -> str:
    return f"{count} day{'s' if count != 1 else ''}"


def report(needs: list[Need], today: date, min_sample: int) -> str:
    finished = [need for need in needs if need.finished is not None]
    in_progress = [need for need in needs if need.finished is None]
    lines = []
    p85 = None

    if len(finished) < min_sample:
        lines.append(
            f"Only {len(finished)} finished need{'s' if len(finished) != 1 else ''}. "
            f"That is too few to forecast from; this needs at least {min_sample}."
        )
    else:
        durations = sorted(need.days for need in finished)
        p50 = percentile(durations, 0.50)
        p85 = percentile(durations, 0.85)
        first = min(need.finished for need in finished)
        last = max(need.finished for need in finished)
        lines += [
            f"Based on {len(finished)} needs finished between {first} and {last}:",
            f"  half took {days(p50)} or fewer",
            f"  85% took {days(p85)} or fewer",
            f"  the longest took {days(durations[-1])}",
            f"A comparable need started on {today} has an even chance of being done by "
            f"{today + timedelta(days=p50)} and an 85% chance by {today + timedelta(days=p85)}.",
            "This assumes the next need resembles the recent ones. Check that before relying on it.",
        ]

    if in_progress:
        oldest = min(in_progress, key=lambda need: need.started)
        age = (today - oldest.started).days
        count = len(in_progress)
        line = (
            f"In progress: {count} need{'s' if count != 1 else ''}. "
            f'Oldest: "{oldest.name}", started {days(age)} ago.'
        )
        if p85 is not None and age > p85:
            line += " That is longer than 85% of finished needs took. Find out why."
        lines.append(line)
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="CSV with the columns need, started, finished")
    parser.add_argument("--today", help="date to forecast from, YYYY-MM-DD (default: today)")
    parser.add_argument("--min-sample", type=int, default=5, help="fewest finished needs to forecast from")
    args = parser.parse_args(argv)

    try:
        today = date.fromisoformat(args.today) if args.today else date.today()
        with open(args.file, encoding="utf-8", newline="") as handle:
            needs = load(csv.DictReader(handle))
    except (OSError, ValueError) as error:
        print(f"Could not read the needs: {error}", file=sys.stderr)
        return 2

    print(report(needs, today, args.min_sample))
    return 0


if __name__ == "__main__":
    sys.exit(main())
