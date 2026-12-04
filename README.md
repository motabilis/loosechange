<p align="center">
  <img src="assets/images/logo.svg" alt="Loose Change coin mark" width="96">
</p>

# Loose Change

**A charter for software development in the Age of AI.**

Loose Change is a way of working built on one discipline: make the smallest useful change, examine the result, and let the evidence decide the next change. Assumptions are held loosely. Engineering standards are held firmly.

It is set out in the [Carta Motabilis](charter/carta-motabilis.md), a one-page declaration of four values and eight principles. This repository holds the charter, the reasoning behind it, working documents a team can copy, and a few small code samples.

Loose Change is a charter. It has no roles, no certified ceremonies, and no calendar. A team that turns it into a rigid process has missed the point; see [anti-patterns](docs/guides/anti-patterns.md).

## The charter in brief

> We hold assumptions loosely and engineering standards firmly. Loose Change keeps work moving through small, useful steps. Evidence guides our next move and keeps our direction open to change.

**Values**

| | |
|---|---|
| **Useful outcomes** | We measure progress by the problems we solve. |
| **Flexible assumptions** | Our plans remain open to correction. |
| **Accountable judgment** | We own the results of human and AI work. |
| **Purposeful collaboration** | We share understanding and move together. |

**Principles**

| | | |
|---|---|---|
| I | [Begin with a need](docs/principles/01-begin-with-a-need.md) | We work with people affected to build what is useful. |
| II | [Make the smallest useful change](docs/principles/02-make-the-smallest-useful-change.md) | We keep it understandable, testable, and reviewable. |
| III | [Examine the result](docs/principles/03-examine-the-result.md) | We check behavior, architectural fit, and usefulness. |
| IV | [Move with the evidence](docs/principles/04-move-with-the-evidence.md) | We change direction, pause, or stop when results warrant it. |
| V | [Name the owner](docs/principles/05-name-the-owner.md) | We remain responsible for each accepted change. |
| VI | [Coordinate with purpose](docs/principles/06-coordinate-with-purpose.md) | We meet and call at need, never by ceremonial tradition. |
| VII | [Respect human capacity](docs/principles/07-respect-human-capacity.md) | We keep a pace within sustainable human bounds. |
| VIII | [Revise the method](docs/principles/08-revise-the-method.md) | We improve how the work gets done when necessary. |

The full text is in [charter/carta-motabilis.md](charter/carta-motabilis.md).

![The Loose Change loop: need, smallest useful change, examine the result, move with the evidence](assets/diagrams/loose-change-loop.svg)

## Why now

AI coding agents make code cheap to write. They do not make it cheap to judge. Every change still has to fit the architecture, survive testing, and solve a problem someone has. A method that batches work into fixed-length plans and schedules its thinking by calendar puts the cost in the wrong place. [The argument](docs/the-argument.md) makes the case in full.

## Where to start

| If you want to | Read |
|---|---|
| Understand the idea in ten minutes | [The argument](docs/the-argument.md), then [the loop](docs/practices/the-loop.md) |
| Try it with your team this week | [Getting started](docs/guides/getting-started.md) |
| Move a team off Scrum | [Moving from Scrum](docs/guides/moving-from-scrum.md) |
| Work with AI coding agents under the charter | [Working with AI agents](docs/practices/working-with-ai-agents.md), then the sample [instructions](examples/agent-instructions/README.md) and [skills](examples/agent-skills/README.md) |
| See the loop in a concrete case | [A worked pass through the loop](examples/worked-loop/README.md) |
| Explain it to the people who fund the work | [For leaders](docs/guides/for-leaders.md) |
| Copy a working document | [templates/](templates/README.md) |
| Present the charter | [The deck and print version](charter/README.md) |

The complete documentation index is in [docs/](docs/README.md).

### Point your AI at it

The repository is written to be read by AI assistants as well as people. Give your assistant the repository URL, or the single-file index at [llms.txt](llms.txt), and ask it questions. Agents working inside the repository should read [AGENTS.md](AGENTS.md) first.

## What is in the repository

```text
charter/      The Carta Motabilis: canonical text, print version, and deck
docs/         The argument, values, principles, practices, and guides
  principles/ One page per principle
  practices/  How the principles show up in daily work
  guides/     Adoption, moving from Scrum, leaders, anti-patterns, FAQ
  book/       Working outline for The New Agile: Loose Change
templates/    Working documents to copy: change brief, evidence note, and more
examples/     Code samples in seven languages, a worked example, agent instructions and skills
assets/       Diagrams and images
scripts/      Repository maintenance scripts
```

## The book

<img src="assets/images/book-cover.webp" alt="Book cover: The New Agile, Loose Change, Scrum is Dead, by Tyler Jensen" width="260" align="right">

*The New Agile: Loose Change* is the book-length version of this argument, with the deliberately provocative subtitle *Scrum is Dead*. It is being written in the open. The [working outline](docs/book/README.md) lives here, and the documents in this repository are its raw material.

<br clear="right">

## Status

This is an early public draft. The charter text is stable enough to use. The supporting documents are opinion and practice notes from the author; they are not yet backed by field data from teams other than the author's. [Field reports](https://github.com/motabilis/loosechange/issues/new?template=field-report.md) from teams that try it are the contribution this project needs most.

## Contributing

Corrections, field reports, and proposed amendments are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. In keeping with the charter, small changes are reviewed faster than large ones.

## License

Copyright © 2026 Tyler Jensen.

- **Documents, diagrams, and images** are licensed under [Creative Commons Attribution 4.0 International](LICENSE-CC-BY-4.0) (CC BY 4.0).
- **Code samples and scripts** are licensed under the [MIT License](LICENSE).

[LICENSING.md](LICENSING.md) says which license covers which files and how to give attribution.
