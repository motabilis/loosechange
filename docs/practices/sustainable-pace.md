# Sustainable pace

**Purpose:** keep the rate of accepted change within what people can understand and verify, over the long run. Supports [Principle VII](../principles/07-respect-human-capacity.md).

## The limiting resource

In a team using AI agents, the supply of code is effectively unlimited. The supply of careful human attention is not. Each accepted change draws on it: someone has to understand the change, verify it, and stand behind it.

Managing pace therefore means managing attention. Three things consume it and are worth watching.

- **Work waiting for review.** Each waiting change is context someone will have to load.
- **Work in progress per person.** Each open thread, including each running agent, takes a share of attention even when idle.
- **Interruptions.** Each one costs the time to get back to depth.

## Practices

**Limit the review queue.** Agree a number. When that many changes are waiting, nobody starts new work until the queue is down. Reviewing a colleague's change takes priority over producing your own. The [review-queue sample](../../examples/review-queue/README.md) reports the count and the load on each reviewer.

**Limit parallel work.** A person steering several agents at once is doing several things at once. Find the number at which your review quality holds, and stay under it.

**Protect deep time.** Keep some part of most days free of meetings and messages. Review of risky changes and design work need it.

**Stop at the end of the day.** Tired review is poor review. A change accepted at the end of a twelve-hour day has not really been examined.

**Keep understanding current.** Rotate who works where. Have people explain parts of the system to each other. If a component has become something only an agent has read, schedule time for a person to learn it.

**Leave slack.** A team planned to full capacity has none left for the unexpected, and the unexpected is routine.

## Reading the signs

Capacity is hard to measure directly. These indirect signs are usually visible:

| Sign | Likely meaning |
|---|---|
| Reviews get faster while changes get larger | Review has become a formality |
| Escaped defects and rework rise | Examination is not keeping up |
| The review queue only grows | Production exceeds capacity to examine |
| Regular late hours | The pace is not sustainable |
| "I am not sure what that part does" becomes common | Understanding of the system is eroding |

When several appear together, slow the rate of accepted change. Do it by producing less, not by reviewing less.

## Talking about capacity

People under-report being overloaded, particularly when the tools make it look as though the work should be easy. Make it normal to say "I cannot give this a proper review today". That statement is a report on the state of the system, and it should be received as one.

## With AI agents

- The pace of the tools is not the pace of the team. The team sets its pace at the point of acceptance.
- Agents can reduce load as well as add to it: summarizing a large change, explaining unfamiliar code, drafting tests for a reviewer to assess. Use them that way.
- Watch for a slow loss of skill. See [Working with AI agents](working-with-ai-agents.md#keeping-the-skill).

## Cost of this practice

Limits mean saying no to work that could have been generated. Some of that work would have been fine. The trade is deliberate: less output, all of it examined.
