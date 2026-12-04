## Key Topics
- **Upcoming schedule:** Meetings on Dec 24 and Dec 31 are likely canceled due to the holiday shutdown; the group resumes Dec 7.
- **Conference attendance:** Discussion of mobile/client-side representation at OpenTelemetry events (Observability Day, Unplugged, KubeCon). Ben and Hanson note the value of hallway networking and proposal submissions; New Orleans is the next US event.
- **Release planning and 2.0 milestone:** Last release was 1.90, and no rush for another before year-end. Kotlin dependency bump (2.5) broke the build because 2.0 is no longer supported. Team proposes raising the minimum Kotlin runtime to 2.2, which requires a major version bump under the project's versioning doc. Hanson proposes a thin 2.0 release soon and a 3.0 in spring for larger breaking changes. Jason creates a 3.0 milestone and asks members to review the 2.0 milestone.
- **Removing Java instrumentation dependencies:** Options include dropping the instrumenter/extended instrumentation API and the upstream Java instrumentation dependency. Only a few usages exist (OkHttp, HttpURLConnection, disk persistence). Jason will open an issue to experiment with severing the dependency.
- **Adoption metrics:** Ben asked about real-world usage numbers. Google's tracking requires high volume, so data is unavailable. Options include Sonatype stats and third-party APK analysis tools.

## Action Items
- Jason: Open a separate issue to experiment with removing the upstream Java instrumentation dependency.
- Jason: Create a 3.0 milestone and check whether Sonatype stats can provide usage numbers.
- Jamie: Consolidate the duplicate min-version/Kotlin PRs and link them.
- Everyone: Review the 2.0 milestone and come prepared to discuss at the next meeting.
- Hanson: Comment on the instrumentation metadata PRs with Weaver suggestions.
- Vishwan: Check whether recent session-related PRs made it into release 1.90.
- Ben and Martin: Coordinate on the Unplugged mobile/client session.

## Participants
Jason Plumb, Vishwan Aranha, Ben Joseph, Hanson Ho, Jamie Lynch, Yash Raghubanshi
