# Review matched to risk

**Purpose:** spend testing and review effort where a mistake would cost the most, and stop spending it where it would cost little. Supports [Principle III](../principles/03-examine-the-result.md).

## Judging risk

Risk has three parts. Ask all three of a change.

1. **Cost if wrong.** What is the worst realistic outcome? An awkward sentence, a failed build, lost data, lost money, harm to a person?
2. **Detectability.** Would a mistake show up at once, or sit unnoticed for weeks?
3. **Reversibility.** Can it be undone in minutes, or is it permanent once released?

A change that is costly, quiet, and irreversible deserves everything the team has. One that is cheap, loud, and easily undone deserves a glance.

## A working scheme

A three-tier scheme is enough for most teams. The tiers and their contents below are a starting point to edit, not a standard.

| Tier | Typical changes | Examination |
|---|---|---|
| **Low** | Documentation, copy, comments, internal tooling, changes behind a disabled flag | Automated checks pass. Owner self-reviews. Merge. |
| **Medium** | Ordinary feature and fix work in well-tested code | Automated checks pass. One other person reviews for behavior and fit. Owner confirms the result after release. |
| **High** | Authentication and authorization, payments, data migrations, deletion, public interfaces, concurrency, security-sensitive code, infrastructure | Everything in medium, plus: a reviewer who knows the area, tests written to probe the failure modes, a stated rollback plan, and a staged release with someone watching. |

```mermaid
flowchart TD
    A["A change is ready"] --> B{"Could it lose data, money,<br/>access, or trust?"}
    B -- yes --> H["High"]
    B -- no --> C{"Would a mistake be noticed<br/>quickly and undone easily?"}
    C -- no --> H
    C -- yes --> D{"Does it change behavior<br/>users or callers rely on?"}
    D -- yes --> M["Medium"]
    D -- no --> L["Low"]
```

## Setting the tier

- The owner proposes the tier. A reviewer may raise it. Nobody lowers it alone.
- Let paths give a default. A change touching `payments/` starts at high whatever its size. The [risk-tier sample](../../examples/risk-tier/README.md) shows a small lookup that can label pull requests.
- When unsure, go one tier up.

## What review looks for

In the order of the charter's three checks:

1. **Behavior.** Do the tests exercise the change, and would they fail if it were wrong? Has someone run it?
2. **Architectural fit.** Does it follow the system's structure and conventions? Does it duplicate something that exists? Does it add a dependency or a pattern that the team has not chosen?
3. **Usefulness.** Does it address the stated need? Is there a plan to find out?

Style belongs to automated tools. Reviewer attention is too scarce to spend on formatting.

## With AI agents

- The author being an agent does not lower the tier. It may be a reason to raise it for architectural fit.
- Use an agent as a first-pass reviewer at every tier. It is cheap and catches real defects. For medium and high, a person still reviews.
- At the high tier, the reviewer should be able to explain the change without the author or the agent in the room.

## Revising the scheme

When a defect escapes, ask which tier the change was in and whether that tier's examination should have caught it. When reviews feel like a waste, ask whether the tier is too high. Adjust the table. See [Revising the method](revising-the-method.md).

## Cost of this practice

Tiering takes a moment of judgment per change and some upkeep of the path rules. It fails if "low" becomes the default to avoid review. Watch the share of changes in each tier.
