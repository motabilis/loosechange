// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen

// Command change-size reports the size of a change from a git diff.
//
//	change-size [--base origin/main] [--head HEAD]
//	            [--max-lines 400] [--max-files 15]
//	            [--ignore PATTERN ...] [--strict] [--numstat FILE]
//
// Patterns use `*` (any characters, including `/`) and `?` (one character),
// and are matched against the whole path and against the file name.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"os/exec"
	"regexp"
	"sort"
	"strconv"
	"strings"
)

var defaultIgnores = []string{
	"*.lock", "package-lock.json", "*.min.js", "*.snap", "*.svg", "dist/*", "vendor/*",
}

type fileChange struct {
	path  string
	lines int
}

type summary struct {
	counted []fileChange
	ignored []fileChange
	lines   int
}

// patternList collects a flag that may be given more than once.
type patternList []string

func (p *patternList) String() string { return strings.Join(*p, ",") }

func (p *patternList) Set(value string) error {
	*p = append(*p, value)
	return nil
}

func count(field string) int {
	if field == "" {
		return 0
	}
	for _, r := range field {
		if r < '0' || r > '9' {
			return 0
		}
	}
	n, err := strconv.Atoi(field)
	if err != nil {
		return 0
	}
	return n
}

// parseNumstat parses `git diff --numstat` output. Binary files count as zero lines.
func parseNumstat(text string) []fileChange {
	var changes []fileChange
	for _, raw := range strings.Split(text, "\n") {
		parts := strings.Split(strings.TrimSuffix(raw, "\r"), "\t")
		if len(parts) != 3 {
			continue
		}
		changes = append(changes, fileChange{path: parts[2], lines: count(parts[0]) + count(parts[1])})
	}
	return changes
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

func isIgnored(path string, patterns []*regexp.Regexp) bool {
	name := path[strings.LastIndex(path, "/")+1:]
	for _, pattern := range patterns {
		if pattern.MatchString(path) || pattern.MatchString(name) {
			return true
		}
	}
	return false
}

func summarize(changes []fileChange, ignore []string) summary {
	patterns := make([]*regexp.Regexp, 0, len(ignore))
	for _, pattern := range ignore {
		patterns = append(patterns, globToRegexp(pattern))
	}
	var s summary
	for _, change := range changes {
		if isIgnored(change.path, patterns) {
			s.ignored = append(s.ignored, change)
			continue
		}
		s.counted = append(s.counted, change)
		s.lines += change.lines
	}
	return s
}

func overThreshold(s summary, maxLines, maxFiles int) bool {
	return s.lines > maxLines || len(s.counted) > maxFiles
}

func report(s summary, maxLines, maxFiles int) string {
	lines := []string{fmt.Sprintf(
		"Change size: %d lines in %d files (tripwire: %d lines, %d files)",
		s.lines, len(s.counted), maxLines, maxFiles,
	)}
	largest := append([]fileChange(nil), s.counted...)
	// A stable sort keeps ties in their input order.
	sort.SliceStable(largest, func(i, j int) bool { return largest[i].lines > largest[j].lines })
	if len(largest) > 5 {
		largest = largest[:5]
	}
	for _, change := range largest {
		lines = append(lines, fmt.Sprintf("  %6d  %s", change.lines, change.path))
	}
	if len(s.ignored) > 0 {
		lines = append(lines, fmt.Sprintf("Not counted: %d generated or lock file(s)", len(s.ignored)))
	}
	if overThreshold(s, maxLines, maxFiles) {
		lines = append(lines, "This change is larger than the team's tripwire. Could it be split? "+
			"If not, say why in the description and tell the reviewer where to look.")
	}
	return strings.Join(lines, "\n")
}

func readNumstat(file, base, head string) (string, error) {
	switch file {
	case "-":
		data, err := io.ReadAll(os.Stdin)
		return string(data), err
	case "":
		out, err := exec.Command("git", "diff", "--numstat", base+"..."+head).Output()
		return string(out), err
	default:
		data, err := os.ReadFile(file)
		return string(data), err
	}
}

func run(args []string) int {
	flags := flag.NewFlagSet("change-size", flag.ContinueOnError)
	base := flags.String("base", "origin/main", "revision the change is compared against")
	head := flags.String("head", "HEAD", "revision being measured")
	maxLines := flags.Int("max-lines", 400, "tripwire for added plus deleted lines")
	maxFiles := flags.Int("max-files", 15, "tripwire for files touched")
	strict := flags.Bool("strict", false, "exit 1 when the change is over the tripwire")
	numstatFile := flags.String("numstat", "", "read numstat output from this file (- for stdin) instead of running git")
	var extra patternList
	flags.Var(&extra, "ignore", "extra glob pattern to leave out; may be repeated")
	if err := flags.Parse(args); err != nil {
		return 2
	}

	numstat, err := readNumstat(*numstatFile, *base, *head)
	if err != nil {
		fmt.Fprintf(os.Stderr, "Could not read the diff: %v\n", err)
		return 2
	}

	ignore := append(append([]string(nil), defaultIgnores...), extra...)
	s := summarize(parseNumstat(numstat), ignore)
	fmt.Println(report(s, *maxLines, *maxFiles))
	if *strict && overThreshold(s, *maxLines, *maxFiles) {
		return 1
	}
	return 0
}

func main() {
	os.Exit(run(os.Args[1:]))
}
