# V. Name the owner

> We may use AI to propose, produce, and review. We remain responsible for each accepted change.

## What it means

The principle grants a permission and sets a limit. AI may take part in every stage of a change: suggesting what to do, writing it, and checking it. Responsibility does not transfer. For each change the team accepts, one named person answers for it.

Owning a change means being able to explain what it does and why, vouching that it was examined to the depth its risk called for, and being the person who is asked when it goes wrong.

One name. A change owned by "the team" is owned by nobody when the alarm goes off.

## In practice

- Put the owner's name on the change before it is accepted. The [change brief](../../templates/change-brief.md) has a line for it, and the [brief-check sample](../../examples/brief-check/README.md) reports a brief with no owner or more than one.
- Apply one test before accepting: could the owner explain this change to a colleague without the agent's help? If not, it is not ready, however good it looks.
- The owner need not be the author. A person who reviews and accepts an agent's work owns it. A person who accepts a colleague's work shares in it; the team should decide who is named.
- Say how AI was used when it matters to the reviewer: which parts were generated, and what the owner verified personally.
- Ownership continues after merge. The owner sees the change through to its result. See [Examine the result](03-examine-the-result.md).

## Signs it is slipping

- "The agent did that" is offered as an explanation.
- Changes are approved by people who did not read them.
- An AI review is treated as the review.
- After an incident, nobody can say who decided to accept the change that caused it.
- One person is named owner of more changes than a person can understand.

## With AI agents

This principle exists because of agents. Three points follow from it.

**An agent cannot be accountable.** It does not carry the consequences, and it will not be there to answer for the change next quarter. Accountability needs someone who does and will.

**AI reviewing AI is useful and insufficient.** A second model catches real defects. It also shares blind spots with the first. Use it to make the owner's review better informed.

**Ownership sets the pace.** If each accepted change needs a person who understands it, a team can accept only as much change as its people can understand. That is the intended effect. See [Respect human capacity](07-respect-human-capacity.md).

More in [Working with AI agents](../practices/working-with-ai-agents.md).

## Related

- Value: [Accountable judgment](../values.md#accountable-judgment)
- Leans on: [Make the smallest useful change](02-make-the-smallest-useful-change.md), since only small changes can be owned with understanding.
