## Key Topics
- **Metrics milestone:** Spec compliance is improving. Remaining items include export after shutdown, the default exponential histogram PR, documenting concurrency safety, and advisory parameters. The target is to finish stable must-haves in January and open the stabilization request in February.
- **Deprecated Jaeger exporter removal:** The group agreed to add a runtime warning and a "to-do for next major version" code comment rather than remove the gem now. Removal would wait for a future major release.
- **SDK 2.0 and versioning:** Discussion covered whether stable metrics and logs warrant a 2.0 release or a 1.x minor release. The group also agreed the API and SDK should not be pinned to exact matching versions, and that minimum API bumps should happen only when new API features are used.
- **Schema URL and instrumentation:** Adding schema URL support to instrumentation base needs a design for how instrumentations set schema URL and attributes on tracers. Schema URL will be handled separately from instrumentation scope attributes.
- **PR hygiene and AI-generated PRs:** The team discussed handling PRs missing the "a human wrote this" checkbox. The consensus was to request a Copilot review with a canned human-engagement comment, hold maintainers to the same template standard, and check Copilot usage limits.

## Action Items
- Kayla: Post a follow-up comment on the Jaeger PR summarizing the deprecation-warning approach.
- Kayla: Summarize the API/SDK version pinning discussion as a follow-up, with Robb also responding.
- Kayla: Fix conflicts on the spec compliance matrix PR and merge it; close the duplicate concurrency issue; assign the schema URL metrics doc work to Hannah via PR comment.
- Kayla: Cut the release now and handle follow-up PRs later; cancel the Dec 22 and Dec 29 meetings.
- Matt: Review the metrics PR this afternoon; resolve merge conflicts on the instrumentation PR after the meeting.
- Hannah: Look into how schema URL should be plumbed through instrumentation base, and hold off on the API bump until that design is settled.
- Robb: Review the testing API draft PR; ask in the CNCF/OTel maintainers Slack about Copilot usage visibility; research the spec and Java's approach to instrumentation scope attributes.
- Xuan: Merge the instrumentation PR once conflicts are fixed, then prepare the release and update the operator image.

## Participants
Kayla Reopelle, Hannah, Robb Kidd, Matt Wear, Xuan Cao
