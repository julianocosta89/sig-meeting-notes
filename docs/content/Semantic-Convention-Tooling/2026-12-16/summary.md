## Key Topics
- **V2 schema RC readiness:** The team plans to cut a release candidate, removing the unstable file format warning, likely by the weekend. Blockers include nested refinement validation, the schema support URL needing to accept manifests (not only archives), and requirement level changes.
- **Refinement of refinements:** Refinements are effectively flattened and validated only against the base signal, so they behave less like inheritance than they appear. The team agreed to disallow refining refinements in the first release and revisit later, with possible namespacing or discriminators.
- **Dependency resolution and name shadowing:** Registries may need full transitive dependency resolution to prevent collisions with upstream definitions. Josh suggested starting restrictive and loosening later. Jeremy described how MCP-based tooling would benefit from full dependency access.
- **Weaver security hardening:** Josh proposed confining template output to the target directory, which is a breaking change. Jeremy confirmed no known users rely on writing outside it. The PR is undrafted for review.
- **Federated schemas and platform release:** The federated schema PR is still open with only two approvals and will move to the SemConv repo. The platform release OTEP appears stalled, and the team discussed moving the BOM/version listing to the OTel website.

## Action Items
- Liudmila: Restrict refinement-of-refinements in the V2 schema and finish the refinement work this week, targeting a release next week.
- Liudmila: Merge the Weaver packages update and send the related PR to GenAI to fix downstream checks.
- Liudmila: Prepare the RC "celebration" PR (marks RC, removes the unstable format warning, keeps the file format warning until stable).
- Josh: Review and approve the schema support URL manifest fix, the Ref Group rejection PR, and the confined output path PR.
- Josh: Resolve comments on the federated schema PR and move it to the SemConv repo.
- Josh: Cut Weaver releases as needed next week, since he is available for OSS work.
- Josh: Update the schema tracking doc and consider implementing federated schema support for Go.
- All: Review open PRs in the Weaver/SemConv repos; Josh's daily review list is roughly 40 PRs.

## Participants
Kalaivani Patel, Josh Suereth, Liudmila Molkova, Jeremy Blythe
