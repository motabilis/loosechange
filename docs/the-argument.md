# The argument

**If changing the plan costs more than testing the change, the process is the problem.** That sentence is the test Loose Change applies to any way of working, and most teams running Scrum today fail it.

This page makes the case in four steps: what Agile was for, what Scrum did to it, what AI coding agents changed, and what follows.

## What Agile was for

The Agile Manifesto valued responding to change over following a plan. Its insight was economic. Software requirements are discovered while building, so a method should make discovery cheap and should make acting on a discovery cheap.

That insight has not aged. It is the reason this work is called the *new* Agile and not a replacement for it.

## What Scrum did to it

Scrum gave teams a calendar: a fixed-length sprint, a planning meeting to fill it, a daily meeting to track it, a review and a retrospective to close it. For a team coming from year-long plans, a two-week plan was a real improvement.

The trouble is what the calendar does once it becomes the method.

- **The sprint is a batch.** Work is committed in a block, and a block resists change. A discovery on day three waits for the next planning meeting or forces a negotiation about scope.
- **The ceremonies outlive their purposes.** A daily meeting that once unblocked people becomes a status recital. A retrospective that once changed things becomes a ritual that produces sticky notes.
- **The measures drift from the outcome.** Velocity and story points measure how much estimated work was completed. They say nothing about whether a problem was solved.
- **Compliance replaces judgment.** When the question becomes "are we doing Scrum correctly?", the team has stopped asking whether the work is useful.

Scrum's defenders answer that this is Scrum done badly, and that Scrum is a framework and not a process. In practice it is installed as a process, staffed as a process, and audited as a process. A method has to be judged by what it becomes in ordinary hands.

Hence the subtitle of the book, *Scrum is Dead*. It is deliberately provocative. The serious claim under it is narrower: a calendar of ceremonies is the wrong backbone for software work, and it was becoming wrong before AI agents arrived.

## What AI coding agents changed

Scrum's planning machinery assumes that writing code is the expensive step. Estimation, capacity planning, and sprint commitment all exist to ration developer effort.

AI coding agents break that assumption. An agent can produce a plausible implementation in minutes. The expensive steps are now the ones around the code:

- deciding what is worth building,
- understanding what was produced,
- verifying that it behaves correctly,
- judging whether it fits the architecture,
- learning whether it helped anyone.

All of these are acts of human judgment, and none of them got faster in proportion. Faster production of code puts more pressure on judgment. A team that keeps its old process and adds agents gets a larger pile of unexamined change.

Two consequences follow. First, a two-week plan built on effort estimates rations a resource that is no longer scarce and ignores the one that is. Second, the amount of change a team can responsibly accept is now limited by human attention, which makes pace and ownership first-order engineering concerns.

## What follows

If judgment is the scarce resource, the method should be organized around it.

1. **Work in changes sized for judgment.** A change small enough to understand, test, and review can be judged well. A large one cannot, whoever or whatever wrote it. ([Principle II](principles/02-make-the-smallest-useful-change.md))
2. **Decide the next step from the last result.** With changes this cheap to make, trying something is often faster than debating it. The plan becomes a current best guess that each result is allowed to revise. ([Principle IV](principles/04-move-with-the-evidence.md))
3. **Keep a human answerable for every accepted change.** An agent can propose, produce, and review. It cannot be responsible. ([Principle V](principles/05-name-the-owner.md))
4. **Coordinate when there is something to coordinate.** People still need shared intent and known dependencies. They need them when they need them, which is rarely at 9:15 every morning. ([Principle VI](principles/06-coordinate-with-purpose.md))
5. **Protect the attention that judgment depends on.** ([Principle VII](principles/07-respect-human-capacity.md))
6. **Let the method itself be revised.** ([Principle VIII](principles/08-revise-the-method.md))

## Loose is not lax

The word "loose" applies to assumptions: the plan, the estimate, the design guess, the belief about what users want. Those should be cheap to drop.

It does not apply to testing, ownership, or engineering judgment. Those are what make it safe to hold everything else loosely. A team that moves fast on unexamined changes is not practicing Loose Change. It is accumulating risk.

![What Loose Change holds loosely and what it holds firmly](../assets/diagrams/loose-and-firm.svg)

## Why a charter and not a process

The honest first answer to "what should replace Scrum?" is "nothing". That is not an answer a team can use on Monday. People hold on to Scrum because the alternative on offer is a blank page.

A charter fills the page without re-creating the problem. It states what the team values and how it intends to behave, and leaves the mechanics to the people doing the work. The [Carta Motabilis](../charter/carta-motabilis.md) fits on one page for that reason. Anything a team adds on top is its own choice, with a purpose it can state and a cost it has decided to pay.

The aim is simple to say: make it cheaper to change our minds.

## What this argument does not claim

- It does not claim that every team using Scrum is failing. Some teams have kept the purposes and dropped the ritual. They are already most of the way here.
- It does not claim to rest on studies. It is an argument from the economics of the work and from the author's experience. Teams that test it are asked to [report what happens](../CONTRIBUTING.md).
- It does not claim that AI agents are required. The loop works for a team writing every line by hand. Agents make the case urgent; they did not create it.
