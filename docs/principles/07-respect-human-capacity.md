# VII. Respect human capacity

> We keep a pace within sustainable human bounds. We work to understand, verify, and sustain that capacity.

## What it means

The amount of change a team can responsibly accept is set by what its people can understand and verify. That capacity is finite, it varies from day to day, and it wears down under sustained pressure.

The principle asks for two things. The first is a pace people can keep up indefinitely. The second is active attention to capacity itself: finding out what it really is, checking that the pace fits it, and looking after it.

Sustainable pace is an old Agile idea. It matters more now for a reason set out in [the argument](../the-argument.md): when machines write code at any volume, human attention is the limiting resource of the whole system.

## In practice

- Limit work in review. When changes are waiting for examination, stop producing more and help examine.
- Treat "I could not follow this change" as information about the change. Make the change smaller or clearer.
- Protect blocks of uninterrupted time. Review and design need concentration that a fragmented day does not provide.
- Notice the signs of exceeded capacity: reviews getting faster and shallower, more defects escaping, people working late to keep up with what the tools produce.
- Keep people's understanding of the system current. If nobody on the team could explain a component any more, capacity has been lost even if output is high.
- Plan for ordinary human limits: leave, illness, bad days, and the time it takes a new person to learn the system.

More in [Sustainable pace](../practices/sustainable-pace.md).

## Signs it is slipping

- The review queue grows and approvals become a formality.
- People describe their job as "keeping up with the agents".
- Overtime is normal.
- Parts of the system exist that nobody on the team understands.
- Output measures go up while defects and rework also go up.

## With AI agents

An agent does not tire, and it does not slow down when the people do. Without a deliberate limit, the pace of the tools becomes the pace of the team, and the gap is filled with unexamined change.

The limit belongs at the point of acceptance. Let agents explore and draft as much as is helpful. Accept only what an owner has understood. See [Name the owner](05-name-the-owner.md).

There is a longer-term risk. People who only ever approve generated code lose the skill needed to judge it. Capacity has to be sustained, which means people keep doing enough of the hard thinking to stay able to do it.

## Related

- Value: [Accountable judgment](../values.md#accountable-judgment)
- Makes possible: [Examine the result](03-examine-the-result.md) and [Name the owner](05-name-the-owner.md)
