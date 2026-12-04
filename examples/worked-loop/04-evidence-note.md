# Evidence note: why an export failed

**Date:** 2026-11-24

**Change or experiment:** [Show why an export failed](03-change-brief.md)

**What we expected:** Support would be able to answer the customer from the admin page for most failures.

**What we observed:**

- Behavior: all tests pass. The three failures from the earlier week were categorized correctly. No unredacted token or email address appeared in a week of error lines.
- Architectural fit: categorization lives with the export runner, where the errors are raised. Nothing new on the admin side beyond two columns.
- Usefulness: five failures over seven nights. Support opened the logs for one, which the page had categorized as "other". Both support staff said the page is enough for the rest. Four of the five failures were credentials or source problems that the customer had to fix.

**How sure we are:** Five failures is still a small sample, and one week may not be typical. The direction is clear enough to act on.

**Decision:** Stop. The need is met well enough. The retry button and the run history are not started: a retry would have helped in at most one of five failures, and nobody has asked for history.

**Next:** One new need for the list: failures that land in "other" still send support to the logs. It is weighed against everything else on the list and is not started now.

**Owner:** A. Rivera
