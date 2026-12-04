# III. Examine the result

> We check behavior, architectural fit, and usefulness. We match with testing and review to risk.

## What it means

Every change is examined on three questions.

1. **Behavior.** Does it do what was intended, and nothing harmful besides?
2. **Architectural fit.** Does it belong in this system as designed? Does it follow the structure and conventions, or change them on purpose?
3. **Usefulness.** Did it meet the need it began with?

The second sentence of the principle sets the depth: testing and review are matched to risk. A typo fix and a change to how money moves do not deserve the same scrutiny. Giving every change the maximum wastes attention. Giving every change the minimum is negligence.

## In practice

- Decide how the result will be examined before making the change. Write it in the [change brief](../../templates/change-brief.md).
- Check behavior with tests that would fail if the change were wrong, and by running the thing.
- Check fit by reading the change against the system around it. Code that works but ignores the architecture is a cost passed to the future.
- Check usefulness with the person who had the need, or with a measurement agreed in advance. This check often happens after release, and it is the one most often skipped.
- Sort changes by risk and scale the examination. [Review matched to risk](../practices/review-and-risk.md) gives a working scheme.
- Record what was found when it will affect the next decision. An [evidence note](../../templates/evidence-note.md) is enough.

## Signs it is slipping

- "Done" means merged.
- Tests exist but would pass whether or not the change worked.
- Review comments are about style while structural problems go unmentioned.
- Every change gets the same review regardless of what it touches.
- Nobody goes back to see whether a shipped change helped.

## With AI agents

Agent-written code tends to look right. It compiles, it is tidy, and it comes with tests. That surface polish removes the cues reviewers used to rely on, so examination has to be deliberate.

- Read agent-written tests as closely as the code. An agent asked to make tests pass may write tests that cannot fail.
- Architectural fit is where agents are weakest. An agent sees the files it was shown. It will solve the problem locally and duplicate or contradict what exists elsewhere.
- An agent can be a useful reviewer, and it catches things people miss. Its review is an input. It does not replace the owner's own judgment. See [Name the owner](05-name-the-owner.md).

## Related

- Values: [Useful outcomes](../values.md#useful-outcomes), [Accountable judgment](../values.md#accountable-judgment)
- Feeds: [Move with the evidence](04-move-with-the-evidence.md)
- Depends on: [Respect human capacity](07-respect-human-capacity.md), since examination takes attention.
