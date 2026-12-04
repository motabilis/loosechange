---
name: change-brief
description: Write a change brief before starting a change, stating the need, the smallest change, how the result will be examined, what would change the team's mind, and the one named owner. Use when asked to implement, fix, add, or change something and no brief exists for it yet, or when asked to write or check a change brief or pull request description.
---

# Change brief

Write the brief before any code. It is the agreement the finished change will be judged against.

## Steps

1. **Find the need.** Identify who has what problem. Take it from the request, the linked issue, or the conversation. If none of them says, ask the person who made the request. Do not invent a need.
2. **Choose the smallest change** that would produce a result worth examining. State what it leaves out.
3. **Say how the result will be examined** on three points: behavior (which tests, which manual check), architectural fit (which conventions or decisions it must follow), and usefulness (who will confirm it helped, or what will be measured).
4. **Propose a risk tier**: low, medium, or high. Go by what a mistake would cost, how quickly it would be noticed, and how easily it could be undone. If the repository defines high-risk paths, a change touching one is high.
5. **Say what would change the team's mind**: the result that would mean changing direction, pausing, or stopping.
6. **Leave the owner for a person.** If the request names who will own the change, write that name. Otherwise write `Owner: to be named` and ask. Never name yourself, a team, or more than one person.

## Format

Use these labels exactly, so the brief can be checked by tools.

```markdown
**Need:** <who has what problem, and what would be different for them>

**Change:** <the smallest change; what is out of scope>

**Examination:** <behavior; architectural fit; usefulness>

**Risk tier:** <low | medium | high>. <why>

**What would change our mind:** <the result that would redirect, pause, or stop the work>

**Owner:** <one named person>

**AI involvement:** <fill in when the change is done: what was generated, what the owner verified>
```

Keep it to these seven lines. A brief longer than the change it describes has gone wrong.

## Done when

The brief has every field filled except possibly the owner, the person who asked has seen it, and you have their go-ahead or their correction. Then start the change, and only that change.
