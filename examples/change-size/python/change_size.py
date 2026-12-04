#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Report the size of a change from a git diff.

Reads `git diff --numstat` for a revision range and prints how many files and
lines the change touches, leaving out files that match ignore patterns (lock
files, generated code). The threshold is a tripwire that prompts a question,
"could this be split?", and by default it does not fail the build.

Usage:
    python change_size.py [--base origin/main] [--head HEAD]
                          [--max-lines 400] [--max-files 15]
                          [--ignore PATTERN ...] [--strict]
                          [--numstat FILE]

Patterns use `*` (any characters, including `/`) and `?` (one character), and
are matched against the whole path and against the file name.
"""
from __future__ import annotations

import argparse
import fnmatch
import subprocess
import sys
from dataclasses import dataclass

DEFAULT_IGNORES = [
    "*.lock",
    "package-lock.json",
    "*.min.js",
    "*.snap",
    "*.svg",
    "dist/*",
    "vendor/*",
]


@dataclass(frozen=True)
class FileChange:
    path: str
    added: int
    deleted: int

    @property
    def lines(self) -> int:
        return self.added + self.deleted


@dataclass(frozen=True)
class Summary:
    counted: list[FileChange]
    ignored: list[FileChange]

    @property
    def files(self) -> int:
        return len(self.counted)

    @property
    def lines(self) -> int:
        return sum(change.lines for change in self.counted)


def parse_numstat(text: str) -> list[FileChange]:
    """Parse `git diff --numstat` output. Binary files count as zero lines."""
    changes = []
    for line in text.splitlines():
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        added, deleted, path = parts
        changes.append(
            FileChange(
                path=path,
                added=int(added) if added.isdigit() else 0,
                deleted=int(deleted) if deleted.isdigit() else 0,
            )
        )
    return changes


def is_ignored(path: str, patterns: list[str]) -> bool:
    name = path.rsplit("/", 1)[-1]
    return any(
        fnmatch.fnmatchcase(path, pattern) or fnmatch.fnmatchcase(name, pattern)
        for pattern in patterns
    )


def summarize(changes: list[FileChange], ignore: list[str]) -> Summary:
    counted = [c for c in changes if not is_ignored(c.path, ignore)]
    ignored = [c for c in changes if is_ignored(c.path, ignore)]
    return Summary(counted=counted, ignored=ignored)


def over_threshold(summary: Summary, max_lines: int, max_files: int) -> bool:
    return summary.lines > max_lines or summary.files > max_files


def report(summary: Summary, max_lines: int, max_files: int) -> str:
    lines = [
        f"Change size: {summary.lines} lines in {summary.files} files "
        f"(tripwire: {max_lines} lines, {max_files} files)"
    ]
    for change in sorted(summary.counted, key=lambda c: c.lines, reverse=True)[:5]:
        lines.append(f"  {change.lines:>6}  {change.path}")
    if summary.ignored:
        lines.append(f"Not counted: {len(summary.ignored)} generated or lock file(s)")
    if over_threshold(summary, max_lines, max_files):
        lines.append(
            "This change is larger than the team's tripwire. Could it be split? "
            "If not, say why in the description and tell the reviewer where to look."
        )
    return "\n".join(lines)


def git_numstat(base: str, head: str) -> str:
    result = subprocess.run(
        ["git", "diff", "--numstat", f"{base}...{head}"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="origin/main")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--max-lines", type=int, default=400)
    parser.add_argument("--max-files", type=int, default=15)
    parser.add_argument("--ignore", action="append", default=[], metavar="PATTERN")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit 1 when the change is over the tripwire",
    )
    parser.add_argument(
        "--numstat",
        metavar="FILE",
        help="read `git diff --numstat` output from FILE (- for stdin) instead of running git",
    )
    args = parser.parse_args(argv)

    try:
        if args.numstat == "-":
            numstat = sys.stdin.read()
        elif args.numstat:
            with open(args.numstat, encoding="utf-8") as handle:
                numstat = handle.read()
        else:
            numstat = git_numstat(args.base, args.head)
    except (subprocess.CalledProcessError, OSError) as error:
        print(f"Could not read the diff: {error}", file=sys.stderr)
        return 2

    summary = summarize(parse_numstat(numstat), DEFAULT_IGNORES + args.ignore)
    print(report(summary, args.max_lines, args.max_files))
    if args.strict and over_threshold(summary, args.max_lines, args.max_files):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
