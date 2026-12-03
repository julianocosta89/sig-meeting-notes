## Key Topics
- GitHub Projects adoption for OTel Arrow issue triage: Drew Relmas proposed replacing label-based triage with a project board (status, priority, triage fields, work streams); he will refine it over December and seek feedback.
- Proposed OTel Arrow technical blog: consensus that a blog is desirable, with challenges around hosting on the OTel site and conflicts with the benchmark publishing pipeline; Gokhan Uslu volunteered to investigate.
- Semantic convention PR stack: Laurent Querel presented a 5-PR stack generating a Weaver-compatible semantic convention registry from internal events and metrics, plus a generated entity-graph catalog and a generated client SDK.
- Performance/conformance check stack: Laurent proposed an xtask "conformance" command using the validation framework to automatically verify properties (live reconfiguration, embedded UI compatibility, config-model compatibility, graceful shutdown) across all nodes.
- Runtime issues: a resource-monitoring/refresh helper issue was judged to overlap with existing work and was reframed as a data-source question; Gokhan Uslu raised CPU-core pooling and draining orphaned durable buffers (quivers) after restarts, with a work coordinator as a possible solution.

## Action Items
- Drew Relmas: refine the GitHub Projects triage board over December, remove redundant triage labels, and gather feedback (via Slack DM).
- Joshua MacDonald: remove the "accepted" label from the resource-monitoring issue and discuss it further.
- Laurent Querel: send the "needs discussion" backlog link to the OTel Arrow maintainers' list; comment on the MaxMind/data-source issue with direction; share the work coordinator PR link with Gokhan Uslu; continue the semantic convention and conformance PR stacks.
- Gokhan Uslu: investigate what it takes to set up the technical blog and comment on feasibility.
- Gokhan Uslu and Aaron Marten: work on a solution for draining orphaned quivers and dynamic CPU pool allocation.
- Ethan (absent): create a GitHub issue for pluggable Arrow representations; maintainers to review it.

## Participants
Joshua MacDonald, Laurent Querel, Drew Relmas, Pierre Mariani, Gokhan Uslu, Aaron Marten
