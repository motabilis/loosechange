# ceremony-cost

Adds up what a team's recurring meetings cost in person-hours, and points out any that have no stated purpose. Supports [Coordination without ceremony](../../docs/practices/coordination.md) and feeds the [ceremony audit](../../templates/ceremony-audit.md).

```sh
python examples/ceremony-cost/ceremony_cost.py examples/ceremony-cost/meetings.example.json
```

Output for the example file:

```text
Meeting              h/week   h/year  Purpose
------------------  -------  -------  -------
Daily stand-up          8.8      402  Surface blockers
Sprint planning         7.0      322  Agree what to work on next
Backlog refinement      7.0      322  (none stated)
Sprint review           4.5      207  Show stakeholders the result
Retrospective           3.5      161  Improve how the team works
Total                  30.8     1414

No purpose stated: Backlog refinement
```

The example describes an invented seven-person team. Its figures illustrate the arithmetic and are not data about real teams.

## Input

A JSON list. Copy [meetings.example.json](meetings.example.json) and edit it.

| Field | Meaning |
|---|---|
| `name` | What the team calls the meeting |
| `minutes` | Length of one occurrence |
| `people` | How many attend |
| `per_week` | Occurrences per week. Use `0.5` for fortnightly, `0.25` for roughly monthly. |
| `purpose` | Optional. One sentence. Meetings without one are listed at the end. |

`--weeks-per-year` sets the working weeks used for the yearly figure. The default is 46.

Exit status is 0 on success and 2 when the file cannot be loaded.

## Limits

The figure counts time in the room. It leaves out preparation and the cost of interrupting other work, so the real cost is higher. It also says nothing about value. A meeting that costs nine hours a week and prevents a week of rework is cheap.

## Tests

```sh
python examples/ceremony-cost/test_ceremony_cost.py
```
