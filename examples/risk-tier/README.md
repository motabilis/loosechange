# risk-tier

Suggests a default risk tier for a change from the paths it touches, so that a change to payments or authentication starts at "high" however small it is. Supports [Review matched to risk](../../docs/practices/review-and-risk.md).

Sample output:

```text
Suggested risk tier: high
  high   src/payments/refund.py  (moves money)
The owner proposes the tier. A reviewer may raise it.
```

## Seven languages, one behavior

The sample is written seven times. Six use only their language's standard library. The Rust version takes one dependency, `serde_json`, because Rust's standard library has no JSON parser. Pick the one your team already runs. All seven print the same report and return the same exit status, which [cases.json](cases.json) pins down.

Each takes the changed paths as arguments or on standard input. Run each command from this directory.

| Language | File | Run it | Needs |
|---|---|---|---|
| Python | [python/risk_tier.py](python/risk_tier.py) | `git diff --name-only origin/main... \| python python/risk_tier.py --rules rules.example.json` | Python 3.9 |
| TypeScript | [typescript/risk-tier.ts](typescript/risk-tier.ts) | `git diff --name-only origin/main... \| node typescript/risk-tier.ts --rules rules.example.json` | Node.js 22.18, which runs TypeScript without a build step |
| C# | [csharp/Program.cs](csharp/Program.cs) | `git diff --name-only origin/main... \| dotnet run --project csharp -- --rules rules.example.json` | .NET 10 SDK |
| Go | [go/main.go](go/main.go) | `git diff --name-only origin/main... \| go run ./go --rules rules.example.json` | Go 1.21 |
| Rust | [rust/src/main.rs](rust/src/main.rs) | `git diff --name-only origin/main... \| cargo run --release --manifest-path rust/Cargo.toml -- --rules rules.example.json` | A current stable Rust, and `serde_json` from crates.io |
| Bash | [bash/risk-tier.sh](bash/risk-tier.sh) | `git diff --name-only origin/main... \| bash bash/risk-tier.sh --rules rules.example.json` | bash, and jq for JSON rules |
| PowerShell | [powershell/Get-RiskTier.ps1](powershell/Get-RiskTier.ps1) | `git diff --name-only origin/main... \| pwsh powershell/Get-RiskTier.ps1 -Rules rules.example.json` | PowerShell 7 |

The Python version is the reference: the cases were generated from it, and the other six are checked against them.

## Rules

Rules live in a JSON file. Copy [rules.example.json](rules.example.json) and edit it for your codebase.

```json
{
  "default": "medium",
  "rules": [
    { "pattern": "docs/*", "tier": "low", "reason": "documentation" },
    { "pattern": "src/payments/*", "tier": "high", "reason": "moves money" }
  ]
}
```

- `pattern` is matched against the whole path. `*` matches any run of characters, including `/`, so `src/payments/*` covers nested directories. `?` matches one character.
- `tier` is `low`, `medium`, or `high`.
- `reason` is optional. Without one, the report names the pattern that matched.
- When several rules match a path, the highest tier wins.
- A path that matches no rule gets `default`, which is `medium` if the file does not set it.
- The tier for the change is the highest tier of any path in it.

Exit status is 0 on success and 2 when the rules file cannot be loaded or names an unknown tier.

### Rules without jq

The Bash version needs `jq` to read JSON. Where `jq` is not available, give it a rules file with any other extension and it reads tab-separated text: a `default` line, then one rule per line as tier, pattern, and optional reason. [rules.example.tsv](rules.example.tsv) holds the same rules as the JSON example.

```sh
git diff --name-only origin/main... | bash bash/risk-tier.sh --rules rules.example.tsv
```

## Limits

Paths are a proxy. A one-line change in an ordinary file can be high risk, and the tool will not know. The suggestion is a floor for the owner's judgment.

## Tests

From the repository root, run the shared cases against every language whose toolchain is installed:

```sh
python scripts/check_ports.py
```

The Python and Rust versions also have unit tests:

```sh
python examples/risk-tier/python/test_risk_tier.py
cargo test --manifest-path examples/risk-tier/rust/Cargo.toml
```

To add a behavior, add a case to [cases.json](cases.json) first, then change every version until the check passes.
