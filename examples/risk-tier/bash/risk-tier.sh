#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
#
# Suggest a default risk tier for a change from the paths it touches.
#
#   git diff --name-only origin/main... | risk-tier.sh --rules rules.json
#   risk-tier.sh --rules rules.tsv path/one.py path/two.md
#
# A rules file ending in .json is the same JSON the other ports read, and
# needs jq. Any other rules file is read as tab-separated text, which needs
# nothing but bash:
#
#   default<TAB>medium
#   low<TAB>docs/*<TAB>documentation
#   high<TAB>src/payments/*<TAB>moves money
#
# Patterns use `*` (any characters, including `/`) and `?` (one character),
# and are matched against the whole path.

set -u

cr=$'\r'

fail() {
  echo "Could not load rules: $1" >&2
  exit 2
}

rank() {
  case "$1" in
    low) echo 0 ;;
    medium) echo 1 ;;
    high) echo 2 ;;
    *) return 1 ;;
  esac
}

rules_file=""
paths=()
while [ $# -gt 0 ]; do
  case "$1" in
    --rules)
      [ $# -ge 2 ] || fail "--rules needs a file"
      rules_file="$2"
      shift 2
      ;;
    *)
      paths+=("$1")
      shift
      ;;
  esac
done

[ -n "$rules_file" ] || fail "--rules FILE is required"
[ -r "$rules_file" ] || fail "cannot read $rules_file"

case "$rules_file" in
  *.json)
    command -v jq > /dev/null || fail "jq is needed to read JSON rules; use a tab-separated rules file instead"
    rules_text="$(jq -r '
      "default\t\(.default // "medium")",
      (.rules // [] | .[] | "\(.tier)\t\(.pattern)\t\(.reason // "")")
    ' "$rules_file" 2> /dev/null)" || fail "cannot parse $rules_file"
    ;;
  *)
    rules_text="$(cat -- "$rules_file")"
    ;;
esac

default_tier="medium"
rule_tiers=()
rule_patterns=()
rule_reasons=()

while IFS=$'\t' read -r tier pattern reason || [ -n "$tier" ]; do
  reason="${reason%"$cr"}"
  pattern="${pattern%"$cr"}"
  tier="${tier%"$cr"}"
  case "$tier" in "" | "#"*) continue ;; esac
  if [ "$tier" = "default" ]; then
    default_tier="$pattern"
    continue
  fi
  rank "$tier" > /dev/null || fail "Unknown tier: '$tier'. Use one of low, medium, high."
  rule_tiers+=("$tier")
  rule_patterns+=("$pattern")
  rule_reasons+=("$reason")
done <<< "$rules_text"

rank "$default_tier" > /dev/null || fail "Unknown tier: '$default_tier'. Use one of low, medium, high."

if [ ${#paths[@]} -eq 0 ]; then
  while IFS= read -r line || [ -n "$line" ]; do
    paths+=("${line%"$cr"}")
  done
fi

overall="low"
found_tiers=()
found_paths=()
found_reasons=()

for raw in ${paths[@]+"${paths[@]}"}; do
  # Skip blank entries.
  [ -n "${raw//[[:space:]]/}" ] || continue
  path="${raw//\\//}"

  best_tier=""
  best_reason=""
  best_rank=-1
  for i in ${rule_tiers[@]+"${!rule_tiers[@]}"}; do
    # Unquoted on the right, so the pattern is matched as a glob.
    # shellcheck disable=SC2053
    [[ $path == ${rule_patterns[$i]} ]] || continue
    r="$(rank "${rule_tiers[$i]}")"
    # Strictly greater, so the first rule at the highest tier supplies the reason.
    if [ "$r" -gt "$best_rank" ]; then
      best_rank="$r"
      best_tier="${rule_tiers[$i]}"
      best_reason="${rule_reasons[$i]:-matches ${rule_patterns[$i]}}"
    fi
  done
  if [ -z "$best_tier" ]; then
    best_tier="$default_tier"
    best_reason="no rule matched"
  fi

  found_tiers+=("$best_tier")
  found_paths+=("$path")
  found_reasons+=("$best_reason")
  if [ "$(rank "$best_tier")" -gt "$(rank "$overall")" ]; then
    overall="$best_tier"
  fi
done

echo "Suggested risk tier: $overall"
if [ "$overall" != "low" ]; then
  for i in ${found_tiers[@]+"${!found_tiers[@]}"}; do
    if [ "${found_tiers[$i]}" = "$overall" ]; then
      printf '  %-6s %s  (%s)\n' "$overall" "${found_paths[$i]}" "${found_reasons[$i]}"
    fi
  done
fi
echo "The owner proposes the tier. A reviewer may raise it."
exit 0
