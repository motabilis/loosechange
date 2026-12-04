# agent-instructions

Sample standing instructions that tell an AI coding agent how to work under the charter in a product repository. Supports [Name the owner](../../docs/principles/05-name-the-owner.md) and [Working with AI agents](../../docs/practices/working-with-ai-agents.md).

The charter says AI may "propose, produce, and review" and that people "remain responsible for each accepted change". These files turn that sentence into rules an agent can follow: take the smallest step, stay in scope, reuse what exists, and end with a report that tells the owner what was generated, what was verified, and what was not.

| File | Copy it to | Read by |
|---|---|---|
| [AGENTS.sample.md](AGENTS.sample.md) | `AGENTS.md` at the root of your repository | Coding agents that follow the AGENTS.md convention |
| [CLAUDE.sample.md](CLAUDE.sample.md) | `CLAUDE.md` at the root of your repository | Claude Code. It imports `AGENTS.md`, so the rules live in one place. |

The files are named `.sample.md` here so that agents working in this repository do not take them for instructions.

## To use them

1. Copy both files to your repository root under their real names.
2. Replace every line marked `EDIT` with your repository's facts: where the architecture notes and decisions live, the high-risk paths, the commands that run your checks, and your change-size tripwire.
3. Delete anything that does not apply. Instructions an agent cannot follow teach it to ignore the rest.
4. Give it one small real task and read the report it produces. Adjust the instructions from what you see.

## Keeping them useful

These instructions are part of the team's method, so [revise them](../../docs/practices/revising-the-method.md) the same way. When an agent keeps making the same mistake, the fix is often one added line. Add it, and check over the next few changes that it worked. Remove lines as readily as you add them: a long instruction file is followed less well than a short one.

The high-risk paths should match the rules your team uses for [risk-tier](../risk-tier/README.md), and the tripwire should match [change-size](../change-size/README.md).

For procedures an agent should load only when a task calls for them, see [agent-skills](../agent-skills/README.md).

## Limits

Instructions shape what an agent tends to do. They do not guarantee it. The owner still reads the change, and the report section exists to make that reading faster, not to replace it.

These samples have been written from the charter and have not been tuned against a particular agent or codebase. Expect to edit them.
