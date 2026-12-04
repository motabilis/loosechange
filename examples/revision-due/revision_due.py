#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""List method revisions that are due to be looked at again.

A team that changes how it works should check whether the change helped.
This reads a log of revisions in the shape of templates/method-revision.md
and lists the ones still open, flagging any whose "Look again on" date has
passed with no decision recorded.

Usage:
    python revision_due.py revisions.md [more.md ...] [--today 2026-12-04] [--strict]

Each entry starts at a **Date:** line. An entry is closed once its
**Decision:** line has text. Exits 0 normally, 1 with --strict when an open
revision is overdue or has no review date, 2 when a file cannot be read.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date

COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
ENTRY_START = re.compile(r"^\*\*Date:\*\*", re.MULTILINE)
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


@dataclass(frozen=True)
class Revision:
    started: str
    change: str
    look_again: date | None
    decision: str

    @property
    def open(self) -> bool:
        return not self.decision


def field(entry: str, label: str) -> str:
    match = re.search(rf"^\*\*{re.escape(label)}:\*\*[ \t]*(.*)$", entry, re.MULTILINE)
    return match.group(1).strip() if match else ""


def parse_date(text: str) -> date | None:
    match = ISO_DATE.search(text)
    if not match:
        return None
    try:
        return date.fromisoformat(match.group(0))
    except ValueError:
        return None


def parse(text: str) -> list[Revision]:
    """Split a log into revisions. Text before the first **Date:** is ignored."""
    text = COMMENT.sub("", text)
    starts = [match.start() for match in ENTRY_START.finditer(text)]
    revisions = []
    for index, start in enumerate(starts):
        end = starts[index + 1] if index + 1 < len(starts) else len(text)
        entry = text[start:end]
        revisions.append(
            Revision(
                started=field(entry, "Date"),
                change=field(entry, "Change"),
                look_again=parse_date(field(entry, "Look again on")),
                decision=field(entry, "Decision"),
            )
        )
    return revisions


def status(revision: Revision, today: date) -> str:
    if revision.look_again is None:
        return "no review date"
    delta = (revision.look_again - today).days
    if delta == 0:
        return "due today"
    plural = "s" if abs(delta) != 1 else ""
    return f"due in {delta} day{plural}" if delta > 0 else f"overdue {-delta} day{plural}"


def needs_attention(revision: Revision, today: date) -> bool:
    return revision.open and (revision.look_again is None or revision.look_again < today)


def report(revisions: list[Revision], today: date) -> str:
    open_revisions = [revision for revision in revisions if revision.open]
    overdue = [r for r in open_revisions if r.look_again is not None and r.look_again < today]
    closed = len(revisions) - len(open_revisions)
    lines = [
        f"Method revisions: {len(open_revisions)} open, {len(overdue)} overdue, "
        f"{closed} closed (as of {today.isoformat()})"
    ]
    # Earliest review date first; entries with no date go last.
    for revision in sorted(open_revisions, key=lambda r: (r.look_again is None, r.look_again or today)):
        when = revision.look_again.isoformat() if revision.look_again else "----------"
        change = revision.change or "(no change stated)"
        if len(change) > 70:
            change = change[:67].rstrip() + "..."
        lines.append(f"  {status(revision, today):<17} {when}  {change}")
    if any(needs_attention(revision, today) for revision in revisions):
        lines.append("Look at each one that is overdue or undated: keep it, adjust it, or drop it.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="+", help="Markdown files holding method revisions")
    parser.add_argument("--today", help="date to measure from, YYYY-MM-DD (default: today)")
    parser.add_argument("--strict", action="store_true", help="exit 1 when a revision needs attention")
    args = parser.parse_args(argv)

    try:
        today = date.fromisoformat(args.today) if args.today else date.today()
        revisions = []
        for name in args.files:
            with open(name, encoding="utf-8") as handle:
                revisions += parse(handle.read())
    except (OSError, ValueError) as error:
        print(f"Could not read the revisions: {error}", file=sys.stderr)
        return 2

    print(report(revisions, today))
    attention = any(needs_attention(revision, today) for revision in revisions)
    return 1 if args.strict and attention else 0


if __name__ == "__main__":
    sys.exit(main())
