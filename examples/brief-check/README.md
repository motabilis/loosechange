# brief-check

Checks that a pull request description says what the charter asks a change to say: the need, the change, how the result will be examined, what would change the team's mind, and exactly one named owner. Supports [Name the owner](../../docs/principles/05-name-the-owner.md) and the [change brief](../../templates/change-brief.md).

```sh
python examples/brief-check/brief_check.py examples/brief-check/brief.example.md
```

```text
Change brief: complete
  Owner: A. Rivera
  Risk tier: Low. Read-only, on an internal page.
```

Run against the unfilled template, it lists what is missing and returns exit status 1:

```text
Change brief: 5 problems
  Need is missing: who has what problem?
  Change is missing: what is the smallest change worth examining?
  Examination is missing: how will behavior, architectural fit, and usefulness be checked?
  What would change our mind is missing: what result would make you change direction, pause, or stop?
  Owner is missing: which one person answers for this change?
```

To check the pull request you are on, with the GitHub CLI:

```sh
gh pr view --json body --jq .body | python examples/brief-check/brief_check.py -
```

## What it checks

| Field | Required | Rule |
|---|---|---|
| Need | yes | Has text |
| Change | yes | Has text |
| Examination | yes | Has text |
| What would change our mind | yes | Has text |
| Owner | yes | One person. A group ("the platform team") or several names are rejected. |
| Risk tier | no | If present, starts with low, medium, or high |
| AI involvement | no | Not checked |

A field is recognized written as bold text, `**Need:**`, or as a heading, `## Need`. HTML comments and placeholders such as "TBD" do not count as text. Only the first occurrence of each field is read.

Exit status is 0 when the brief is complete, 1 when it has problems, and 2 when the input cannot be read.

## Limits

The check sees that a field has words in it. It cannot tell whether the need is real, whether the examination is adequate, or whether the named owner has read the change. Those are the reviewer's questions, and a brief that passes this check has only earned the right to be asked them.

## Tests

```sh
python examples/brief-check/test_brief_check.py
```
