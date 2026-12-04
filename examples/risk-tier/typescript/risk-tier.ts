#!/usr/bin/env node
// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen
//
// Suggest a default risk tier for a change from the paths it touches.
//
// Runs directly on Node.js 22.18 or later, which strips the type annotations:
//   git diff --name-only origin/main... | node risk-tier.ts --rules rules.json
//   node risk-tier.ts --rules rules.json path/one.py path/two.md
//
// Patterns use `*` (any characters, including `/`) and `?` (one character),
// and are matched against the whole path.

import { readFileSync } from "node:fs";

const TIERS = ["low", "medium", "high"];

type Rule = { pattern: string; tier: string; reason: string };
type Finding = { path: string; tier: string; reason: string };
type RuleSet = { rules: Rule[]; fallback: string };

/** Build rules from parsed JSON. Throws on an unknown tier. */
export function loadRules(data: any): RuleSet {
  const fallback: string = data.default ?? "medium";
  const rules: Rule[] = (data.rules ?? []).map((item: any) => {
    if (typeof item.pattern !== "string" || typeof item.tier !== "string") {
      throw new Error("Each rule needs a pattern and a tier.");
    }
    return { pattern: item.pattern, tier: item.tier, reason: item.reason ?? "" };
  });
  for (const tier of [fallback, ...rules.map((rule) => rule.tier)]) {
    if (!TIERS.includes(tier)) {
      throw new Error(`Unknown tier: '${tier}'. Use one of ${TIERS.join(", ")}.`);
    }
  }
  return { rules, fallback };
}

export function globToRegExp(pattern: string): RegExp {
  let source = "";
  for (const char of pattern) {
    if (char === "*") source += ".*";
    else if (char === "?") source += ".";
    else source += char.replace(/[\\^$.|+()[\]{}]/g, "\\$&");
  }
  return new RegExp(`^${source}$`, "s");
}

/** Return the highest tier among the rules that match this path. */
export function classify(rawPath: string, { rules, fallback }: RuleSet): Finding {
  const path = rawPath.replaceAll("\\", "/");
  let top: Rule | null = null;
  for (const rule of rules) {
    if (!globToRegExp(rule.pattern).test(path)) continue;
    // Strictly greater, so the first rule at the highest tier supplies the reason.
    if (top === null || TIERS.indexOf(rule.tier) > TIERS.indexOf(top.tier)) top = rule;
  }
  if (top === null) return { path, tier: fallback, reason: "no rule matched" };
  return { path, tier: top.tier, reason: top.reason || `matches ${top.pattern}` };
}

export function suggest(paths: string[], ruleSet: RuleSet): { overall: string; findings: Finding[] } {
  const findings = paths
    .filter((path) => path.trim() !== "")
    .map((path) => classify(path, ruleSet));
  let overall = "low";
  for (const finding of findings) {
    if (TIERS.indexOf(finding.tier) > TIERS.indexOf(overall)) overall = finding.tier;
  }
  return { overall, findings };
}

export function report(overall: string, findings: Finding[]): string {
  const out = [`Suggested risk tier: ${overall}`];
  for (const finding of findings) {
    if (finding.tier === overall && overall !== "low") {
      out.push(`  ${finding.tier.padEnd(6)} ${finding.path}  (${finding.reason})`);
    }
  }
  out.push("The owner proposes the tier. A reviewer may raise it.");
  return out.join("\n");
}

function main(argv: string[]): number {
  let rulesFile: string | null = null;
  const paths: string[] = [];
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--rules") rulesFile = argv[++i] ?? null;
    else paths.push(argv[i]);
  }

  let ruleSet: RuleSet;
  try {
    if (rulesFile === null) throw new Error("--rules FILE is required");
    ruleSet = loadRules(JSON.parse(readFileSync(rulesFile, "utf8")));
  } catch (error) {
    console.error(`Could not load rules: ${(error as Error).message}`);
    return 2;
  }

  const input = paths.length > 0 ? paths : readFileSync(0, "utf8").split(/\r?\n/);
  const { overall, findings } = suggest(input, ruleSet);
  console.log(report(overall, findings));
  return 0;
}

process.exitCode = main(process.argv.slice(2));
