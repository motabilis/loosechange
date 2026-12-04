# Evidence note: last-run status for exports

**Date:** 2026-11-13

**Change or experiment:** [Show last-run status for exports](01-change-brief.md)

**What we expected:** Support would look at the admin page when an export failed and would not need the logs.

**What we observed:**

- Behavior: all tests pass. The page matched the last fourteen nights of runs.
- Architectural fit: the agent's first version added a second status enumeration beside the existing one. Removed in review before merge. The merged change reuses the existing run table and enumeration.
- Usefulness: three failures over four nights. Support opened the admin page all three times and then opened the logs all three times. Asked why, both said the same thing: the page says the export failed, and what they tell the customer depends on the cause. A timeout clears on the next run. Expired credentials need the customer to act.

**How sure we are:** Three failures is a small sample. The explanation from support is specific and both people gave it independently, so we trust it more than the count.

**Decision:** Change direction. The change works and does not meet the need, because we stated the need wrongly. Support needs to know why an export failed, in terms they can pass on.

**Next:** Show the failure category and the last error line beside the status. The retry button stays out until something shows it is needed.

**Owner:** A. Rivera
