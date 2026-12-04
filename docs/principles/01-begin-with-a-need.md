# I. Begin with a need

> We work with people affected to build what is useful.

## What it means

Every change starts from a problem that an identifiable person has. The person may be a customer, an operator, a teammate, or whoever maintains the code next year. The point is that they can be named and asked.

"Work with" is deliberate. The affected people are sources of evidence throughout the change, not a sign-off at the start.

## In practice

- Before starting, write one sentence: *who* has *what problem*, and what would be different for them if it were solved. This is the first line of a [change brief](../../templates/change-brief.md).
- If nobody can name the affected person, find out before building. If the answer is "nobody", do not build it.
- Talk to the affected people directly where possible. Every relay between them and the person doing the work loses information.
- State needs as problems. "Operators cannot tell which job failed" is a need. "Add a dashboard" is a solution that may or may not meet it.
- Internal needs count. A flaky test that costs the team an hour a day is a need with affected people.

## Signs it is slipping

- Work items describe solutions and nobody can say what problem they solve.
- The team learns what users think only after release, or never.
- Work is started because it is next in the backlog, and the reason it was put there has been forgotten.
- Features ship and nobody checks whether they are used.

## With AI agents

When building is cheap, building things nobody needs is cheap too. An agent will implement any request with equal enthusiasm. The discipline of asking "for whom?" has to come from the people.

A clear statement of need also makes a better instruction for an agent than a list of features. It gives the agent, and the reviewer, a way to judge whether the result is right.

## Related

- Value: [Useful outcomes](../values.md#useful-outcomes)
- Next in the loop: [Make the smallest useful change](02-make-the-smallest-useful-change.md)
- The need is checked again in [Examine the result](03-examine-the-result.md), under usefulness.
