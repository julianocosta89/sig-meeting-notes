## Key Topics
- **Network interface metric and entity PRs:** Antonio proposed a network I/O metric, packet metrics (with unicast/multicast/broadcast, drop reasons, unknown protocols), and an interface entity. Sven and Josh raised concerns that these should fit a broader global entity model, and the group agreed to proceed in parallel while noting the work is experimental.
- **Geo attributes and topology awareness:** Antonio proposed adding geo name ID attributes to source and destination, based on Elastic's ECS approach. Sven said this matches internal practice and suggested geo should be a reusable attribute group. Josh raised topology-aware scheduling and wide-area topology gaps, and it was agreed to continue this in a GitHub issue.
- **SNMP receiver progress and planning:** Log and trap support has been added, with follow-ups for MIB name enrichment and INFORM support. Antonio also described a profile-based approach to mapping OIDs to metrics. Sven proposed a project plan, and Josh is building a multi-router test topology for simulation.
- **Host metrics and system.network:** Braydon said host metrics receiver metrics are moving toward RC, but system.network may be held back. The open question is how to model per-interface metrics under an entity, and he plans to take it to the Entity SIG.

## Action Items
- Sven: Draft a v1 global entity model (network interface, system, relationships) this week.
- Sven: Follow up with Ludmilla to merge the PR blocked by a spellcheck file conflict.
- Sven: Review Antonio's metric and attribute PRs.
- Sven: Update the network SIG project plan with the SNMP receiver roadmap.
- Antonio: Create follow-up GitHub issues for MIB name enrichment and INFORM support, and a tracking ticket for OID-to-metric conversion.
- Antonio: Find the owners of the geo namespace for input.
- Josh: Add topology-awareness examples and input to the GitHub issue.
- Braydon: Ask the host metrics team to hold off on system.network RC, and share Entity SIG outcomes.
- Giuseppe: Review and comment on the pull requests (mentioned, not explicitly assigned).

## Participants
Giuseppe Ognibene, Ewan Smart, Sven Cowart, Antonio Martinez, Josh Halley, Braydon Kains
