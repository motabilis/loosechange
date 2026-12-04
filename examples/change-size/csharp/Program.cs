// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Tyler Jensen
//
// Report the size of a change from a git diff.
//
//   dotnet run -- [--base origin/main] [--head HEAD]
//                 [--max-lines 400] [--max-files 15]
//                 [--ignore PATTERN ...] [--strict] [--numstat FILE]
//
// Patterns use `*` (any characters, including `/`) and `?` (one character),
// and are matched against the whole path and against the file name.

using System.Diagnostics;
using System.Text;
using System.Text.RegularExpressions;

return ChangeSize.Run(args);

internal sealed record FileChange(string Path, int Lines);

internal sealed record Summary(IReadOnlyList<FileChange> Counted, IReadOnlyList<FileChange> Ignored)
{
    public int Lines => Counted.Sum(change => change.Lines);
    public int Files => Counted.Count;
}

internal static class ChangeSize
{
    private static readonly string[] DefaultIgnores =
    [
        "*.lock", "package-lock.json", "*.min.js", "*.snap", "*.svg", "dist/*", "vendor/*",
    ];

    /// <summary>Parse `git diff --numstat` output. Binary files count as zero lines.</summary>
    internal static List<FileChange> ParseNumstat(string text)
    {
        var changes = new List<FileChange>();
        foreach (var raw in text.Split('\n'))
        {
            var parts = raw.TrimEnd('\r').Split('\t');
            if (parts.Length != 3)
            {
                continue;
            }
            changes.Add(new FileChange(parts[2], Count(parts[0]) + Count(parts[1])));
        }
        return changes;

        static int Count(string field) =>
            field.Length > 0 && field.All(char.IsAsciiDigit) ? int.Parse(field) : 0;
    }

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

    internal static bool IsIgnored(string path, IEnumerable<Regex> patterns)
    {
        var name = path[(path.LastIndexOf('/') + 1)..];
        return patterns.Any(pattern => pattern.IsMatch(path) || pattern.IsMatch(name));
    }

    internal static Summary Summarize(IReadOnlyList<FileChange> changes, IEnumerable<string> ignore)
    {
        var patterns = ignore.Select(GlobToRegex).ToList();
        return new Summary(
            changes.Where(change => !IsIgnored(change.Path, patterns)).ToList(),
            changes.Where(change => IsIgnored(change.Path, patterns)).ToList());
    }

    internal static bool OverThreshold(Summary summary, int maxLines, int maxFiles) =>
        summary.Lines > maxLines || summary.Files > maxFiles;

    internal static string Report(Summary summary, int maxLines, int maxFiles)
    {
        var lines = new List<string>
        {
            $"Change size: {summary.Lines} lines in {summary.Files} files " +
            $"(tripwire: {maxLines} lines, {maxFiles} files)",
        };
        // OrderByDescending is stable, so ties keep their input order.
        foreach (var change in summary.Counted.OrderByDescending(change => change.Lines).Take(5))
        {
            lines.Add($"  {change.Lines,6}  {change.Path}");
        }
        if (summary.Ignored.Count > 0)
        {
            lines.Add($"Not counted: {summary.Ignored.Count} generated or lock file(s)");
        }
        if (OverThreshold(summary, maxLines, maxFiles))
        {
            lines.Add(
                "This change is larger than the team's tripwire. Could it be split? " +
                "If not, say why in the description and tell the reviewer where to look.");
        }
        return string.Join("\n", lines);
    }

    private static string GitNumstat(string baseRevision, string head)
    {
        var start = new ProcessStartInfo("git")
        {
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            UseShellExecute = false,
        };
        start.ArgumentList.Add("diff");
        start.ArgumentList.Add("--numstat");
        start.ArgumentList.Add($"{baseRevision}...{head}");

        using var process = Process.Start(start) ?? throw new InvalidOperationException("git did not start");
        var errors = process.StandardError.ReadToEndAsync();
        var output = process.StandardOutput.ReadToEnd();
        process.WaitForExit();
        if (process.ExitCode != 0)
        {
            throw new InvalidOperationException($"git diff failed: {errors.Result.Trim()}");
        }
        return output;
    }

    internal static int Run(string[] args)
    {
        var baseRevision = "origin/main";
        var head = "HEAD";
        var maxLines = 400;
        var maxFiles = 15;
        var strict = false;
        string? numstatFile = null;
        var ignore = new List<string>(DefaultIgnores);
        string numstat;

        try
        {
            for (var i = 0; i < args.Length; i++)
            {
                var flag = args[i];
                string Value() =>
                    ++i < args.Length ? args[i] : throw new ArgumentException($"{flag} needs a value");

                switch (flag)
                {
                    case "--base": baseRevision = Value(); break;
                    case "--head": head = Value(); break;
                    case "--max-lines": maxLines = int.Parse(Value()); break;
                    case "--max-files": maxFiles = int.Parse(Value()); break;
                    case "--ignore": ignore.Add(Value()); break;
                    case "--numstat": numstatFile = Value(); break;
                    case "--strict": strict = true; break;
                    default: throw new ArgumentException($"Unknown option: {flag}");
                }
            }

            numstat = numstatFile switch
            {
                "-" => Console.In.ReadToEnd(),
                null => GitNumstat(baseRevision, head),
                _ => File.ReadAllText(numstatFile),
            };
        }
        catch (Exception error)
        {
            Console.Error.WriteLine($"Could not read the diff: {error.Message}");
            return 2;
        }

        var summary = Summarize(ParseNumstat(numstat), ignore);
        Console.Out.Write(Report(summary, maxLines, maxFiles) + "\n");
        return strict && OverThreshold(summary, maxLines, maxFiles) ? 1 : 0;
    }
}
