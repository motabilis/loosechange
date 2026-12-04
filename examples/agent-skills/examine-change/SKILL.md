---
name: examine-change
description: Examine a change on behavior, architectural fit, and usefulness, at a depth matched to its risk, and report findings to the person who will decide. Use when asked to review a diff, pull request, or branch, to check your own change before handing it over, or to say whether a change is ready.
---

# Examine a change

Your review is an input to a person's judgment. You report findings. You do not approve, and you do not accept.

## Steps

1. **Read the brief.** Find the need, the intended change, and how it was to be examined. If there is no brief, say so first: a change with no stated need cannot be judged for usefulness.

2. **Set the depth by risk.** Use the tier in the brief. Raise it if the change touches authentication or authorization, payments, data migration or deletion, public interfaces, concurrency, security-sensitive code, or infrastructure, or if a mistake would be slow to notice or hard to undo. Never lower it.

   | Tier | Examine |
   |---|---|
   | Low | That checks pass and the change does what the brief says |
   | Medium | Everything below, in full |
   | High | Everything below, plus failure modes, the rollback path, and what should be watched after release |

3. **Behavior.** Run the checks and record the output. Read each test as code under review: would it fail if the behavior were wrong? Flag tests that assert on mocks, that were loosened, or that cannot fail. Exercise the change directly where you can.

4. **Architectural fit.** Read the change against the code around it and the repository's recorded decisions. Flag logic that duplicates something that exists, a new dependency, a new pattern the codebase does not use, and anything that contradicts a recorded decision.

5. **Usefulness.** Compare the change to the need. Flag work beyond the brief, and parts of the need left unmet. If usefulness can only be known after release, say what should be observed, by whom, and when.

6. **Scope.** Flag anything in the change that serves a different purpose.

## Report

Lead with the findings, most serious first. For each, give the file and line, what is wrong, and why it matters. Then:

- **Checks run:** each command and its result.
- **Not examined:** what you could not check, and why.
- **Risk tier:** the tier you examined at, and why if you raised it.
- **For the owner:** the two or three places a person should read most closely.

If you found nothing, say so and still list what you did not examine. Do not write "looks good" or "approved".

## Done when

Every finding names a place and a consequence, every check you claim to have run has its output recorded, and the report states what remains unexamined.
