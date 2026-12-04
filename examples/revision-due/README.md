# revision-due

Lists the changes a team has made to how it works that are due to be looked at again. Supports [Revise the method](../../docs/principles/08-revise-the-method.md) and [Revising the method](../../docs/practices/revising-the-method.md).

Process changes are easy to adopt and easy to forget. The charter treats a change to the method like any other change: it is examined, and then kept, adjusted, or dropped. This finds the ones nobody went back to.

```sh
python examples/revision-due/revision_due.py examples/revision-due/revisions.example.md --today 2026-12-04
```

```text
Method revisions: 3 open, 1 overdue, 1 closed (as of 2026-12-04)
  overdue 11 days   2026-11-23  Reviews take priority over new work each morning.
  due in 5 days     2026-12-09  Add one line to the agent instructions pointing at the existing dat...
  no review date    ----------  Post the review queue count in the team channel every morning.
Look at each one that is overdue or undated: keep it, adjust it, or drop it.
```

[revisions.example.md](revisions.example.md) is an invented team's log.

## The log it reads

One or more Markdown files in the shape of the [method revision template](../../templates/method-revision.md). A file may hold many revisions.

- Each revision starts at a `**Date:**` line.
- `**Change:**` is shown in the report.
- `**Look again on:**` holds the review date as `YYYY-MM-DD`.
- A revision is closed once its `**Decision:**` line has text. HTML comments do not count.

## Options

| Option | Default | Meaning |
|---|---|---|
| `--today` | today's date | Date to measure from, `YYYY-MM-DD` |
| `--strict` | off | Exit 1 when an open revision is overdue or has no review date |

Exit status is 0 normally, 1 with `--strict` when a revision needs attention, and 2 when a file cannot be read.

## Limits

It reports that a date has passed. Whether the revision helped is for the team to find out, from whatever it wrote under "What we will look at".

## Tests

```sh
python examples/revision-due/test_revision_due.py
```
