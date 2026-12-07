## Key Topics
- **Agent name propagation:** Context-scoped attributes don't fit instrumentation needs, so a separate API is needed. PR 689 keeps its current wording, and Trask approved it.
- **Token usage roll-up by agent lineage:** Max proposes tracking the set of invoked ancestor agents under one context key, with roll-up metrics split out per agent. The group debated list-valued metric attributes and cardinality, and agreed the feature should be recommended, not opt-in.
- **Main agent concept:** Proposed as the topmost invoke agent within a process, motivated by multi-team and multi-tenant roll-ups. Overlap with the resource entity attribute is deferred. The plan is to add main agent name as a span and metric attribute propagated via context.
- **Invoke agent server spans and A2A:** A server invoke-agent span could define the local invocation root and main agent, which would address A2A concerns.

## Action Items
- Max: draft a PR for lineage-based token roll-up, and contact Aaron to understand the main agent motivation.
- Max or Liudmila: send a PR adding main agent name to inference metrics and spans (Liudmila offered to send it if Max prefers).
- Max: survey use cases for multiple root agents within one process.
- Liudmila: give feedback to the context-scoped attributes spec that they don't serve instrumentation purposes.
- Trask: clean up the remaining PR feedback later.
- Group: continue the main agent and tool result discussion on Monday.

## Participants
Liudmila Molkova, Mikolaj Knap, Max Ind, Trask Stalnaker
