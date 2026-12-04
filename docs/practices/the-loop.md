# The loop

Principles I to IV of the [charter](../../charter/carta-motabilis.md) form a loop. Every change passes through it, and so does every revision to the way the team works.

![The Loose Change loop](../../assets/diagrams/loose-change-loop.svg)

```mermaid
flowchart LR
    N["I. Begin with a need"] --> C["II. Make the smallest<br/>useful change"]
    C --> E["III. Examine the result"]
    E --> D{"IV. Move with<br/>the evidence"}
    D -- continue --> C
    D -- change direction --> N
    D -- pause --> P["Learn or unblock"]
    P --> N
    D -- stop --> S["Done, or not worth doing"]
```

## One pass

1. **Need.** Name who has what problem. One sentence.
2. **Change.** Make the least change that would produce a result worth looking at. Say in advance how you will examine it and what would change your mind.
3. **Examine.** Check behavior, architectural fit, and usefulness, to the depth the risk calls for.
4. **Decide.** Continue, change direction, pause, or stop.

[A worked pass through the loop](../../examples/worked-loop/README.md) follows one invented need through these four steps twice.

A pass can take an hour or a few days. If it regularly takes longer than that, the changes are too big.

## What the loop replaces

The loop does the job a sprint was meant to do: it bounds a piece of work and forces a moment of inspection. It differs in two ways. The boundary is set by the work, so inspection happens when there is something to inspect. And the decision at the end is real, because the next step has not already been committed.

## What surrounds the loop

Four conditions keep it from degrading. They are principles V to VIII.

| Condition | Without it |
|---|---|
| [A named owner](../principles/05-name-the-owner.md) | Changes are accepted that nobody understands. |
| [Purposeful coordination](../principles/06-coordinate-with-purpose.md) | Loops run by different people collide. |
| [Respect for capacity](../principles/07-respect-human-capacity.md) | Examination becomes a formality. |
| [A revisable method](../principles/08-revise-the-method.md) | The loop hardens into a ritual. |

## Loops inside loops

The same shape applies at different scales. A feature is a sequence of changes, and after each one the team asks whether the feature is still the right thing to be building. A quarter's direction is a sequence of features, examined the same way. The larger loops move slower, and they are allowed to be redirected by what the smaller ones find.

## Keeping it light

The loop needs very little written down. For most changes, a [change brief](../../templates/change-brief.md) of four or five lines in the pull request description is the whole record. Write more only when someone later will need it.
