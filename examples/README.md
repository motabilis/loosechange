# Examples

Small tools with next to no dependencies, a worked example, and sample files for AI coding agents, each supporting a practice. They are illustrations to copy and adapt, not a product. Licensed under the [MIT License](../LICENSE).

| Sample | Supports | What it does | Languages |
|---|---|---|---|
| [change-size](change-size/README.md) | [Small changes](../docs/practices/small-changes.md) | Reports the size of a git diff and says when a change is larger than the team's agreed tripwire | Python, TypeScript, C#, Go, Rust, Bash, PowerShell |
| [risk-tier](risk-tier/README.md) | [Review matched to risk](../docs/practices/review-and-risk.md) | Suggests a default risk tier from the paths a change touches | Python, TypeScript, C#, Go, Rust, Bash, PowerShell |
| [brief-check](brief-check/README.md) | [Name the owner](../docs/principles/05-name-the-owner.md) | Checks that a pull request description states the need, the examination, and exactly one owner | Python |
| [review-queue](review-queue/README.md) | [Sustainable pace](../docs/practices/sustainable-pace.md) | Reports how much work is waiting for human review, against the team's limits | Python |
| [revision-due](revision-due/README.md) | [Revising the method](../docs/practices/revising-the-method.md) | Lists changes to the way of working that are due to be looked at again | Python |
| [forecast](forecast/README.md) | [For leaders](../docs/guides/for-leaders.md) | Forecasts from how long recent needs took, without estimating effort | Python |
| [ceremony-cost](ceremony-cost/README.md) | [Coordination without ceremony](../docs/practices/coordination.md) | Adds up what recurring meetings cost in person-hours | Python |
| [github-actions](github-actions/README.md) | change-size and risk-tier | A sample workflow that runs them on pull requests | YAML |

## Examples without code

| Example | Supports | What it is |
|---|---|---|
| [worked-loop](worked-loop/README.md) | [The loop](../docs/practices/the-loop.md) | One invented need followed through two passes of the loop, with the briefs and evidence notes the team wrote |
| [agent-instructions](agent-instructions/README.md) | [Working with AI agents](../docs/practices/working-with-ai-agents.md) | Sample `AGENTS.md` and `CLAUDE.md` files that tell a coding agent how to work under the charter |
| [agent-skills](agent-skills/README.md) | [Working with AI agents](../docs/practices/working-with-ai-agents.md) | Five sample skills an agent loads when a task calls for them: brief, slice, examine, hand off, revise |

## One behavior in seven languages

change-size and risk-tier are each written in seven languages so a team can copy the one it already runs. The versions are kept identical in behavior by a shared set of cases, `cases.json`, in each sample's directory. A case gives the options, the input, the exact output expected, and the exit status.

Two checks cover the samples. Run both from the repository root.

```sh
python scripts/run_tests.py
python scripts/check_ports.py
```

The first runs the Python unit tests. The second runs every case against every language whose toolchain is installed, and lists the languages it skipped. Add `--require-all` to fail when a toolchain is missing, as CI does, or `--only go` to run one language.

| Language | Toolchain the check looks for |
|---|---|
| Python | The interpreter running the check, 3.9 or later |
| TypeScript | `node`, 22.18 or later |
| C# | `dotnet`, with the .NET 10 SDK or later |
| Go | `go`, 1.21 or later |
| Rust | `cargo`, a current stable release |
| Bash | `bash`, and `jq` for the JSON-rules run of risk-tier |
| PowerShell | `pwsh`, 7 or later |

The other tools are in Python only. They are newer, and each port multiplies the cost of every later change, so they will be ported once their behavior has settled.

## A caution

In the spirit of the charter: these tools produce prompts for human judgment. A change-size number or a risk label that is used as a gate or a target will be gamed, and then it measures nothing.
