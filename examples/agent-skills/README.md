# agent-skills

Five sample skills that teach an AI coding agent the procedures behind the charter. Supports [Working with AI agents](../../docs/practices/working-with-ai-agents.md).

A skill is a folder holding a `SKILL.md` file: a name, a description of when to use it, and instructions. An agent that supports skills reads the descriptions up front and loads a skill's instructions only when a task matches. That makes skills the right place for procedures, and leaves the always-loaded instruction file for the short rules that apply to every task. For those rules, see [agent-instructions](../agent-instructions/README.md).

| Skill | Principle | The agent uses it to |
|---|---|---|
| [change-brief](change-brief/SKILL.md) | [I. Begin with a need](../../docs/principles/01-begin-with-a-need.md) | Write the brief before any code: need, change, examination, what would change the team's mind, and one named owner |
| [smallest-useful-change](smallest-useful-change/SKILL.md) | [II. Make the smallest useful change](../../docs/principles/02-make-the-smallest-useful-change.md) | Split work into reviewable steps, agree them, and do only the first |
| [examine-change](examine-change/SKILL.md) | [III. Examine the result](../../docs/principles/03-examine-the-result.md) | Review a change on behavior, architectural fit, and usefulness at a depth matched to risk |
| [owner-handoff](owner-handoff/SKILL.md) | [V. Name the owner](../../docs/principles/05-name-the-owner.md) | Hand a finished change to its owner with what was generated, verified, and not verified |
| [revise-the-method](revise-the-method/SKILL.md) | [VIII. Revise the method](../../docs/principles/08-revise-the-method.md) | Propose one small change to the way of working when a problem keeps recurring |

Each skill stands alone and names no file outside its own folder, so one can be copied without the others.

## What the skills hold in common

They put the charter's division of labor into practice. The agent proposes, produces, and reviews. A person decides.

- No skill lets the agent name itself as owner, approve a change, or merge.
- Each ends with a "Done when" the agent can check, and each of those ends at a person's decision.
- Each asks the agent to report what it did not verify as plainly as what it did.

The briefs and reports the skills produce use the field labels from the [change brief](../../templates/change-brief.md) and [method revision](../../templates/method-revision.md) templates, so [brief-check](../brief-check/README.md) and [revision-due](../revision-due/README.md) can read them.

## To install them

Copy the skill folders you want into the directory your agent loads skills from. For Claude Code that is `.claude/skills/` in a repository, to share them with the team, or `~/.claude/skills/` for yourself.

```sh
mkdir -p .claude/skills
cp -r path/to/loosechange/examples/agent-skills/change-brief .claude/skills/
```

Other agents that support the `SKILL.md` format load them from their own skills directory. Check your agent's documentation for where that is.

Then edit them. Replace the general risk list in `examine-change` with your high-risk paths, and the size figures in `smallest-useful-change` with your team's tripwire.

## Limits

These skills are written from the charter and have not been tuned or measured against a particular agent, model, or codebase. Whether an agent picks the right skill at the right time depends on its description and on the agent, and should be checked by trying real tasks. Treat them as a first draft and [revise them](../../docs/practices/revising-the-method.md) on evidence.

A skill shapes what an agent tends to do. The owner still reads the change.

## Tests

`test_skills.py` checks that each skill's front matter is well formed: a name that matches its folder, and a description within the length limit. It does not test how an agent behaves.

```sh
python examples/agent-skills/test_skills.py
```
