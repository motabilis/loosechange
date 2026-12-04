#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Suggest a default risk tier for a change from the paths it touches.

Rules map glob patterns to a tier: low, medium, or high. The suggested tier is
the highest tier matched by any changed path. A path that matches no rule gets
the default tier. The result is a starting point: the owner proposes the tier
and a reviewer may raise it.

Usage:
    git diff --name-only origin/main... | python risk_tier.py --rules rules.json
    python risk_tier.py --rules rules.json path/one.py path/two.md

Patterns use `*` (any characters, including `/`) and `?` (one character), and
are matched against the whole path.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import sys
from dataclasses import dataclass

TIERS = ("low", "medium", "high")


@dataclass(frozen=True)
class Rule:
    pattern: str
    tier: str
    reason: str = ""


@dataclass(frozen=True)
class Finding:
    path: str
    tier: str
    reason: str


def load_rules(data: dict) -> tuple[list[Rule], str]:
    """Build rules from parsed JSON. Raises ValueError on an unknown tier."""
    default = data.get("default", "medium")
    rules = [
        Rule(item["pattern"], item["tier"], item.get("reason", ""))
        for item in data.get("rules", [])
    ]
    for tier in [default] + [rule.tier for rule in rules]:
        if tier not in TIERS:
            raise ValueError(f"Unknown tier: {tier!r}. Use one of {', '.join(TIERS)}.")
    return rules, default


def classify(path: str, rules: list[Rule], default: str) -> Finding:
    """Return the highest tier among the rules that match this path."""
    path = path.replace("\\", "/")
    matches = [rule for rule in rules if fnmatch.fnmatchcase(path, rule.pattern)]
    if not matches:
        return Finding(path, default, "no rule matched")
    top = max(matches, key=lambda rule: TIERS.index(rule.tier))
    return Finding(path, top.tier, top.reason or f"matches {top.pattern}")


def suggest(paths: list[str], rules: list[Rule], default: str) -> tuple[str, list[Finding]]:
    """Return the overall tier and the per-path findings."""
    findings = [classify(path, rules, default) for path in paths if path.strip()]
    if not findings:
        return "low", []
    overall = max((f.tier for f in findings), key=TIERS.index)
    return overall, findings


def report(overall: str, findings: list[Finding]) -> str:
    lines = [f"Suggested risk tier: {overall}"]
    for finding in findings:
        if finding.tier == overall and overall != "low":
            lines.append(f"  {finding.tier:<6} {finding.path}  ({finding.reason})")
    lines.append("The owner proposes the tier. A reviewer may raise it.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--rules", required=True, help="path to a JSON rules file")
    parser.add_argument("paths", nargs="*", help="changed paths; read from stdin if omitted")
    args = parser.parse_args(argv)

    try:
        with open(args.rules, encoding="utf-8") as handle:
            rules, default = load_rules(json.load(handle))
    except (OSError, ValueError, KeyError) as error:
        print(f"Could not load rules: {error}", file=sys.stderr)
        return 2

    paths = args.paths or sys.stdin.read().splitlines()
    overall, findings = suggest(paths, rules, default)
    print(report(overall, findings))
    return 0


if __name__ == "__main__":
    sys.exit(main())
