---
name: smallest-useful-change
description: Split a piece of work into a sequence of small changes that can each be understood, tested, and reviewed in one sitting, then do only the first. Use when a request would take more than one purpose, more than a few hundred changed lines, or more than a handful of files, when asked to plan or slice work, or when a change in progress has grown past what one person can review.
---

# Smallest useful change

A change is small enough when one person can understand all of it in one sitting. It is useful when it produces something that can be run, observed, or learned from on its own. Aim for both.

## Steps

1. **State the need** the whole piece of work serves, in one sentence.
2. **List the steps** as separate changes, in the order they should land. For each, give its one purpose and what can be observed once it lands.
3. **Check each step** against these tests and re-slice any that fail:
   - It has one purpose. If its description needs "and" or "also", split it.
   - It can be examined alone: something runs, a test proves a behavior, or a risk is retired.
   - It leaves the system working if the next step never happens.
4. **Show the list to the owner and wait** for agreement before writing code.
5. **Do the first step only.** Report, and stop. Later steps may change once the first result is seen.

## Ways to slice

- **By behavior.** One thing a user or caller can do, end to end, however thin. Avoid slicing by layer: a database change with nothing to call it cannot be examined.
- **By case.** The common case first. Each edge case after it as its own change with its own tests.
- **Mechanical before meaningful.** Renames, moves, and formatting in a change that alters no behavior. The logic change follows, small and legible.
- **Preparation before use.** Refactor to make the change easy. Then make the easy change.
- **Behind a switch.** Merge incomplete work disabled by a flag, so it integrates without being exposed.
- **Expand, migrate, contract.** For a schema or an interface: add the new form beside the old, move the users, remove the old. Three changes, each safe to release.

## While working

- If the change grows past the repository's size limit, or past about 400 changed lines or 15 files where none is set, stop and propose a split.
- If you find something else worth fixing, note it for your report and leave it out of this change.
- If a step cannot be made small, such as a generated migration or a dependency upgrade, say so. Separate the generated part from the part a person decided, and tell the reviewer where to look hard.

## Done when

The owner has an agreed list of steps, the first step is finished and reported, and no later step has been started.
