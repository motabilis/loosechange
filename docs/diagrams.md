# Diagrams

Pictures used across the documentation, collected in one place. The SVG files are in [assets/diagrams/](../assets/diagrams/). The Mermaid diagrams render on GitHub and can be copied from the source of this page. All are licensed under [CC BY 4.0](../LICENSING.md).

## The loop

Principles I to IV as a cycle, with principles V to VIII as the conditions around it. Explained in [the loop](practices/the-loop.md).

![The Loose Change loop](../assets/diagrams/loose-change-loop.svg)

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

## Loose and firm

What the charter holds loosely and what it holds firmly. Explained in [the argument](the-argument.md#loose-is-not-lax).

![Held loosely: assumptions. Held firmly: engineering standards.](../assets/diagrams/loose-and-firm.svg)

## The charter poster

The whole [Carta Motabilis](../charter/carta-motabilis.md) as one image.

![The Carta Motabilis poster](../assets/diagrams/charter-poster.svg)

## Values and principles

How the eight principles express the four values.

```mermaid
flowchart LR
    V1(["Useful outcomes"])
    V2(["Flexible assumptions"])
    V3(["Accountable judgment"])
    V4(["Purposeful collaboration"])

    P1["I. Begin with a need"]
    P2["II. Make the smallest useful change"]
    P3["III. Examine the result"]
    P4["IV. Move with the evidence"]
    P5["V. Name the owner"]
    P6["VI. Coordinate with purpose"]
    P7["VII. Respect human capacity"]
    P8["VIII. Revise the method"]

    V1 --- P1
    V1 --- P2
    V1 --- P3
    V2 --- P4
    V2 --- P8
    V3 --- P3
    V3 --- P5
    V3 --- P7
    V4 --- P6
```

## Where the constraint moved

The claim at the center of [the argument](the-argument.md): AI agents make producing code fast and leave the judging steps where they were. The widths below are illustrative, not measured.

```mermaid
flowchart LR
    subgraph Before["Before agents"]
        direction LR
        A1["Decide"] --> A2["Write code<br/>(the slow step)"] --> A3["Examine"] --> A4["Learn"]
    end
    subgraph After["With agents"]
        direction LR
        B1["Decide<br/>(slow)"] --> B2["Write code"] --> B3["Examine<br/>(slow)"] --> B4["Learn<br/>(slow)"]
    end
```

## Ownership with AI

Agents may take part in every stage. Acceptance belongs to a named person. Explained in [working with AI agents](practices/working-with-ai-agents.md).

```mermaid
flowchart LR
    subgraph Agents["Agents may"]
        P1["Propose"] --> P2["Produce"] --> P3["Review"]
    end
    P3 --> G{"Owner understands<br/>and accepts?"}
    G -- no --> P1
    G -- yes --> A["Accepted change<br/>with a named owner"]
```

## Choosing a risk tier

Explained in [review matched to risk](practices/review-and-risk.md).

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

## A sprint and a stream

The difference in shape between batching work into a sprint and running the loop continuously. Explained in [moving from Scrum](guides/moving-from-scrum.md).

```mermaid
gantt
    title Inspection points over two weeks
    dateFormat YYYY-MM-DD
    axisFormat %d
    section Sprint
    Plan            :milestone, 2026-01-05, 0d
    Committed batch :2026-01-05, 10d
    Review          :milestone, 2026-01-16, 0d
    section Loop
    Change 1 :2026-01-05, 1d
    Change 2 :2026-01-06, 2d
    Change 3 :2026-01-08, 1d
    Change 4 :2026-01-09, 1d
    Change 5 :2026-01-12, 2d
    Change 6 :2026-01-14, 1d
    Change 7 :2026-01-15, 2d
```

Each change in the lower row ends with an examination and a decision about what comes next.
