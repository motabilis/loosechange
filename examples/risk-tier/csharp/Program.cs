// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen
//
// Suggest a default risk tier for a change from the paths it touches.
//
//   git diff --name-only origin/main... | dotnet run -- --rules rules.json
//   dotnet run -- --rules rules.json path/one.py path/two.md
//
// Patterns use `*` (any characters, including `/`) and `?` (one character),
// and are matched against the whole path.

using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;

return RiskTier.Run(args);

internal sealed record Rule(Regex Pattern, string PatternText, string Tier, string Reason);

internal sealed record Finding(string Path, string Tier, string Reason);

internal sealed record RuleSet(IReadOnlyList<Rule> Rules, string Default);

internal static class RiskTier
{
    private static readonly string[] Tiers = ["low", "medium", "high"];

    private static int Rank(string tier) => Array.IndexOf(Tiers, tier);

    internal static Regex GlobToRegex(string pattern)
    {
        var source = new StringBuilder("^");
        foreach (var ch in pattern)
        {
            source.Append(ch switch
            {
                '*' => ".*",
                '?' => ".",
                _ => Regex.Escape(ch.ToString()),
            });
        }
        source.Append('$');
        return new Regex(source.ToString(), RegexOptions.Singleline | RegexOptions.CultureInvariant);
    }

    /// <summary>Build rules from JSON text. Throws on an unknown tier.</summary>
    internal static RuleSet LoadRules(string json)
    {
        using var document = JsonDocument.Parse(json);
        var root = document.RootElement;

        var fallback = root.TryGetProperty("default", out var value)
            ? value.GetString() ?? "medium"
            : "medium";

        var rules = new List<Rule>();
        if (root.TryGetProperty("rules", out var items))
        {
            foreach (var item in items.EnumerateArray())
            {
                var pattern = item.GetProperty("pattern").GetString()
                    ?? throw new FormatException("Each rule needs a pattern.");
                var tier = item.GetProperty("tier").GetString()
                    ?? throw new FormatException("Each rule needs a tier.");
                var reason = item.TryGetProperty("reason", out var text) ? text.GetString() ?? "" : "";
                rules.Add(new Rule(GlobToRegex(pattern), pattern, tier, reason));
            }
        }

        foreach (var tier in rules.Select(rule => rule.Tier).Prepend(fallback))
        {
            if (Rank(tier) < 0)
            {
                throw new FormatException(
                    $"Unknown tier: '{tier}'. Use one of {string.Join(", ", Tiers)}.");
            }
        }
        return new RuleSet(rules, fallback);
    }

    /// <summary>Return the highest tier among the rules that match this path.</summary>
    internal static Finding Classify(string rawPath, RuleSet ruleSet)
    {
        var path = rawPath.Replace('\\', '/');
        Rule? top = null;
        foreach (var rule in ruleSet.Rules)
        {
            if (!rule.Pattern.IsMatch(path))
            {
                continue;
            }
            // Strictly greater, so the first rule at the highest tier supplies the reason.
            if (top is null || Rank(rule.Tier) > Rank(top.Tier))
            {
                top = rule;
            }
        }
        if (top is null)
        {
            return new Finding(path, ruleSet.Default, "no rule matched");
        }
        var reason = top.Reason.Length > 0 ? top.Reason : $"matches {top.PatternText}";
        return new Finding(path, top.Tier, reason);
    }

    internal static (string Overall, List<Finding> Findings) Suggest(IEnumerable<string> paths, RuleSet ruleSet)
    {
        var findings = paths
            .Where(path => !string.IsNullOrWhiteSpace(path))
            .Select(path => Classify(path, ruleSet))
            .ToList();
        var overall = "low";
        foreach (var finding in findings)
        {
            if (Rank(finding.Tier) > Rank(overall))
            {
                overall = finding.Tier;
            }
        }
        return (overall, findings);
    }

    internal static string Report(string overall, IEnumerable<Finding> findings)
    {
        var lines = new List<string> { $"Suggested risk tier: {overall}" };
        if (overall != "low")
        {
            foreach (var finding in findings.Where(finding => finding.Tier == overall))
            {
                lines.Add($"  {finding.Tier,-6} {finding.Path}  ({finding.Reason})");
            }
        }
        lines.Add("The owner proposes the tier. A reviewer may raise it.");
        return string.Join("\n", lines);
    }

    internal static int Run(string[] args)
    {
        string? rulesFile = null;
        var paths = new List<string>();
        for (var i = 0; i < args.Length; i++)
        {
            if (args[i] == "--rules")
            {
                rulesFile = ++i < args.Length ? args[i] : null;
            }
            else
            {
                paths.Add(args[i]);
            }
        }

        RuleSet ruleSet;
        try
        {
            if (rulesFile is null)
            {
                throw new ArgumentException("--rules FILE is required");
            }
            ruleSet = LoadRules(File.ReadAllText(rulesFile));
        }
        catch (Exception error)
        {
            Console.Error.WriteLine($"Could not load rules: {error.Message}");
            return 2;
        }

        IEnumerable<string> input = paths.Count > 0
            ? paths
            : Console.In.ReadToEnd().Split('\n').Select(line => line.TrimEnd('\r'));

        var (overall, findings) = Suggest(input, ruleSet);
        Console.Out.Write(Report(overall, findings) + "\n");
        return 0;
    }
}
