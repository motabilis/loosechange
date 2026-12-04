# II. Make the smallest useful change

> We keep it understandable, testable, and reviewable. We deliver, observe, and learn.

## What it means

The unit of work is one change, and it should be as small as it can be while still being worth examining.

**Small** is measured by the reviewer. A change is small enough when one person can understand all of it in one sitting, see how to test it, and give it a real review. Line count is a rough proxy. A 30-line change to concurrency logic may be too big. A 400-line mechanical rename may be fine.

**Useful** means the change produces something to learn from or benefit from: behavior a person can try, a measurement, a risk retired. A change that is small but teaches nothing has only moved text around.

"Deliver, observe, and learn" says the change is not finished when it is merged. It is finished when the team has seen what it did.

## In practice

- Give each change one purpose. If the description needs the word "also", split it.
- Slice by behavior, not by layer. "Users can filter by date" is a change. "Add the database columns for filtering" is a fragment that cannot be examined on its own.
- Separate mechanical changes from meaningful ones. Do the rename in one change and the logic in the next.
- Use flags or other switches so an incomplete feature can ship in small pieces without being exposed.
- Deliver each change as far as you can: to production, to a test environment, to the person with the need. Then look.

More on technique in [Small changes](../practices/small-changes.md).

## Signs it is slipping

- Reviews take days, or are approved in seconds with no comments.
- Changes arrive that touch dozens of files for several unrelated reasons.
- Work stays on a branch for a week "until it is ready".
- The team cannot say what it learned from the last five changes.

## With AI agents

An agent will happily produce a thousand-line change that does six things. The agent is not the constraint. The reviewer is, and a reviewer facing a thousand lines either spends hours or stops reading.

Ask the agent for the smallest step. Have it propose a sequence of changes and take them one at a time. When an agent returns more than was asked for, send the extra back. The [change-size sample](../../examples/change-size/README.md) shows one way to make size visible before review.

## Related

- Value: [Useful outcomes](../values.md#useful-outcomes)
- Leans on: [Begin with a need](01-begin-with-a-need.md), which defines "useful" for this change.
- Makes possible: [Examine the result](03-examine-the-result.md), since only a small change can be examined well.
