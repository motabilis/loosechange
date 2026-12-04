#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Report how much work is waiting for human review.

Reads open pull requests as JSON and prints how many are waiting for review,
the oldest of them, and how many are requested of each reviewer, against
limits the team has agreed. When the queue is over the limit, the charter's
answer is to stop starting new work and review.

Usage:
    gh pr list --state open --limit 200 \\
        --json number,title,createdAt,isDraft,reviewDecision,reviewRequests \\
        | python review_queue.py - [--limit 5] [--per-reviewer 3] [--strict]
    python review_queue.py prs.json

A pull request is waiting for review when it is not a draft and has neither
been approved nor had changes requested. Exits 0 normally, 1 with --strict
when a limit is exceeded, 2 when the input cannot be read.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone

UNASSIGNED = "unassigned"


@dataclass(frozen=True)
class PullRequest:
    number: int
    title: str
    created: datetime
    draft: bool
    decision: str
    reviewers: tuple[str, ...]

    @property
    def waiting_for_review(self) -> bool:
        return not self.draft and self.decision in ("", "REVIEW_REQUIRED")

    @property
    def waiting_on_author(self) -> bool:
        return not self.draft and self.decision == "CHANGES_REQUESTED"

    def age_days(self, now: datetime) -> int:
        return max((now - self.created).days, 0)


def parse_time(text: str) -> datetime:
    moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def load(data: list[dict]) -> list[PullRequest]:
    """Build pull requests from `gh pr list --json` output."""
    pulls = []
    for item in data:
        requests = item.get("reviewRequests") or []
        reviewers = tuple(
            request.get("login") or request.get("slug") or request.get("name") or UNASSIGNED
            for request in requests
        )
        pulls.append(
            PullRequest(
                number=int(item["number"]),
                title=str(item.get("title", "")),
                created=parse_time(item["createdAt"]),
                draft=bool(item.get("isDraft", False)),
                decision=item.get("reviewDecision") or "",
                reviewers=reviewers,
            )
        )
    return pulls


def reviewer_load(waiting: list[PullRequest]) -> list[tuple[str, int]]:
    """Count waiting pull requests per requested reviewer, busiest first."""
    counts: Counter[str] = Counter()
    for pull in waiting:
        for reviewer in pull.reviewers or (UNASSIGNED,):
            counts[reviewer] += 1
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))


def days(count: int) -> str:
    return f"{count} day{'s' if count != 1 else ''}"


def analyze(pulls: list[PullRequest], limit: int, per_reviewer: int):
    waiting = [pull for pull in pulls if pull.waiting_for_review]
    load_by_reviewer = reviewer_load(waiting)
    overloaded = [name for name, count in load_by_reviewer if count > per_reviewer and name != UNASSIGNED]
    return waiting, load_by_reviewer, overloaded, len(waiting) > limit


def report(pulls: list[PullRequest], now: datetime, limit: int, per_reviewer: int) -> str:
    waiting, load_by_reviewer, overloaded, over = analyze(pulls, limit, per_reviewer)
    lines = [f"Review queue: {len(waiting)} waiting (limit {limit})"]
    if waiting:
        oldest = min(waiting, key=lambda pull: pull.created)
        lines.append(f'  oldest: #{oldest.number} "{oldest.title}", open {days(oldest.age_days(now))}')
        lines.append("  by reviewer: " + ", ".join(f"{name} {count}" for name, count in load_by_reviewer))
    authors = sum(1 for pull in pulls if pull.waiting_on_author)
    if authors:
        lines.append(f"  waiting on authors after review: {authors}")
    if overloaded:
        lines.append(f"Over the per-reviewer limit of {per_reviewer}: {', '.join(overloaded)}")
    if over:
        lines.append("The queue is over the limit. Stop starting new work and review.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="JSON from `gh pr list --json ...`, or - for stdin")
    parser.add_argument("--limit", type=int, default=5, help="most changes the team lets wait for review")
    parser.add_argument("--per-reviewer", type=int, default=3, help="most changes waiting on one reviewer")
    parser.add_argument("--now", help="ISO 8601 time to measure ages from (default: now)")
    parser.add_argument("--strict", action="store_true", help="exit 1 when a limit is exceeded")
    args = parser.parse_args(argv)

    try:
        if args.file == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.file, encoding="utf-8") as handle:
                data = json.load(handle)
        pulls = load(data)
        now = parse_time(args.now) if args.now else datetime.now(timezone.utc)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Could not read the pull requests: {error}", file=sys.stderr)
        return 2

    print(report(pulls, now, args.limit, args.per_reviewer))
    _, _, overloaded, over = analyze(pulls, args.limit, args.per_reviewer)
    return 1 if args.strict and (over or overloaded) else 0


if __name__ == "__main__":
    sys.exit(main())
