# VI. Coordinate with purpose

> We share intent, dependencies, and decisions. We meet and call at need. We are never bound to ceremonial tradition.

## What it means

People working on one system have to coordinate. The principle names the three things they must share:

- **Intent.** What each person is trying to achieve and why.
- **Dependencies.** What is waiting on what, and on whom.
- **Decisions.** What has been settled, so it is not re-argued or contradicted.

How these are shared is left open, with one rule: coordination happens when there is a need for it. A meeting is held because something needs the people in the room. It is not held because it is Tuesday.

This is not a rule against meetings. A ten-minute call is often the fastest way to settle a question. It is a rule against meetings whose only justification is that the method prescribes them.

## In practice

- For every recurring meeting, write down its purpose and its cost in person-hours. The [ceremony audit](../../templates/ceremony-audit.md) and the [cost calculator](../../examples/ceremony-cost/README.md) make this quick.
- Ask of each one: if this meeting did not exist, would we invent it today? If not, cancel it and see what breaks. If something breaks, you have found its purpose and can serve it more cheaply.
- Share intent in writing where people will see it: a line in the change brief, a short note in the team channel.
- Make dependencies visible as soon as they are known. A dependency discovered at integration is a coordination failure.
- Record decisions that others will rely on. Use a [decision record](../../templates/decision-record.md) for the ones that are costly to reverse.
- Call a meeting when a question has gone back and forth twice in writing.

More in [Coordination without ceremony](../practices/coordination.md).

## Signs it is slipping

- Meetings where each person reports status to a manager and nobody else listens.
- A meeting that nobody can state the purpose of, which continues anyway.
- Two people discover they have been changing the same thing in incompatible ways.
- Decisions are made in conversation and lost.
- The opposite failure: a team so averse to meetings that a question takes three days in chat when a call would take five minutes.

## With AI agents

Agents raise the need for coordination. One person steering agents can change a large part of a codebase in a day. Two people doing so without sharing intent will collide.

Agents also need the same three things. Written intent, recorded decisions, and documented conventions are what let an agent produce changes that fit. A team that keeps its decisions in people's heads will find its agents contradicting them.

## Related

- Value: [Purposeful collaboration](../values.md#purposeful-collaboration)
- Leans on: [Revise the method](08-revise-the-method.md), since dropping or changing a meeting is a change to the method.
