# Coordination without ceremony

**Purpose:** make sure people share intent, dependencies, and decisions, at the lowest cost that works. Supports [Principle VI](../principles/06-coordinate-with-purpose.md).

## Start from what must be shared

The charter names three things. For each, the question is how the team will know it, and whether a meeting is the cheapest way.

| To share | Cheapest form that usually works | Meet when |
|---|---|---|
| **Intent**: what I am doing and why | A line in the change brief or the team channel when work starts | Two people's intents conflict, or the direction is in question |
| **Dependencies**: what waits on what | A visible note the moment the dependency is known, addressed to the person depended on | A dependency is blocked or disputed |
| **Decisions**: what has been settled | A short written record where the team will find it | The decision is contested, or costly to reverse |

## Auditing the meetings you have

Do this once when adopting the charter and again whenever the calendar feels heavy. The [ceremony audit template](../../templates/ceremony-audit.md) holds the result.

1. List every recurring meeting.
2. For each, write its purpose in one sentence. If nobody can, that is the finding.
3. Work out its cost in person-hours per week. The [cost calculator](../../examples/ceremony-cost/README.md) does the arithmetic.
4. Ask whether the purpose is being served, and whether something cheaper would serve it.
5. Decide: keep, change, replace, or drop. Treat each decision as a [method revision](revising-the-method.md) with a date to look again.

Dropping a meeting is an experiment. If something breaks, the meeting had a purpose that the audit missed. Now it is known, and it can be served deliberately.

## Meetings that earn their place

A meeting is the right tool when:

- a question has gone back and forth in writing without converging,
- a decision needs several people's judgment at once,
- something has gone wrong and people need to act together quickly,
- people who work apart need to know each other well enough to disagree usefully.

For those, a few habits keep the cost down. Invite the people the purpose needs and nobody else. State the purpose in the invitation. End when the purpose is met. Write down what was decided.

## Coordinating across teams

Other teams cannot see inside your loop. They need to know what to expect from you and when it changes.

- Publish intent at the level others depend on: what you are working toward and what you have stopped.
- Treat interfaces between teams as high-risk changes. See [Review matched to risk](review-and-risk.md).
- When your direction changes because of evidence, tell the teams that depend on you the same day.
- If another team runs on a fixed cadence, meet them at their boundary. Your internal method does not have to match theirs.

## With AI agents

Agents make written coordination more valuable, since the same documents coordinate the people and inform the agents. A decision record that tells a colleague why the team chose one design also keeps an agent from undoing it.

Agents also make collisions more likely, because one person can now touch much more of the system in a day. Share intent before starting a broad change.

## Cost of this practice

Writing things down takes effort, and written updates can pile up unread just as meetings can. Apply the same audit to documents and channels: if nobody would miss it, stop producing it.
