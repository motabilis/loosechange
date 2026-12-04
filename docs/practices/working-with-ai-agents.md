# Working with AI agents

**Purpose:** get the speed that AI coding agents offer without accepting change that nobody understands. Supports [Principle V](../principles/05-name-the-owner.md) and draws on all of the others.

The charter says AI may "propose, produce, and review", and that people "remain responsible for each accepted change". This page is about working inside both halves of that sentence.

## The division of labor

| Stage | An agent can | A person must |
|---|---|---|
| Need | Summarize feedback, find related issues, draft a problem statement | Confirm the need with the people affected |
| Propose | Suggest approaches, outline steps, point out risks | Choose the approach |
| Produce | Write code, tests, and documentation | Set the scope and keep the change small |
| Review | Check for defects, missing cases, and inconsistencies | Judge behavior, architectural fit, and usefulness |
| Accept | Nothing | Decide, and own the result |

```mermaid
flowchart LR
    subgraph Agents["Agents may"]
        P1["Propose"] --> P2["Produce"] --> P3["Review"]
    end
    P3 --> G{"Owner understands<br/>and accepts?"}
    G -- no --> P1
    G -- yes --> A["Accepted change<br/>with a named owner"]
```

## Instructing an agent

An instruction to an agent is a change brief with a reader who knows nothing else.

- State the need, not only the task. It lets the agent choose sensibly and lets you judge the result.
- State the scope: what to change and what to leave alone.
- Point to the conventions: the architecture notes, the decision records, an example of how this kind of thing is done here.
- Ask for the smallest step. For anything larger, ask for a plan and approve it before any code is written.
- Say how the result will be checked.

Rules that apply to every task belong in the repository's standing instructions. Procedures the agent needs only for some tasks belong in skills. There are samples of both: [agent instructions](../../examples/agent-instructions/README.md) and [agent skills](../../examples/agent-skills/README.md).

## Verifying what comes back

- **Read it.** All of it, at the depth its [risk tier](review-and-risk.md) calls for.
- **Run it.** Passing tests written by the same agent are weak evidence on their own.
- **Read the tests as code under review.** Check that each would fail if the behavior were wrong. Watch for tests that assert on mocks, or that were loosened to pass.
- **Check fit.** Look for logic that duplicates what exists, new dependencies, and patterns the codebase does not use.
- **Check the claims.** If the agent says it verified something, look at the output.
- **Apply the explanation test.** Before accepting, the owner explains the change in their own words. If they cannot, it is not ready.

## Disclosing AI use

Say what a reviewer needs in order to review well: which parts were generated, and what the owner personally verified. A line in the description is enough. The aim is good review. It is not a confession, and it does not shift responsibility.

## Setting the pace

Agents can outproduce any team's ability to examine. Put the limit at acceptance.

- Let agents explore freely. Drafts and experiments that are thrown away cost little.
- Cap what is waiting for human review. When the queue is full, stop generating and start reviewing.
- Do not run more agents in parallel than you can hold in your head. For most people that is a small number.

See [Sustainable pace](sustainable-pace.md).

## Keeping the skill

Judging code depends on being able to write it and on knowing the system. Both fade without use. Teams should make sure people still design, still debug, and still write some of the hard parts by hand, and that newer engineers get that experience too.

## What not to do

- Accept a change because it is large and reviewing it would take too long.
- Let one agent's approval stand in for a person's.
- Name an owner who was not involved, to satisfy a form.
- Give agents authority to merge or release changes above the low risk tier without a person deciding.

## Cost of this practice

Verification takes time, and it will feel slow next to generation. That time is the work. A team that skips it has not gone faster. It has postponed the cost and lost track of where it will fall.
