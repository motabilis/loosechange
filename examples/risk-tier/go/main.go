// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen

// Command risk-tier suggests a default risk tier for a change from the paths
// it touches.
//
//	git diff --name-only origin/main... | risk-tier --rules rules.json
//	risk-tier --rules rules.json path/one.py path/two.md
//
// Patterns use `*` (any characters, including `/`) and `?` (one character),
// and are matched against the whole path.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"regexp"
	"strings"
)

var tiers = []string{"low", "medium", "high"}

func rank(tier string) int {
	for i, name := range tiers {
		if name == tier {
			return i
		}
	}
	return -1
}

type rule struct {
	pattern     *regexp.Regexp
	patternText string
	tier        string
	reason      string
}

type finding struct {
	path   string
	tier   string
	reason string
}

type ruleSet struct {
	rules    []rule
	fallback string
}

type rulesFile struct {
	Default *string `json:"default"`
	Rules   []struct {
		Pattern *string `json:"pattern"`
		Tier    *string `json:"tier"`
		Reason  string  `json:"reason"`
	} `json:"rules"`
}

func globToRegexp(pattern string) *regexp.Regexp {
	var source strings.Builder
	source.WriteString(`(?s)^`)
	for _, r := range pattern {
		switch r {
		case '*':
			source.WriteString(`.*`)
		case '?':
			source.WriteString(`.`)
		default:
			source.WriteString(regexp.QuoteMeta(string(r)))
		}
	}
	source.WriteString(`$`)
	return regexp.MustCompile(source.String())
}

// loadRules builds rules from JSON. It returns an error on an unknown tier.
func loadRules(data []byte) (ruleSet, error) {
	var file rulesFile
	if err := json.Unmarshal(data, &file); err != nil {
		return ruleSet{}, err
	}
	set := ruleSet{fallback: "medium"}
	if file.Default != nil {
		set.fallback = *file.Default
	}
	check := []string{set.fallback}
	for _, item := range file.Rules {
		if item.Pattern == nil || item.Tier == nil {
			return ruleSet{}, errors.New("each rule needs a pattern and a tier")
		}
		set.rules = append(set.rules, rule{
			pattern:     globToRegexp(*item.Pattern),
			patternText: *item.Pattern,
			tier:        *item.Tier,
			reason:      item.Reason,
		})
		check = append(check, *item.Tier)
	}
	for _, tier := range check {
		if rank(tier) < 0 {
			return ruleSet{}, fmt.Errorf("unknown tier: '%s'. Use one of %s", tier, strings.Join(tiers, ", "))
		}
	}
	return set, nil
}

// classify returns the highest tier among the rules that match this path.
func classify(rawPath string, set ruleSet) finding {
	path := strings.ReplaceAll(rawPath, `\`, "/")
	var top *rule
	for i := range set.rules {
		candidate := &set.rules[i]
		if !candidate.pattern.MatchString(path) {
			continue
		}
		// Strictly greater, so the first rule at the highest tier supplies the reason.
		if top == nil || rank(candidate.tier) > rank(top.tier) {
			top = candidate
		}
	}
	if top == nil {
		return finding{path: path, tier: set.fallback, reason: "no rule matched"}
	}
	reason := top.reason
	if reason == "" {
		reason = "matches " + top.patternText
	}
	return finding{path: path, tier: top.tier, reason: reason}
}

func suggest(paths []string, set ruleSet) (string, []finding) {
	overall := "low"
	var findings []finding
	for _, path := range paths {
		if strings.TrimSpace(path) == "" {
			continue
		}
		f := classify(path, set)
		findings = append(findings, f)
		if rank(f.tier) > rank(overall) {
			overall = f.tier
		}
	}
	return overall, findings
}

func report(overall string, findings []finding) string {
	lines := []string{"Suggested risk tier: " + overall}
	if overall != "low" {
		for _, f := range findings {
			if f.tier == overall {
				lines = append(lines, fmt.Sprintf("  %-6s %s  (%s)", f.tier, f.path, f.reason))
			}
		}
	}
	lines = append(lines, "The owner proposes the tier. A reviewer may raise it.")
	return strings.Join(lines, "\n")
}

func run(args []string) int {
	flags := flag.NewFlagSet("risk-tier", flag.ContinueOnError)
	rulesPath := flags.String("rules", "", "path to a JSON rules file")
	if err := flags.Parse(args); err != nil {
		return 2
	}

	var set ruleSet
	data, err := os.ReadFile(*rulesPath)
	if err == nil {
		set, err = loadRules(data)
	}
	if err != nil {
		fmt.Fprintf(os.Stderr, "Could not load rules: %v\n", err)
		return 2
	}

	paths := flags.Args()
	if len(paths) == 0 {
		input, err := io.ReadAll(os.Stdin)
		if err != nil {
			fmt.Fprintf(os.Stderr, "Could not read paths: %v\n", err)
			return 2
		}
		for _, line := range strings.Split(string(input), "\n") {
			paths = append(paths, strings.TrimSuffix(line, "\r"))
		}
	}

	overall, findings := suggest(paths, set)
	fmt.Println(report(overall, findings))
	return 0
}

func main() {
	os.Exit(run(os.Args[1:]))
}
