#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Check that a change brief says what the charter asks a change to say.

Reads a pull request description (or any text in the shape of
templates/change-brief.md) and reports which parts are missing: the need, the
change, how the result will be examined, what would change the team's mind,
and exactly one named owner.

Usage:
    python brief_check.py brief.md
    gh pr view --json body --jq .body | python brief_check.py -

A field is recognized as bold text (**Need:**) or as a heading (## Need).
Exits 0 when the brief is complete, 1 when it has problems, 2 when the input
cannot be read.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass

# (label, required, question to ask when it is missing)
FIELDS = [
    ("Need", True, "who has what problem?"),
    ("Change", True, "what is the smallest change worth examining?"),
    ("Examination", True, "how will behavior, architectural fit, and usefulness be checked?"),
    ("Risk tier", False, ""),
    ("What would change our mind", True, "what result would make you change direction, pause, or stop?"),
    ("Owner", True, "which one person answers for this change?"),
    ("AI involvement", False, ""),
]
TIERS = ("low", "medium", "high")
PLACEHOLDERS = {"", "tbd", "todo", "to be named", "n/a", "na", "none", "-", "?", "..."}

COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
HEADING = re.compile(r"^#{1,6}\s", re.MULTILINE)
SEVERAL = re.compile(r",|&|/|\+|\band\b", re.IGNORECASE)
GROUP = re.compile(r"\b(team|everyone|everybody|all of us|squad|group|we)\b", re.IGNORECASE)


@dataclass(frozen=True)
class Result:
    values: dict[str, str]
    problems: list[str]

    @property
    def complete(self) -> bool:
        return not self.problems


def label_pattern(label: str) -> re.Pattern[str]:
    name = re.escape(label)
    return re.compile(
        rf"^[ \t]*(?:\*\*{name}:?\*\*:?|#{{1,6}}[ \t]*{name}:?[ \t]*$)",
        re.IGNORECASE | re.MULTILINE,
    )


def parse(text: str) -> dict[str, str]:
    """Return the text of each field found, keyed by label.

    A field runs from its label to the next label or heading. Only the first
    occurrence of a label counts, so an example further down is ignored.
    """
    text = COMMENT.sub("", text)
    starts: list[tuple[int, int, str]] = []
    for label, _, _ in FIELDS:
        match = label_pattern(label).search(text)
        if match:
            starts.append((match.start(), match.end(), label))
    boundaries = sorted(
        {start for start, _, _ in starts}
        | {match.start() for match in HEADING.finditer(text)}
        | {match.start() for label, _, _ in FIELDS for match in label_pattern(label).finditer(text)}
        | {len(text)}
    )
    values = {}
    for start, end, label in starts:
        stop = next(boundary for boundary in boundaries if boundary > start)
        values[label] = " ".join(text[end:stop].split())
    return values


def check(text: str) -> Result:
    values = parse(text)
    problems = []
    for label, required, question in FIELDS:
        value = values.get(label, "")
        if required and value.lower().strip(".") in PLACEHOLDERS:
            problems.append(f"{label} is missing: {question}")

    owner = values.get("Owner", "")
    if owner.lower().strip(".") not in PLACEHOLDERS:
        if GROUP.search(owner):
            problems.append("Owner names a group. Name the one person who answers for this change.")
        elif SEVERAL.search(owner):
            problems.append("Owner names more than one person. Name the one who answers for this change.")

    tier = values.get("Risk tier", "")
    if tier and re.split(r"[^a-z]", tier.lower(), maxsplit=1)[0] not in TIERS:
        problems.append("Risk tier should start with low, medium, or high.")

    return Result(values=values, problems=problems)


def report(result: Result) -> str:
    if result.complete:
        lines = ["Change brief: complete", f"  Owner: {result.values['Owner']}"]
        if result.values.get("Risk tier"):
            lines.append(f"  Risk tier: {result.values['Risk tier']}")
        return "\n".join(lines)
    count = len(result.problems)
    lines = [f"Change brief: {count} problem{'s' if count != 1 else ''}"]
    lines += [f"  {problem}" for problem in result.problems]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1 or (args and args[0] in ("-h", "--help")):
        print(__doc__)
        return 0 if args and args[0] in ("-h", "--help") else 2
    try:
        if not args or args[0] == "-":
            text = sys.stdin.read()
        else:
            with open(args[0], encoding="utf-8") as handle:
                text = handle.read()
    except OSError as error:
        print(f"Could not read the brief: {error}", file=sys.stderr)
        return 2

    result = check(text)
    print(report(result))
    return 0 if result.complete else 1


if __name__ == "__main__":
    sys.exit(main())
