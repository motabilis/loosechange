# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen

<#
.SYNOPSIS
Report the size of a change from a git diff.

.DESCRIPTION
Reads `git diff --numstat` for a revision range and prints how many files and
lines the change touches, leaving out files that match ignore patterns. The
threshold is a tripwire that prompts a question, "could this be split?", and
by default it does not fail the build. Needs PowerShell 7 or later.

Patterns use `*` (any characters, including `/`) and `?` (one character), and
are matched against the whole path and against the file name.

.EXAMPLE
./Get-ChangeSize.ps1 -Base origin/main -MaxLines 300

.EXAMPLE
git diff --numstat origin/main... | ./Get-ChangeSize.ps1 -Numstat -

.EXAMPLE
./Get-ChangeSize.ps1 -Ignore 'docs/*', '*.png' -Strict
#>
[CmdletBinding()]
param(
    [string]$Base = 'origin/main',
    [string]$Head = 'HEAD',
    [int]$MaxLines = 400,
    [int]$MaxFiles = 15,
    [string[]]$Ignore = @(),
    # Exit 1 when the change is over the tripwire.
    [switch]$Strict,
    # Read `git diff --numstat` output from this file instead of running git.
    # Use - to read it from the pipeline or from standard input.
    [string]$Numstat,

    [Parameter(ValueFromPipeline)]
    [AllowEmptyString()]
    [string[]]$InputObject
)

begin {
    $piped = [System.Collections.Generic.List[string]]::new()
}

process {
    foreach ($item in $InputObject) { $piped.Add($item) }
}

end {
    $ErrorActionPreference = 'Stop'

    $patterns = @('*.lock', 'package-lock.json', '*.min.js', '*.snap', '*.svg', 'dist/*', 'vendor/*') + $Ignore

    function Test-Ignored([string]$Path) {
        $name = $Path.Substring($Path.LastIndexOf('/') + 1)
        foreach ($pattern in $patterns) {
            if ($Path -clike $pattern -or $name -clike $pattern) { return $true }
        }
        return $false
    }

    try {
        if ($Numstat -eq '-') {
            $text = if ($piped.Count -gt 0) { $piped -join "`n" } else { [Console]::In.ReadToEnd() }
        }
        elseif ($Numstat) {
            $text = Get-Content -LiteralPath $Numstat -Raw
        }
        else {
            $text = (& git diff --numstat "$Base...$Head" 2>$null) -join "`n"
            if ($LASTEXITCODE -ne 0) { throw 'git diff failed' }
        }
    }
    catch {
        [Console]::Error.WriteLine("Could not read the diff: $($_.Exception.Message)")
        exit 2
    }

    $counted = [System.Collections.Generic.List[object]]::new()
    $notCounted = 0
    foreach ($line in ("$text" -split "\r?\n")) {
        $parts = $line -split "`t"
        # A numstat line has exactly three tab-separated fields.
        if ($parts.Count -ne 3) { continue }
        # Binary files show "-" for both counts and are counted as zero lines.
        $added = if ($parts[0] -match '^\d+$') { [int]$parts[0] } else { 0 }
        $deleted = if ($parts[1] -match '^\d+$') { [int]$parts[1] } else { 0 }
        if (Test-Ignored $parts[2]) {
            $notCounted++
        }
        else {
            $counted.Add([pscustomobject]@{ Path = $parts[2]; Lines = $added + $deleted })
        }
    }

    $total = ($counted | Measure-Object -Property Lines -Sum).Sum
    if ($null -eq $total) { $total = 0 }
    $over = $total -gt $MaxLines -or $counted.Count -gt $MaxFiles

    "Change size: $total lines in $($counted.Count) files (tripwire: $MaxLines lines, $MaxFiles files)"
    # -Stable keeps ties in their input order.
    $counted | Sort-Object -Property Lines -Descending -Stable | Select-Object -First 5 | ForEach-Object {
        '  {0,6}  {1}' -f $_.Lines, $_.Path
    }
    if ($notCounted -gt 0) {
        "Not counted: $notCounted generated or lock file(s)"
    }
    if ($over) {
        "This change is larger than the team's tripwire. Could it be split? If not, say why in the description and tell the reviewer where to look."
    }

    if ($Strict -and $over) { exit 1 }
    exit 0
}
