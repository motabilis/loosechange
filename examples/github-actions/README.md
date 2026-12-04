# github-actions

[change-checks.yml](change-checks.yml) is a sample GitHub Actions workflow that runs the [change-size](../change-size/README.md) and [risk-tier](../risk-tier/README.md) samples on every pull request and writes their output to the job summary.

## To use it

1. Copy `change_size.py` and `risk_tier.py` from the samples' `python/` directories into your repository. The workflow expects them in `tools/`.
2. Copy `rules.example.json` to `tools/risk-rules.json` and edit the rules for your codebase.
3. Copy `change-checks.yml` to `.github/workflows/`.
4. Adjust `--max-lines` and `--max-files` to what your reviewers can take in at one sitting.

The workflow uses the Python versions. To use another language, swap the setup step and the two commands for the ones in that sample's README. The Bash versions need no setup step at all on a GitHub-hosted runner.

The workflow reports and does not fail the build. That is deliberate: both numbers are prompts for judgment. Add `--strict` to the change-size step only if the team has decided it wants a gate.

This workflow has not been run in this repository, which has no application code to measure. Treat it as a starting point and check the first few runs in your own.
