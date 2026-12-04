# change-size

Reports how big a change is before anyone reviews it, so the question "could this be split?" is asked early. Supports [Small changes](../../docs/practices/small-changes.md).

Sample output:

```text
Change size: 612 lines in 9 files (tripwire: 400 lines, 15 files)
     410  src/billing/invoice.py
     120  tests/test_invoice.py
      82  src/billing/tax.py
Not counted: 1 generated or lock file(s)
This change is larger than the team's tripwire. Could it be split? If not, say why in the description and tell the reviewer where to look.
```

## Seven languages, one behavior

The sample is written seven times. Each version has no dependencies beyond its language's standard library and `git`. Pick the one your team already runs. All seven print the same report and return the same exit status, which [cases.json](cases.json) pins down.

Run each command from this directory.

| Language | File | Run it | Needs |
|---|---|---|---|
| Python | [python/change_size.py](python/change_size.py) | `python python/change_size.py --base origin/main` | Python 3.9 |
| TypeScript | [typescript/change-size.ts](typescript/change-size.ts) | `node typescript/change-size.ts --base origin/main` | Node.js 22.18, which runs TypeScript without a build step |
| C# | [csharp/Program.cs](csharp/Program.cs) | `dotnet run --project csharp -- --base origin/main` | .NET 10 SDK |
| Go | [go/main.go](go/main.go) | `go run ./go --base origin/main` | Go 1.21 |
| Rust | [rust/src/main.rs](rust/src/main.rs) | `cargo run --release --manifest-path rust/Cargo.toml -- --base origin/main` | A current stable Rust |
| Bash | [bash/change-size.sh](bash/change-size.sh) | `bash bash/change-size.sh --base origin/main` | bash, sort, head |
| PowerShell | [powershell/Get-ChangeSize.ps1](powershell/Get-ChangeSize.ps1) | `pwsh powershell/Get-ChangeSize.ps1 -Base origin/main` | PowerShell 7 |

The Python version is the reference: the cases were generated from it, and the other six are checked against them.

## Options

| Option | PowerShell | Default | Meaning |
|---|---|---|---|
| `--base` | `-Base` | `origin/main` | The revision the change is compared against |
| `--head` | `-Head` | `HEAD` | The revision being measured |
| `--max-lines` | `-MaxLines` | `400` | Tripwire for added plus deleted lines |
| `--max-files` | `-MaxFiles` | `15` | Tripwire for files touched |
| `--ignore PATTERN` | `-Ignore` | lock files, minified and generated output | Extra patterns to leave out. Repeat the option, or in PowerShell give a list. |
| `--strict` | `-Strict` | off | Exit 1 when over the tripwire |
| `--numstat FILE` | `-Numstat` | not set | Read `git diff --numstat` output from a file, or from standard input when `FILE` is `-`, without running git |

In a pattern, `*` matches any run of characters, including `/`, and `?` matches one character. A pattern is tried against the whole path and against the file name.

Exit status is 0 normally, 1 when strict mode is on and the change is over the tripwire, and 2 when the diff could not be read.

## Using it well

The defaults are placeholders. Pick numbers that match what your reviewers can take in at one sitting, and revise them when they stop fitting.

Leave strict mode off unless the team has decided it wants a gate. A line count is a crude stand-in for "can one person understand this?". A large mechanical rename is fine, and a small change to locking code may not be. Use the number to start a conversation.

## Tests

From the repository root, run the shared cases against every language whose toolchain is installed:

```sh
python scripts/check_ports.py
```

The Python and Rust versions also have unit tests:

```sh
python examples/change-size/python/test_change_size.py
cargo test --manifest-path examples/change-size/rust/Cargo.toml
```

To add a behavior, add a case to [cases.json](cases.json) first, then change every version until the check passes.
