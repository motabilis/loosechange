# Contributing

Thank you for wanting to improve Loose Change. This project follows its own charter, so the way to contribute mirrors the way the charter asks teams to work.

## What is most useful

1. **Field reports.** You tried something from this repository with a real team. Tell us what happened, including what failed. Open a [field report](https://github.com/motabilis/loosechange/issues/new?template=field-report.md).
2. **Corrections.** A broken link, an unclear sentence, a claim that does not hold. Open a pull request directly.
3. **Amendments.** You think a value, principle, or practice is wrong or missing. Open an [amendment proposal](https://github.com/motabilis/loosechange/issues/new?template=amendment.md) before writing the change, so the need is agreed before the work is done.
4. **Translations.** Welcome under the terms in [LICENSING.md](LICENSING.md). Open an issue first so two people do not translate the same document.

## How to make a change

- **Begin with a need.** Say who is helped and how. "This page confused my team because…" is a need. "This could be more comprehensive" is not.
- **Make the smallest useful change.** One purpose per pull request. A fix to one page is reviewed in minutes. A rewrite of ten pages waits.
- **Examine the result.** Run the checks below before you open the pull request.
- **Name the owner.** You are the owner of your contribution. If an AI assistant drafted it, you are still the owner. Read it, verify it, and be ready to explain every sentence.

## Checks

```sh
python scripts/check_links.py
python scripts/run_tests.py
python scripts/check_ports.py
```

The first confirms that every relative link in the Markdown files points at a file that exists. The second runs the Python unit tests for the code samples. Both need Python 3.9 or later and nothing else.

The third runs the shared cases against each language version of the samples. It uses the toolchains you have installed and lists the ones it skipped, so you can contribute to one language without installing the others. CI runs all three on every pull request, with every language required.

## Changing a code sample

change-size and risk-tier exist in seven languages that must behave identically. To change their behavior, add or edit a case in the sample's `cases.json` first, then change every language version until `check_ports.py` passes. If you cannot write one of the languages, say so in the pull request and someone will help. See [examples/README.md](examples/README.md).

## What changes to the charter require

The text in [charter/carta-motabilis.md](charter/carta-motabilis.md) is the canonical declaration. Tyler Jensen, as author, decides what goes into it. Changes to it go through an amendment proposal, and each accepted change is recorded in [CHANGELOG.md](CHANGELOG.md). Supporting documents in `docs/` change more freely.

## Writing style

- Write for a working engineer who has ten minutes.
- Lead with the point. Give a reason or an example only where the reader would otherwise be stuck.
- Do not present opinion as research. If you cite a study, link it. If you report experience, say whose.
- Do not add ceremonies. A practice in this repository is something a team may choose, with its purpose and cost stated.

## Licensing of contributions

Documents you contribute are licensed under CC BY 4.0. Code you contribute is licensed under MIT. See [LICENSING.md](LICENSING.md).

## Conduct

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
