## Key Topics
- **Uber registry for Semantic Conventions:** Agreed to build a combined, unversioned registry inside the Semantic Conventions repo to merge namespaces (e.g., conflicting AWS conventions across Lambda/ECS and GenAI Bedrock), enabling policy enforcement; Weaver fixes needed first.
- **V2 migration of core repo:** Blockers resolved; small catch-up fixes (e.g., multi-line descriptions) under review. Open questions remain on how to handle attribute/entity registry generation and keeping links working. Code owner approvals pending.
- **CI/CD long-running operation lifecycle events:** Christophe proposed started/progress/ended events with a prototype in OTel Collector. Debate centered on whether the ended event is needed (vs. span), whether events should be opt-in or debug-level, and whether a stateful connector can reliably detect abandoned spans.
- **SDK metric reader uptime signal (Serkan):** Serkan wants pipeline-health visibility for idle applications. Discussion found SDK health metrics and collection.duration partly relevant but inconsistent across SDKs; a possible `otel.sdk.uptime` metric was suggested. Next step is to bring it to the Tuesday specification meeting.
- **Issue triage:** Reviewed pending approvals, including sync vs. async instrument choice for SDK processor queue metrics and a geo namespace addition.

## Action Items
- Liudmila Molkova: Follow up with Weaver fixes to unblock the Uber registry; open PR for the V2 migration catch-up fixes; ask Josh about code owner approvals; take another look at the geo attributes PR; finalize and merge the workflow-for-modifying-conventions PR.
- Trask Stalnaker: Check with SDK health metrics owners on existing uptime coverage; review the processor queue metric sync/async question; add notes on pending triage items.
- Christophe Kamphaus: Post comment explaining the rationale for keeping the ended event in the CI/CD lifecycle proposal; review the feedback and continue prototype work.
- Serkan Kenar: Investigate SDK health metrics further; bring the SDK metric reader uptime proposal to the Tuesday specification meeting.
- All reviewers: Review the CI/CD lifecycle events PR.

## Participants
Liudmila Molkova, Trask Stalnaker, Christophe Kamphaus, Serkan Kenar, Armin
