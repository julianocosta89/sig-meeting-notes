## Key Topics
- **Lambda logger plugin provider:** Miqueas Herrera's PR adds a logger provider to the plugin API so Lambda customers can force-flush logs and metrics before the function freezes. This avoids a hacky workaround and prevents lost or delayed logs.
- **Vendor-neutral profiler proxy (issue #509):** eftiquar presented a proposal to chain multiple native profilers so that custom profilers can layer changes on top of the OTel profiler. Miqueas sees a possible use case for dynamic instrumentation but raised concerns about overhead, especially in Lambda.
- **Assembly conflict resolution:** Alexey Pukhov is working on resolving dependency conflicts when OTel is instrumented in an application with its own dependencies.
- **Third-party licensing:** Miqueas asked how OTel tracks third-party licensing. Alexey and Rhynier Myburgh noted that dependencies are mostly open source and that shipped assemblies need proper attribution. They believe the process is manual and gated by PR review.

## Action Items
- eftiquar to review Miqueas's logger plugin PR.
- Miqueas to merge the logger plugin PR, pending Matt's availability.
- Miqueas to follow up on the proxy issue (#509) and give it a plus-one; he is interested in a POC to measure overhead.
- Rhynier suggested asking Pyotr about OTel's process for tracking third-party licenses.

## Participants
Miqueas Herrera, eftiquar (cisco-splunk), Alexey Pukhov, Rhynier Myburgh
