# Change brief: show why an export failed

**Need:** Support staff cannot tell a customer why an export failed without reading raw logs.

**Change:** Beside the status of a failed run, show a failure category (timeout, credentials, source unavailable, other) and the last error line, with secrets and customer data redacted. No retry button and no history.

**Examination:** Unit tests for categorization and for redaction, including error lines that contain tokens and email addresses. A second reviewer reads the redaction code. Check the page against the three failures from last week. Count how often support opens the logs over the next week, and ask them.

**Risk tier:** Medium. Still read-only, but error lines can contain customer data, and a redaction mistake would show it to everyone with access to the admin page.

**What would change our mind:** If support still opens the logs for most failures, the category and error line are not what they need either, and we sit with them through a real failure before building anything else.

**Owner:** A. Rivera

**AI involvement:** Agent wrote the categorization, the redaction, and the tests. Owner read all three and added two redaction tests the agent had not thought of. B. Chen reviewed the redaction code.
