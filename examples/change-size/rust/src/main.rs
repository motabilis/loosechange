// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen

//! Report the size of a change from a git diff.
//!
//! ```text
//! change-size [--base origin/main] [--head HEAD]
//!             [--max-lines 400] [--max-files 15]
//!             [--ignore PATTERN ...] [--strict] [--numstat FILE]
//! ```
//!
//! Patterns use `*` (any characters, including `/`) and `?` (one character),
//! and are matched against the whole path and against the file name.

use std::fs;
use std::io::{self, Read};
use std::process::{Command, ExitCode};

const DEFAULT_IGNORES: [&str; 7] = [
    "*.lock",
    "package-lock.json",
    "*.min.js",
    "*.snap",
    "*.svg",
    "dist/*",
    "vendor/*",
];

struct FileChange {
    path: String,
    lines: u64,
}

struct Summary {
    counted: Vec<FileChange>,
    ignored: usize,
    lines: u64,
}

struct Options {
    base: String,
    head: String,
    max_lines: u64,
    max_files: usize,
    ignore: Vec<String>,
    strict: bool,
    numstat: Option<String>,
}

fn count(field: &str) -> u64 {
    if !field.is_empty() && field.bytes().all(|b| b.is_ascii_digit()) {
        field.parse().unwrap_or(0)
    } else {
        0
    }
}

/// Parse `git diff --numstat` output. Binary files count as zero lines.
fn parse_numstat(text: &str) -> Vec<FileChange> {
    text.lines()
        .filter_map(|line| {
            let parts: Vec<&str> = line.split('\t').collect();
            match parts.as_slice() {
                [added, deleted, path] => Some(FileChange {
                    path: (*path).to_string(),
                    lines: count(added) + count(deleted),
                }),
                _ => None,
            }
        })
        .collect()
}

/// Match `text` against a pattern where `*` is any run of characters and `?`
/// is exactly one.
fn glob_match(pattern: &str, text: &str) -> bool {
    let pattern: Vec<char> = pattern.chars().collect();
    let text: Vec<char> = text.chars().collect();
    let (mut p, mut t) = (0, 0);
    // Where to resume if the text after the last `*` stops matching.
    let mut star: Option<(usize, usize)> = None;

    while t < text.len() {
        if p < pattern.len() && (pattern[p] == '?' || pattern[p] == text[t]) && pattern[p] != '*' {
            p += 1;
            t += 1;
        } else if p < pattern.len() && pattern[p] == '*' {
            star = Some((p, t));
            p += 1;
        } else if let Some((star_p, star_t)) = star {
            p = star_p + 1;
            t = star_t + 1;
            star = Some((star_p, star_t + 1));
        } else {
            return false;
        }
    }
    pattern[p..].iter().all(|&c| c == '*')
}

fn is_ignored(path: &str, patterns: &[String]) -> bool {
    let name = path.rsplit('/').next().unwrap_or(path);
    patterns
        .iter()
        .any(|pattern| glob_match(pattern, path) || glob_match(pattern, name))
}

fn summarize(changes: Vec<FileChange>, ignore: &[String]) -> Summary {
    let mut summary = Summary {
        counted: Vec::new(),
        ignored: 0,
        lines: 0,
    };
    for change in changes {
        if is_ignored(&change.path, ignore) {
            summary.ignored += 1;
        } else {
            summary.lines += change.lines;
            summary.counted.push(change);
        }
    }
    summary
}

fn over_threshold(summary: &Summary, max_lines: u64, max_files: usize) -> bool {
    summary.lines > max_lines || summary.counted.len() > max_files
}

fn report(summary: &Summary, max_lines: u64, max_files: usize) -> String {
    let mut lines = vec![format!(
        "Change size: {} lines in {} files (tripwire: {} lines, {} files)",
        summary.lines,
        summary.counted.len(),
        max_lines,
        max_files
    )];
    let mut largest: Vec<&FileChange> = summary.counted.iter().collect();
    // sort_by_key is stable, so ties keep their input order.
    largest.sort_by_key(|change| std::cmp::Reverse(change.lines));
    for change in largest.iter().take(5) {
        lines.push(format!("  {:>6}  {}", change.lines, change.path));
    }
    if summary.ignored > 0 {
        lines.push(format!(
            "Not counted: {} generated or lock file(s)",
            summary.ignored
        ));
    }
    if over_threshold(summary, max_lines, max_files) {
        lines.push(
            "This change is larger than the team's tripwire. Could it be split? \
             If not, say why in the description and tell the reviewer where to look."
                .to_string(),
        );
    }
    lines.join("\n")
}

fn parse_args(args: &[String]) -> Result<Options, String> {
    let mut options = Options {
        base: "origin/main".to_string(),
        head: "HEAD".to_string(),
        max_lines: 400,
        max_files: 15,
        ignore: DEFAULT_IGNORES.iter().map(|s| s.to_string()).collect(),
        strict: false,
        numstat: None,
    };
    let mut iter = args.iter();
    while let Some(flag) = iter.next() {
        if flag == "--strict" {
            options.strict = true;
            continue;
        }
        let known = [
            "--base",
            "--head",
            "--max-lines",
            "--max-files",
            "--ignore",
            "--numstat",
        ];
        if !known.contains(&flag.as_str()) {
            return Err(format!("unknown option: {flag}"));
        }
        let value = iter
            .next()
            .ok_or_else(|| format!("{flag} needs a value"))?
            .clone();
        let number = |text: &str| {
            text.parse::<u64>()
                .map_err(|_| format!("{flag} needs a whole number"))
        };
        match flag.as_str() {
            "--base" => options.base = value,
            "--head" => options.head = value,
            "--max-lines" => options.max_lines = number(&value)?,
            "--max-files" => options.max_files = number(&value)? as usize,
            "--ignore" => options.ignore.push(value),
            _ => options.numstat = Some(value),
        }
    }
    Ok(options)
}

fn read_numstat(options: &Options) -> Result<String, String> {
    match options.numstat.as_deref() {
        Some("-") => {
            let mut text = String::new();
            io::stdin()
                .read_to_string(&mut text)
                .map_err(|e| e.to_string())?;
            Ok(text)
        }
        Some(file) => fs::read_to_string(file).map_err(|e| format!("{file}: {e}")),
        None => {
            let range = format!("{}...{}", options.base, options.head);
            let output = Command::new("git")
                .args(["diff", "--numstat", &range])
                .output()
                .map_err(|e| format!("could not run git: {e}"))?;
            if !output.status.success() {
                return Err(String::from_utf8_lossy(&output.stderr).trim().to_string());
            }
            Ok(String::from_utf8_lossy(&output.stdout).into_owned())
        }
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let (options, numstat) = match parse_args(&args).and_then(|options| {
        let numstat = read_numstat(&options)?;
        Ok((options, numstat))
    }) {
        Ok(pair) => pair,
        Err(error) => {
            eprintln!("Could not read the diff: {error}");
            return ExitCode::from(2);
        }
    };

    let summary = summarize(parse_numstat(&numstat), &options.ignore);
    println!("{}", report(&summary, options.max_lines, options.max_files));
    if options.strict && over_threshold(&summary, options.max_lines, options.max_files) {
        ExitCode::from(1)
    } else {
        ExitCode::SUCCESS
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn star_matches_any_run_including_slashes() {
        assert!(glob_match("vendor/*", "vendor/lib/thing.js"));
        assert!(glob_match("*.lock", "yarn.lock"));
        assert!(glob_match("*", ""));
        assert!(!glob_match("*.lock", "yarn.locked"));
    }

    #[test]
    fn question_mark_matches_exactly_one_character() {
        assert!(glob_match("src/?.py", "src/a.py"));
        assert!(!glob_match("src/?.py", "src/ab.py"));
        assert!(!glob_match("src/?.py", "src/.py"));
    }

    #[test]
    fn star_backtracks() {
        assert!(glob_match("a*b*c", "a-b-b-c"));
        assert!(!glob_match("a*b*c", "a-b-b"));
    }

    #[test]
    fn binary_files_count_as_zero_and_malformed_lines_are_skipped() {
        let changes = parse_numstat("10\t2\tsrc/app.py\n-\t-\tlogo.png\nnot a numstat line\n");
        assert_eq!(changes.len(), 2);
        assert_eq!(changes[0].lines, 12);
        assert_eq!(changes[1].lines, 0);
    }
}
