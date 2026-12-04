# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen

<#
.SYNOPSIS
Suggest a default risk tier for a change from the paths it touches.

.DESCRIPTION
Rules in a JSON file map glob patterns to a tier: low, medium, or high. The
suggested tier is the highest tier matched by any changed path. A path that
matches no rule gets the default tier. The result is a starting point: the
owner proposes the tier and a reviewer may raise it. Needs PowerShell 7 or
later.

Patterns use `*` (any characters, including `/`) and `?` (one character), and
are matched against the whole path.

.EXAMPLE
git diff --name-only origin/main... | ./Get-RiskTier.ps1 -Rules rules.json

.EXAMPLE
./Get-RiskTier.ps1 -Rules rules.json -Paths src/a.py, docs/b.md
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [string]$Rules,

    [Parameter(ValueFromPipeline, Position = 0)]
    [AllowEmptyString()]
    [string[]]$Paths
)

begin {
    $ErrorActionPreference = 'Stop'
    $tiers = @('low', 'medium', 'high')
    $all = [System.Collections.Generic.List[string]]::new()
}

process {
    foreach ($path in $Paths) { $all.Add($path) }
}

end {
    try {
        $data = Get-Content -LiteralPath $Rules -Raw | ConvertFrom-Json
        $default = if ($data.default) { [string]$data.default } else { 'medium' }
        $ruleList = @($data.rules | Where-Object { $null -ne $_ })
        foreach ($tier in @($default) + @($ruleList | ForEach-Object { [string]$_.tier })) {
            if ($tier -cnotin $tiers) {
                throw "Unknown tier: '$tier'. Use one of $($tiers -join ', ')."
            }
        }
    }
    catch {
        [Console]::Error.WriteLine("Could not load rules: $($_.Exception.Message)")
        exit 2
    }

    $overall = 'low'
    $findings = foreach ($raw in $all) {
        if ([string]::IsNullOrWhiteSpace($raw)) { continue }
        $path = $raw.Replace('\', '/')
        $top = $null
        foreach ($rule in $ruleList) {
            if ($path -cnotlike $rule.pattern) { continue }
            # Strictly greater, so the first rule at the highest tier supplies the reason.
            if ($null -eq $top -or $tiers.IndexOf([string]$rule.tier) -gt $tiers.IndexOf([string]$top.tier)) {
                $top = $rule
            }
        }
        if ($null -eq $top) {
            $tier = $default
            $reason = 'no rule matched'
        }
        else {
            $tier = [string]$top.tier
            $reason = if ($top.reason) { [string]$top.reason } else { "matches $($top.pattern)" }
        }
        if ($tiers.IndexOf($tier) -gt $tiers.IndexOf($overall)) { $overall = $tier }
        [pscustomobject]@{ Path = $path; Tier = $tier; Reason = $reason }
    }

    "Suggested risk tier: $overall"
    if ($overall -ne 'low') {
        foreach ($finding in $findings) {
            if ($finding.Tier -eq $overall) {
                '  {0,-6} {1}  ({2})' -f $finding.Tier, $finding.Path, $finding.Reason
            }
        }
    }
    'The owner proposes the tier. A reviewer may raise it.'
    exit 0
}
