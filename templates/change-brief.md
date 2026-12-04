# Change brief

<!-- Keep this short. For most changes it is the pull request description. Delete any line that does not apply. -->

**Need:** <!-- Who has what problem? What would be different for them? -->

**Change:** <!-- The smallest change that would produce a result worth examining. What is out of scope? -->

**Examination:** <!-- How will behavior, architectural fit, and usefulness be checked? -->

**Risk tier:** <!-- Low, medium, or high, with a few words of why. -->

**What would change our mind:** <!-- The result that would make us change direction, pause, or stop. -->

**Owner:** <!-- One named person. -->

**AI involvement:** <!-- Which parts were generated, and what the owner verified personally. -->

## Example

**Need:** Support staff cannot tell which nightly export failed without reading raw logs. They lose about twenty minutes each time it happens.

**Change:** Show the status of the last run of each export on the existing admin page. No retry button and no history yet.

**Examination:** Unit tests for the status query. Manual check against last night's runs. Ask two support staff on Friday whether they used it.

**Risk tier:** Low. Read-only, on an internal page.

**What would change our mind:** If support still opens the logs, the status alone is not enough and we look at what they are searching for.

**Owner:** A. Rivera

**AI involvement:** Agent wrote the query and the tests. Owner read both and ran the page against production data.
