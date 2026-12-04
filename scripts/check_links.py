#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Check that relative links in Markdown files point at files that exist.

Usage: python scripts/check_links.py [root]

External links (http, https, mailto) and pure in-page anchors are skipped.
Exits 0 when every relative link resolves, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_REF = re.compile(r"""(?:src|href)=["']([^"']+)["']""")
FENCE = re.compile(r"^(```|~~~)")
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
EXTERNAL = ("http://", "https://", "mailto:", "#")


def targets(text: str):
    """Yield (line_number, target) for each link outside fenced code blocks."""
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for pattern in (LINK, HTML_REF):
            for match in pattern.finditer(line):
                yield number, match.group(1)


def broken_links(root: Path):
    for path in sorted(root.rglob("*")):
        if path.suffix.lower() not in {".md", ".txt"} or SKIP_DIRS & set(path.parts):
            continue
        if path.suffix.lower() == ".txt" and path.name != "llms.txt":
            continue
        for number, target in targets(path.read_text(encoding="utf-8")):
            if target.startswith(EXTERNAL) or target.startswith("<"):
                continue
            file_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not file_part:
                continue
            if not (path.parent / file_part).exists():
                yield path.relative_to(root), number, target


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    failures = list(broken_links(root))
    for path, number, target in failures:
        print(f"{path.as_posix()}:{number}: broken link: {target}")
    if failures:
        print(f"{len(failures)} broken link(s)")
        return 1
    print("All relative links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
