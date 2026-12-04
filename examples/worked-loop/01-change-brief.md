# Change brief: show last-run status for exports

**Need:** Support staff cannot tell which nightly export failed without reading raw logs. They lose about twenty minutes each time it happens.

**Change:** Show the status of the last run of each export on the existing admin page. No retry button and no history yet.

**Examination:** Unit tests for the status query. Manual check against the last fourteen nights of runs. Ask the two support staff on Friday whether they used it.

**Risk tier:** Low. Read-only, on an internal page.

**What would change our mind:** If support still opens the logs, the status alone is not enough and we look at what they are searching for.

**Owner:** A. Rivera

**AI involvement:** Agent wrote the query and the tests. Owner read both and ran the page against production data.
