# Small changes

**Purpose:** keep every change within what one person can understand, test, and review, so that examination is real. Supports [Principle II](../principles/02-make-the-smallest-useful-change.md).

## How small

There is no number that is right for every team. Use the reviewer as the measure: can one person understand the whole change in a single sitting of about half an hour? If not, it is too big.

Line counts are a useful tripwire even though they are a crude one. A team might agree that a change over a few hundred lines needs a sentence explaining why it could not be split. The [change-size sample](../../examples/change-size/README.md) reports size from a git diff and can run in CI as a prompt, not a gate.

## Ways to slice

**By behavior.** Deliver one thing a user or caller can do, end to end, however thin. Then widen it.

**By case.** Handle the common case first. Add the edge cases as their own changes, each with its own tests.

**Mechanical before meaningful.** Renames, moves, and formatting go in a change of their own that alters no behavior. The reviewer can skim it, and the change that follows is small and legible.

**Preparation before use.** Refactor to make the change easy, as one change. Then make the easy change.

**Behind a switch.** Merge incomplete work disabled by a flag. It integrates continuously and is exposed when ready.

**Expand, migrate, contract.** For changes to a schema or an interface: add the new form alongside the old, move the users over, then remove the old. Three small changes that are each safe to release.

## What "useful" excludes

A slice has to produce something that can be examined. These do not qualify on their own:

- a layer of a feature with nothing to call it,
- code that is merged but cannot be run,
- a change whose only test is that it compiles.

When a slice cannot be useful by itself, pair it with the smallest piece that makes it so.

## When a change cannot be small

Some cannot: a generated migration, a dependency upgrade, a vendor drop. Then:

- say so in the description, and say why,
- separate the generated or mechanical part from the part a person decided,
- tell the reviewer where to look hard and what can be skimmed,
- raise the level of testing to cover what review cannot. See [Review matched to risk](review-and-risk.md).

## With AI agents

- Ask for a plan of steps first, then request one step at a time.
- State the scope in the instruction: which files, which behavior, and what is out of scope.
- Reject drive-by changes. If the agent also "tidied" three other files, have it remove them from this change.
- Keep the conversation's context from becoming the change's justification. The description has to stand on its own for a reviewer who was not there.

## Cost of this practice

More changes means more reviews, more merges, and more pipeline runs. That overhead is the price. It is worth paying only if each review is quick and the pipeline is fast. If either is slow, fix that first.
