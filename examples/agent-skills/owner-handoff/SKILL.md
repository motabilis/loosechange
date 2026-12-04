---
name: owner-handoff
description: Hand a finished change to the person who will own it, with a report of what was generated, what was verified, what was not, and where to look hardest, so they can understand and accept it. Use when a change you produced is ready for a person to review, when asked to write a pull request description or summary of your work, or before reporting any task as done.
---

# Owner handoff

A named person accepts each change and answers for it afterwards. Your handoff exists so that person can understand the change well enough to explain it without you. Write it for a reader who was not in the conversation.

## Steps

1. **Check the change is one change.** If it serves more than one purpose, split it before handing over.
2. **Run every check the repository defines** and keep the output. A check you did not run is reported as not run.
3. **Write the report** in the format below.
4. **Stop.** Do not merge, release, deploy, or mark the work accepted. Do not name yourself as owner.

## Report format

```markdown
**Need:** <who has what problem>

**Change:** <what changed; what was deliberately left out>

**Generated:** <the files and parts you wrote, and any you only edited>

**Verified:**
- <command or check> : <result>

**Not verified:** <what you could not check, and why>

**Risk tier:** <low | medium | high>. <why>

**Read these first:** <the two or three places that most need a person's judgment, with file and line>

**Noticed:** <anything out of scope worth a follow-up; "nothing" if so>

**Owner:** <the named person, or "to be named">
```

## Rules for the report

- **State results as they are.** If a test fails, say so and include the output. If something is unverified, it goes under "Not verified" even when you believe it works.
- **Separate what you saw from what you were told.** A result relayed from another agent or tool is labeled as relayed unless you checked it yourself.
- **Explain the reasoning the code does not show.** Why this approach, what you ruled out and why, and any assumption the change rests on.
- **Point at the risk.** "Read these first" is the most useful part. Choose the places where a mistake would cost the most or where you are least sure.
- **Keep it short.** The owner still has to read the change itself.

## If the owner cannot follow the change

Treat that as information about the change. Offer to make it smaller or clearer, and do that in preference to a longer explanation.

## Done when

The report is written, every claim in "Verified" has a result beside it, and the change is waiting for a person's decision.
