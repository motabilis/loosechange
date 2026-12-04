# A worked pass through the loop

One need followed through [the loop](../../docs/practices/the-loop.md) twice: a change, a result that did not match the plan, a change of direction, a second change, and a decision to stop. The four documents the team wrote along the way are in this directory.

The team, the people, and every figure here are invented. The example shows the shape of the work and is not a report of something that happened.

## The situation

A five-person team maintains a product that runs nightly data exports for customers. Support staff are the people affected: when an export fails, they hear about it from the customer and have to work out what happened.

## First pass

**Need.** Support cannot tell which nightly export failed without reading raw logs, and it costs them about twenty minutes each time.

**Change.** A. Rivera writes a [change brief](01-change-brief.md) for the smallest thing that might help: show the status of each export's last run on the admin page support already uses. A retry button and a run history are named in the brief as out of scope. The brief also says what would change the team's mind: support still opening the logs.

An agent writes the query and the tests. Rivera owns the change.

**Examine.** The [evidence note](02-evidence-note.md) records three checks.

- *Behavior.* The tests pass and the page matches fourteen nights of real runs.
- *Architectural fit.* The agent had added a second status enumeration next to one that already existed. Rivera caught it in review and had it removed before merging.
- *Usefulness.* Over four nights there were three failures. Support used the new page all three times, and then opened the logs all three times anyway.

Rivera asked why. The page says an export failed. What support tells the customer depends on why it failed: a timeout fixes itself on the next run, and expired credentials need the customer to act.

**Decide.** Change direction. The change worked as built and did not meet the need, because the need had been stated wrongly. Support did not need to know *which* export failed. They needed to know *why*, in terms they could pass on.

## Second pass

**Need, restated.** Support cannot tell a customer why an export failed without reading raw logs.

**Change.** The [second brief](03-change-brief.md) adds a failure category and the last error line beside the status. The risk tier goes up from low to medium, because error lines can contain customer data. That brings in a second reviewer and a redaction check, which the first change did not need.

**Examine.** The [second evidence note](04-evidence-note.md): over the following week there were five failures, and support opened the logs for one of them, an error the page could not categorize. Both support staff asked said the page was enough.

**Decide.** Stop. The need is met well enough. The retry button and the run history are not started. Four of the five failures needed the customer to act, so a retry would not have helped, and nobody asked for history. One new need came out of the week, uncategorized errors, and it goes on the list to be weighed against everything else.

## What the example shows

| Principle | Where it appears |
|---|---|
| [Begin with a need](../../docs/principles/01-begin-with-a-need.md) | The need is a sentence about support staff. Talking to them is what corrected it. |
| [Make the smallest useful change](../../docs/principles/02-make-the-smallest-useful-change.md) | Status only, on a page that already existed. Small enough to be wrong cheaply. |
| [Examine the result](../../docs/principles/03-examine-the-result.md) | Behavior and fit were fine. Only the usefulness check found the problem, a week after merge. |
| [Move with the evidence](../../docs/principles/04-move-with-the-evidence.md) | One change of direction and one stop, each decided from an observation named in advance. |
| [Name the owner](../../docs/principles/05-name-the-owner.md) | An agent wrote most of the code. Rivera read it, caught the duplicate, and answered for it. |
| [Coordinate with purpose](../../docs/principles/06-coordinate-with-purpose.md) | The only conversations were with the two support staff, when there was something to ask. |

Two things are worth noticing. The first change was not a failure: it was the cheapest way to find out what the need really was. And the most valuable decision was the last one. A plan drawn up at the start would have included the retry button and the history, and both would have been built.

## The documents

| File | What it is |
|---|---|
| [01-change-brief.md](01-change-brief.md) | Brief for the first change |
| [02-evidence-note.md](02-evidence-note.md) | What was found, and the decision to change direction |
| [03-change-brief.md](03-change-brief.md) | Brief for the second change |
| [04-evidence-note.md](04-evidence-note.md) | What was found, and the decision to stop |

They follow the [change brief](../../templates/change-brief.md) and [evidence note](../../templates/evidence-note.md) templates. Both briefs pass [brief-check](../brief-check/README.md).
