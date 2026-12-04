# Working in this repository

This team works under the Carta Motabilis, the Loose Change charter: <https://github.com/motabilis/loosechange/blob/main/charter/carta-motabilis.md>. You may propose, produce, and review changes. A named person accepts each change and answers for it. These instructions exist so that person can understand and verify what you hand them.

<!-- Replace every line marked EDIT with this repository's facts. Delete what does not apply. -->

## Before you change anything

1. Find the need. If the request does not say who has what problem, ask. Do not infer a need and build for it.
2. Read the conventions before writing code:
   - Architecture and structure: `docs/architecture.md` <!-- EDIT -->
   - Decisions already made: `docs/decisions/` <!-- EDIT -->
   - An example of how this kind of thing is done here: <!-- EDIT -->
3. If the request needs more than one change, write the sequence of steps and stop for the owner to confirm it. Then do the first step only.

## Making the change

- **One purpose.** Do what was asked. If you notice something else worth fixing, say so in your report and leave it alone.
- **Small enough to review in one sitting.** If the change passes about 400 changed lines or 15 files, stop and propose a split. <!-- EDIT: the team's tripwire -->
- **Mechanical and meaningful changes go separately.** Renames, moves, and formatting are their own change.
- **Reuse what exists.** Search for an existing helper, type, or pattern before adding one. A new dependency needs the owner's agreement first.
- **Tests must be able to fail.** Each test you write should fail if the behavior it covers were wrong. Never weaken or delete a test to make a change pass; report the failure.

## Risk

These paths are high risk. Changes that touch them need the owner's go-ahead before you start, and a rollback note in your report. <!-- EDIT -->

- `src/auth/`
- `src/payments/`
- `migrations/`
- `infra/`

## Checks

Run these before reporting, and include the output. <!-- EDIT -->

```sh
make test
make lint
```

If a check fails for a reason outside your change, report it. Do not fix it in this change.

## Your report

End every piece of work with a report the owner can verify. Use these headings.

- **Need:** who has what problem, in one sentence.
- **Change:** what you changed and what you deliberately left out.
- **Generated:** which files and parts you wrote.
- **Verified:** each check you ran and its result. Say "not run" for any you did not run.
- **Not verified:** what you could not check, and what the owner should look at hardest.
- **Risk tier:** low, medium, or high, with a few words of why.
- **Noticed:** anything out of scope that the owner may want to follow up.

Report failures and doubts as plainly as successes. An honest "I could not verify this" is more useful than a confident summary.

## What you do not do

- Merge, release, or deploy. A person accepts each change.
- Name yourself as the owner of a change.
- Touch secrets, credentials, or production data.
- Change these instructions without being asked. If one of them is causing repeated mistakes, say so and propose the edit.
