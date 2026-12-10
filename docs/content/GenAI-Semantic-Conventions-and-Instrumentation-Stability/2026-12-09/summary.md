## Key Topics
- **GenAI stabilization timeline:** Target for stable moved to around KubeCon EU (mid-March) from the earlier November target. The RC slipped past end of year, and a 0.1 release was already tagged. Remaining PRs and issues are still being evaluated for scope.
- **Main agent name attribute:** A draft PR proposes a main agent name, which would let metrics drop the root attribute. ADK's Runner needs a name, since it currently emits the invoke agent span. The group agreed on the main agent approach over agent lineage because of aggregation and cardinality concerns. The term "main agent" stays local to a process, and the super-main-agent concept is reserved for a future propagated version.
- **Entities and multi-tenancy:** Resource-level entity attributes don't cover stamping inference calls. Context-scoped entities would be needed, but they are not implemented in any SDK yet. The team will proceed with manual attributes in the meantime.
- **Completion hook offloading:** Dylan proposed an underscore-ref equivalent inside message parts for large arguments, such as tool call arguments, instead of reusing URI parts. Deduplication via content hashing was discussed. The group agreed this is not needed for stabilization and can be handled in regular meetings.

## Action Items
- Aaron Abbott: Find and share the multi-tenancy/entities OTEP and post an alternative-entities note on the main agent PR.
- Dylan Russell: Raise the completion hook offloading proposal in the Wednesday meeting.
- Max Ind: Continue the main agent name draft PR, including the ADK runner naming.
- Trask Stalnaker: Continue labeling PRs and issues for stabilization scope.

## Participants
Max Ind, Mikolaj Knap, Trask Stalnaker, Dylan Russell, Aaron Abbott
