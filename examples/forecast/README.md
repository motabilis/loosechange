# forecast

Forecasts from how long recent needs took to meet, with the uncertainty showing. Supports [useful outcomes](../../docs/values.md#useful-outcomes) and the guide [for leaders](../../docs/guides/for-leaders.md#forecasting-without-story-points).

It is one answer to "how do we plan without story points?". It estimates no effort. It looks at the time from starting on a need to confirming a useful result, for needs the team has recently finished, and reports the range.

```sh
python examples/forecast/forecast.py examples/forecast/needs.example.csv --today 2026-12-04
```

```text
Based on 11 needs finished between 2026-09-04 and 2026-11-20:
  half took 4 days or fewer
  85% took 11 days or fewer
  the longest took 14 days
A comparable need started on 2026-12-04 has an even chance of being done by 2026-12-08 and an 85% chance by 2026-12-15.
This assumes the next need resembles the recent ones. Check that before relying on it.
In progress: 2 needs. Oldest: "Finance can export by cost center", started 15 days ago. That is longer than 85% of finished needs took. Find out why.
```

[needs.example.csv](needs.example.csv) is invented. Its figures illustrate the arithmetic and are not data about real teams.

## Input

A CSV file with three columns.

| Column | Meaning |
|---|---|
| `need` | The need, in a few words |
| `started` | The date work on it began, `YYYY-MM-DD` |
| `finished` | The date a useful result was confirmed. Leave empty while in progress. |

Record "finished" as the day the people affected had something that worked for them. A merge date measures output and will make the forecast look better than the outcome.

## Options

| Option | Default | Meaning |
|---|---|---|
| `--today` | today's date | Date to forecast from, `YYYY-MM-DD` |
| `--min-sample` | `5` | Fewest finished needs to forecast from. With fewer, it says so and gives no forecast. |

Exit status is 0 on success and 2 when the file cannot be read.

## How the figures are worked out

Durations are calendar days from `started` to `finished`. "Half" and "85%" are nearest-rank percentiles: the shortest duration that at least that share of finished needs came in at or under.

## Limits

The forecast holds only if the next need resembles the recent ones. A need that is larger, riskier, or of a new kind is outside what the history covers, and the honest answer for it is a small first step that reveals the real cost.

Eleven data points are few. Treat the output as a range to plan around and expect it to move as more needs finish. It is a forecast and should not be turned into a commitment or a target.

## Tests

```sh
python examples/forecast/test_forecast.py
```
