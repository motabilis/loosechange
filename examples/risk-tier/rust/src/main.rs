// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen

//! Suggest a default risk tier for a change from the paths it touches.
//!
//! ```text
//! git diff --name-only origin/main... | risk-tier --rules rules.json
//! risk-tier --rules rules.json path/one.py path/two.md
//! ```
//!
//! Patterns use `*` (any characters, including `/`) and `?` (one character),
//! and are matched against the whole path.

use std::fs;
use std::io::{self, Read};
use std::process::ExitCode;

use serde_json::Value;

const TIERS: [&str; 3] = ["low", "medium", "high"];

struct Rule {
    pattern: String,
    tier: String,
    reason: String,
}

struct Finding {
    path: String,
    tier: String,
    reason: String,
}

struct RuleSet {
    rules: Vec<Rule>,
    fallback: String,
}

fn rank(tier: &str) -> Option<usize> {
    TIERS.iter().position(|name| *name == tier)
}

/// Build rules from JSON text. Returns an error on an unknown tier.
fn load_rules(json: &str) -> Result<RuleSet, String> {
    let data: Value = serde_json::from_str(json).map_err(|e| e.to_string())?;

    let fallback = match data.get("default") {
        None | Some(Value::Null) => "medium".to_string(),
        Some(Value::String(tier)) => tier.clone(),
        Some(_) => return Err("default must be a string".to_string()),
    };

    let mut rules = Vec::new();
    if let Some(items) = data.get("rules").and_then(Value::as_array) {
        for item in items {
            let text = |key: &str| item.get(key).and_then(Value::as_str).map(str::to_string);
            let (Some(pattern), Some(tier)) = (text("pattern"), text("tier")) else {
                return Err("each rule needs a pattern and a tier".to_string());
            };
            rules.push(Rule {
                pattern,
                tier,
                reason: text("reason").unwrap_or_default(),
            });
        }
    }

    for tier in std::iter::once(&fallback).chain(rules.iter().map(|rule| &rule.tier)) {
        if rank(tier).is_none() {
            return Err(format!(
                "Unknown tier: '{tier}'. Use one of {}.",
                TIERS.join(", ")
            ));
        }
    }
    Ok(RuleSet { rules, fallback })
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

/// Return the highest tier among the rules that match this path.
fn classify(raw_path: &str, rule_set: &RuleSet) -> Finding {
    let path = raw_path.replace('\\', "/");
    let mut top: Option<&Rule> = None;
    for rule in &rule_set.rules {
        if !glob_match(&rule.pattern, &path) {
            continue;
        }
        // Strictly greater, so the first rule at the highest tier supplies the reason.
        if top.map_or(true, |best| rank(&rule.tier) > rank(&best.tier)) {
            top = Some(rule);
        }
    }
    match top {
        None => Finding {
            path,
            tier: rule_set.fallback.clone(),
            reason: "no rule matched".to_string(),
        },
        Some(rule) => Finding {
            path,
            tier: rule.tier.clone(),
            reason: if rule.reason.is_empty() {
                format!("matches {}", rule.pattern)
            } else {
                rule.reason.clone()
            },
        },
    }
}

fn suggest(paths: &[String], rule_set: &RuleSet) -> (String, Vec<Finding>) {
    let findings: Vec<Finding> = paths
        .iter()
        .filter(|path| !path.trim().is_empty())
        .map(|path| classify(path, rule_set))
        .collect();
    let overall = findings
        .iter()
        .map(|finding| finding.tier.as_str())
        .max_by_key(|tier| rank(tier))
        .unwrap_or("low")
        .to_string();
    (overall, findings)
}

fn report(overall: &str, findings: &[Finding]) -> String {
    let mut lines = vec![format!("Suggested risk tier: {overall}")];
    if overall != "low" {
        for finding in findings.iter().filter(|finding| finding.tier == overall) {
            lines.push(format!(
                "  {:<6} {}  ({})",
                finding.tier, finding.path, finding.reason
            ));
        }
    }
    lines.push("The owner proposes the tier. A reviewer may raise it.".to_string());
    lines.join("\n")
}

fn main() -> ExitCode {
    let mut rules_file: Option<String> = None;
    let mut paths: Vec<String> = Vec::new();
    let mut args = std::env::args().skip(1);
    while let Some(arg) = args.next() {
        if arg == "--rules" {
            rules_file = args.next();
        } else {
            paths.push(arg);
        }
    }

    let rule_set = rules_file
        .ok_or_else(|| "--rules FILE is required".to_string())
        .and_then(|file| fs::read_to_string(&file).map_err(|e| format!("{file}: {e}")))
        .and_then(|json| load_rules(&json));
    let rule_set = match rule_set {
        Ok(rule_set) => rule_set,
        Err(error) => {
            eprintln!("Could not load rules: {error}");
            return ExitCode::from(2);
        }
    };

    if paths.is_empty() {
        let mut input = String::new();
        if let Err(error) = io::stdin().read_to_string(&mut input) {
            eprintln!("Could not read paths: {error}");
            return ExitCode::from(2);
        }
        paths = input.lines().map(str::to_string).collect();
    }

    let (overall, findings) = suggest(&paths, &rule_set);
    println!("{}", report(&overall, &findings));
    ExitCode::SUCCESS
}

#[cfg(test)]
mod tests {
    use super::*;

    fn rules() -> RuleSet {
        load_rules(
            r#"{ "default": "medium", "rules": [
                { "pattern": "*.md", "tier": "low", "reason": "documentation" },
                { "pattern": "src/auth/*", "tier": "high" }
            ] }"#,
        )
        .unwrap()
    }

    #[test]
    fn highest_matching_rule_wins() {
        let finding = classify("src/auth/NOTES.md", &rules());
        assert_eq!(finding.tier, "high");
        assert_eq!(finding.reason, "matches src/auth/*");
    }

    #[test]
    fn unmatched_path_gets_the_default() {
        let finding = classify("src/reports/summary.py", &rules());
        assert_eq!(finding.tier, "medium");
        assert_eq!(finding.reason, "no rule matched");
    }

    #[test]
    fn backslashes_are_normalized() {
        assert_eq!(classify("src\\auth\\login.py", &rules()).tier, "high");
    }

    #[test]
    fn no_paths_is_low() {
        let (overall, findings) = suggest(&[String::new(), "  ".to_string()], &rules());
        assert_eq!(overall, "low");
        assert!(findings.is_empty());
    }

    #[test]
    fn unknown_tier_is_rejected() {
        assert!(load_rules(r#"{ "rules": [ { "pattern": "*", "tier": "critical" } ] }"#).is_err());
    }
}
