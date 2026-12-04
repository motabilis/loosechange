# review-queue

Reports how much work is waiting for human review, against limits the team has agreed. Supports [Respect human capacity](../../docs/principles/07-respect-human-capacity.md) and [Sustainable pace](../../docs/practices/sustainable-pace.md).

When agents can produce changes faster than people can examine them, the review queue is where the excess collects. This makes the queue visible so the team can act on it: stop starting new work, and review.

```sh
python examples/review-queue/review_queue.py examples/review-queue/prs.example.json --now 2026-12-04T12:00:00Z
```

```text
Review queue: 6 waiting (limit 5)
  oldest: #41 "Show last-run status for exports", open 4 days
  by reviewer: asha 4, ben 1, platform 1, unassigned 1
  waiting on authors after review: 1
Over the per-reviewer limit of 3: asha
The queue is over the limit. Stop starting new work and review.
```

The example file describes an invented repository.

To run it on a real one, with the GitHub CLI:

```sh
gh pr list --state open --limit 200 --json number,title,createdAt,isDraft,reviewDecision,reviewRequests | python examples/review-queue/review_queue.py -
```

## What counts as waiting

A pull request is waiting for review when it is not a draft and has neither been approved nor had changes requested. One with changes requested is waiting on its author and is counted separately. Drafts and approved pull requests are left out.

A pull request with no reviewer requested is counted under `unassigned`. One requested of two people counts once in the total and once for each of them.

## Options

| Option | Default | Meaning |
|---|---|---|
| `--limit` | `5` | Most changes the team lets wait for review |
| `--per-reviewer` | `3` | Most changes waiting on one reviewer |
| `--now` | the current time | ISO 8601 time to measure ages from |
| `--strict` | off | Exit 1 when either limit is exceeded |

Exit status is 0 normally, 1 with `--strict` when a limit is exceeded, and 2 when the input cannot be read.

## Limits

The defaults are placeholders. Set them to what your reviewers can examine properly, and revise them when they stop fitting.

Age is measured from when the pull request was opened, so one that sat as a draft for a week looks older than its wait for review. The count also says nothing about size or risk: six typo fixes and six migrations are both "6 waiting". Read it alongside [change-size](../change-size/README.md) and [risk-tier](../risk-tier/README.md).

## Tests

```sh
python examples/review-queue/test_review_queue.py
```
