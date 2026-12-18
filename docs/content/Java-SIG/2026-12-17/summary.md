## Key Topics
- **Renovate and CI reliability:** Renovate hit rate limiting, and the team relies on an auto-rerun workflow that Trask added to shared workflows. A weekly failure report exists, but nobody has reviewed it yet.
- **Function-as-service resource attributes:** A recent merge set attributes to the 1.40 schema, and a pending PR would move to 1.45, which changes the instance ID. Because resource attribute changes are breaking, the team decided to keep the current state. Jay will explore modeling the detector as an entity.
- **AWS resource detector ordering:** The conditional provider doesn't enforce an order, so the EC2 detector can be skipped even though it supplies host attributes. The fix must account for environments like Lambda, where the EC2 metadata call is pointless, and ECS, where the ECS detector should win.
- **Instrumentation 2.x release prep:** A contrib release must come first, then the SDK update PR merges, then the 2.x backports. Many backports fail due to build script changes. Trask suggested using GitHub's AI conflict resolution, and the group discussed branch auto-deletion and cleaning up abandoned branches.

## Action Items
- Jay DeLuca: Experiment with converting the function-as-service detector to produce an entity instead of resource attributes, and research the entity schema direction.
- Trask Stalnaker: Look into AWS resource detector ordering and propose a fix.
- Trask Stalnaker: Clean up abandoned branches in the repo.
- Lauri Tulmin and Trask Stalnaker: Complete the contrib release, merge the SDK update PR, then cut the 2.x instrumentation release with backports.

## Participants
Trask Stalnaker, John Watson, Pranav Sharma, Jason Plumb, Lauri Tulmin, Jay DeLuca
