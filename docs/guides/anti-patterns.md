# Anti-patterns

Ways to get Loose Change wrong. Each entry gives what it looks like, why it happens, and the way back.

## Turning the charter into a process

**Looks like:** mandatory templates, a "Loose Change stand-up", compliance checklists, a maturity model, someone whose job is to enforce the charter.

**Why it happens:** organizations know how to install a process and do not know how to adopt a set of values. Templates and meetings are the visible part, so they get copied.

**Way back:** delete anything the team cannot state a purpose for. The charter prescribes no meeting, no document, and no role. Everything in `templates/` and `docs/practices/` is optional.

## Loose standards

**Looks like:** skipped tests, waved-through reviews, and "we are being loose" offered as the reason.

**Why it happens:** the name is misread. "Loose" describes assumptions.

**Way back:** reread the first sentence of the charter. Testing, ownership, and judgment are the firm half. See [loose is not lax](../the-argument.md#loose-is-not-lax).

## The firehose

**Looks like:** agents generating changes faster than anyone can read them. A review queue that only grows. Approvals given to clear the backlog.

**Why it happens:** generation is cheap and feels productive.

**Way back:** limit work at the point of acceptance. Stop generating when the review queue is full. See [Sustainable pace](../practices/sustainable-pace.md).

## The rubber stamp

**Looks like:** a named owner on every change who has not read it.

**Why it happens:** ownership has been reduced to filling in a field.

**Way back:** apply the explanation test. The owner explains the change in their own words before accepting it. See [Name the owner](../principles/05-name-the-owner.md).

## Agents reviewing agents

**Looks like:** an AI review treated as sufficient, with no person examining changes above the lowest risk tier.

**Why it happens:** the AI review is fast, confident, and often right.

**Way back:** treat AI review as an input to the owner's judgment. See [Review matched to risk](../practices/review-and-risk.md).

## Small but useless

**Looks like:** a stream of tiny changes, none of which can be run, observed, or learned from on its own.

**Why it happens:** "small" was optimized and "useful" was forgotten.

**Way back:** slice by behavior. Each change should produce something to examine. See [Small changes](../practices/small-changes.md).

## Evidence theater

**Looks like:** metrics collected, dashboards built, results presented, and the plan never changing.

**Why it happens:** gathering evidence is easier than acting on it, particularly when the plan was promised to someone.

**Way back:** before each change, state what result would alter the plan. Afterwards, check whether it did. See [Move with the evidence](../principles/04-move-with-the-evidence.md).

## Permanent pivot

**Looks like:** direction changing weekly on opinion, mood, or the latest request. Nothing reaches the point of being useful.

**Why it happens:** "open to change" is taken to mean "committed to nothing".

**Way back:** direction changes on evidence. If there is no new evidence, there is no reason to change.

## The need nobody has

**Looks like:** features built because they were easy to generate. No affected person can be named.

**Why it happens:** agents remove the cost that used to make teams ask whether something was worth building.

**Way back:** no change without a sentence naming who has the problem. See [Begin with a need](../principles/01-begin-with-a-need.md).

## Meeting abolition as dogma

**Looks like:** a team proud of having no meetings, where simple questions take days and people do not know each other.

**Why it happens:** the principle against ceremony is read as a principle against talking.

**Way back:** the charter says "we meet and call at need". Some needs are best met by a conversation. See [Coordination without ceremony](../practices/coordination.md).

## Scrum under new names

**Looks like:** the same calendar with new labels. The sprint is now a "cycle". The stand-up is a "sync".

**Why it happens:** the organization changed its vocabulary and kept its habits.

**Way back:** run the [ceremony audit](../../templates/ceremony-audit.md) honestly. Judge each meeting by its purpose and cost, whatever it is called.

## Freedom for the team, no information for anyone else

**Looks like:** a team that changes direction at will and tells nobody. Other teams and stakeholders are repeatedly surprised.

**Why it happens:** dropping the ceremonies also dropped the communication they carried.

**Way back:** sharing intent and decisions is a principle. When direction changes, the people who depend on you hear about it the same day.
