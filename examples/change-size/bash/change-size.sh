#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
#
# Report the size of a change from a git diff. Needs bash, git, sort and head.
#
#   change-size.sh [--base origin/main] [--head HEAD]
#                  [--max-lines 400] [--max-files 15]
#                  [--ignore PATTERN ...] [--strict] [--numstat FILE]
#
# Patterns use `*` (any characters, including `/`) and `?` (one character),
# and are matched against the whole path and against the file name.

set -u

cr=$'\r'

base="origin/main"
head_rev="HEAD"
max_lines=400
max_files=15
strict=0
numstat_file=""
ignore=("*.lock" "package-lock.json" "*.min.js" "*.snap" "*.svg" "dist/*" "vendor/*")

fail() {
  echo "Could not read the diff: $1" >&2
  exit 2
}

while [ $# -gt 0 ]; do
  case "$1" in
    --strict) strict=1; shift; continue ;;
    --base | --head | --max-lines | --max-files | --ignore | --numstat)
      [ $# -ge 2 ] || fail "$1 needs a value" ;;
    *) fail "unknown option: $1" ;;
  esac
  case "$1" in
    --base) base="$2" ;;
    --head) head_rev="$2" ;;
    --max-lines) max_lines="$2" ;;
    --max-files) max_files="$2" ;;
    --ignore) ignore+=("$2") ;;
    --numstat) numstat_file="$2" ;;
  esac
  shift 2
done

if [ "$numstat_file" = "-" ]; then
  numstat="$(cat)"
elif [ -n "$numstat_file" ]; then
  numstat="$(cat -- "$numstat_file" 2>/dev/null)" || fail "cannot read $numstat_file"
else
  numstat="$(git diff --numstat "$base...$head_rev" 2>/dev/null)" || fail "git diff failed"
fi

is_ignored() {
  local path="$1" name="${1##*/}" pattern
  for pattern in "${ignore[@]}"; do
    # Unquoted on the right, so the pattern is matched as a glob.
    # shellcheck disable=SC2053
    if [[ $path == $pattern || $name == $pattern ]]; then
      return 0
    fi
  done
  return 1
}

total=0
files=0
not_counted=0
counted=""

while IFS=$'\t' read -r added deleted path; do
  path="${path%"$cr"}"
  # A numstat line has exactly three tab-separated fields.
  [ -n "$path" ] || continue
  case "$path" in *$'\t'*) continue ;; esac
  # Binary files show "-" for both counts and are counted as zero lines.
  [[ $added =~ ^[0-9]+$ ]] || added=0
  [[ $deleted =~ ^[0-9]+$ ]] || deleted=0
  if is_ignored "$path"; then
    not_counted=$((not_counted + 1))
    continue
  fi
  lines=$((added + deleted))
  total=$((total + lines))
  files=$((files + 1))
  counted+="$lines"$'\t'"$path"$'\n'
done <<< "$numstat"

echo "Change size: $total lines in $files files (tripwire: $max_lines lines, $max_files files)"

if [ -n "$counted" ]; then
  # -s keeps ties in their input order.
  printf '%s' "$counted" | sort -t $'\t' -k1,1nr -s | head -n 5 |
    while IFS=$'\t' read -r lines path; do
      printf '  %6d  %s\n' "$lines" "$path"
    done
fi

if [ "$not_counted" -gt 0 ]; then
  echo "Not counted: $not_counted generated or lock file(s)"
fi

if [ "$total" -gt "$max_lines" ] || [ "$files" -gt "$max_files" ]; then
  echo "This change is larger than the team's tripwire. Could it be split? If not, say why in the description and tell the reviewer where to look."
  [ "$strict" -eq 1 ] && exit 1
fi
exit 0
