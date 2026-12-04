#!/usr/bin/env node
// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen
//
// Report the size of a change from a git diff.
//
// Runs directly on Node.js 22.18 or later, which strips the type annotations:
//   node change-size.ts [--base origin/main] [--head HEAD]
//                       [--max-lines 400] [--max-files 15]
//                       [--ignore PATTERN ...] [--strict] [--numstat FILE]
//
// Patterns use `*` (any characters, including `/`) and `?` (one character),
// and are matched against the whole path and against the file name.

import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

const DEFAULT_IGNORES = [
  "*.lock",
  "package-lock.json",
  "*.min.js",
  "*.snap",
  "*.svg",
  "dist/*",
  "vendor/*",
];

type FileChange = { path: string; lines: number };
type Summary = { counted: FileChange[]; ignored: FileChange[]; lines: number };

type Options = {
  base: string;
  head: string;
  maxLines: number;
  maxFiles: number;
  ignore: string[];
  strict: boolean;
  numstat: string | null;
};

/** Parse `git diff --numstat` output. Binary files count as zero lines. */
export function parseNumstat(text: string): FileChange[] {
  const changes: FileChange[] = [];
  for (const line of text.split(/\r?\n/)) {
    const parts = line.split("\t");
    if (parts.length !== 3) continue;
    const [added, deleted, path] = parts;
    const count = (field: string) => (/^\d+$/.test(field) ? Number(field) : 0);
    changes.push({ path, lines: count(added) + count(deleted) });
  }
  return changes;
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

export function isIgnored(path: string, patterns: string[]): boolean {
  const name = path.slice(path.lastIndexOf("/") + 1);
  return patterns.some((pattern) => {
    const regex = globToRegExp(pattern);
    return regex.test(path) || regex.test(name);
  });
}

export function summarize(changes: FileChange[], ignore: string[]): Summary {
  const counted = changes.filter((change) => !isIgnored(change.path, ignore));
  const ignored = changes.filter((change) => isIgnored(change.path, ignore));
  const lines = counted.reduce((total, change) => total + change.lines, 0);
  return { counted, ignored, lines };
}

export function overThreshold(summary: Summary, maxLines: number, maxFiles: number): boolean {
  return summary.lines > maxLines || summary.counted.length > maxFiles;
}

export function report(summary: Summary, maxLines: number, maxFiles: number): string {
  const out = [
    `Change size: ${summary.lines} lines in ${summary.counted.length} files ` +
      `(tripwire: ${maxLines} lines, ${maxFiles} files)`,
  ];
  // Array.prototype.sort is stable, so ties keep their input order.
  const largest = [...summary.counted].sort((a, b) => b.lines - a.lines).slice(0, 5);
  for (const change of largest) {
    out.push(`  ${String(change.lines).padStart(6)}  ${change.path}`);
  }
  if (summary.ignored.length > 0) {
    out.push(`Not counted: ${summary.ignored.length} generated or lock file(s)`);
  }
  if (overThreshold(summary, maxLines, maxFiles)) {
    out.push(
      "This change is larger than the team's tripwire. Could it be split? " +
        "If not, say why in the description and tell the reviewer where to look.",
    );
  }
  return out.join("\n");
}

function parseArgs(argv: string[]): Options {
  const options: Options = {
    base: "origin/main",
    head: "HEAD",
    maxLines: 400,
    maxFiles: 15,
    ignore: [],
    strict: false,
    numstat: null,
  };
  for (let i = 0; i < argv.length; i++) {
    const flag = argv[i];
    const value = (): string => {
      i += 1;
      if (i >= argv.length) throw new Error(`${flag} needs a value`);
      return argv[i];
    };
    const integer = (): number => {
      const text = value();
      if (!/^\d+$/.test(text)) throw new Error(`${flag} needs a whole number`);
      return Number(text);
    };
    if (flag === "--base") options.base = value();
    else if (flag === "--head") options.head = value();
    else if (flag === "--max-lines") options.maxLines = integer();
    else if (flag === "--max-files") options.maxFiles = integer();
    else if (flag === "--ignore") options.ignore.push(value());
    else if (flag === "--strict") options.strict = true;
    else if (flag === "--numstat") options.numstat = value();
    else throw new Error(`Unknown option: ${flag}`);
  }
  return options;
}

function readNumstat(options: Options): string {
  if (options.numstat === "-") return readFileSync(0, "utf8");
  if (options.numstat !== null) return readFileSync(options.numstat, "utf8");
  return execFileSync("git", ["diff", "--numstat", `${options.base}...${options.head}`], {
    encoding: "utf8",
    stdio: ["ignore", "pipe", "pipe"],
  });
}

function main(argv: string[]): number {
  let options: Options;
  let numstat: string;
  try {
    options = parseArgs(argv);
    numstat = readNumstat(options);
  } catch (error) {
    console.error(`Could not read the diff: ${(error as Error).message}`);
    return 2;
  }
  const summary = summarize(parseNumstat(numstat), [...DEFAULT_IGNORES, ...options.ignore]);
  console.log(report(summary, options.maxLines, options.maxFiles));
  return options.strict && overThreshold(summary, options.maxLines, options.maxFiles) ? 1 : 0;
}

process.exitCode = main(process.argv.slice(2));
