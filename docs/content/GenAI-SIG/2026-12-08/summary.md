## Key Topics
- **Collector receiver proposal (Jeff Leva):** Jeff built a prototype collector receiver based on the OCSF specs to capture two attributes, including where collection happens. Trask asked for a reference scenario linked from the PR, favoring a practical approach over requiring every user to instrument manually. Jeff will build out the prototype and show the work.
- **CrewAI instrumentation PR:** Prashant asked whether using an agentic harness to write instrumentation is the right direction. Surya, reviewing Eric's PR for the OpenInference migration, said the overall approach looks good. The PR has two failing jobs, and the group is fine with its size if conformance and VCR-backed tests pass.
- **Spec stabilization progress:** Trask said the stabilization backlog is tracked with a "stabilization wave" label, and the scope remains focused on core items. The team had targeted KubeCon EU for stability, with a possible RC by year end, though that is uncertain. Josh asked about timing relative to QCon EU, and the group estimated mid-March.

## Action Items
- Jeff Leva: Link the collector receiver reference scenario on the PR and share the prototype with the group.
- Eric: Fix the failing jobs on the CrewAI instrumentation PR.
- Surya Teja: Give a final review, approve the CrewAI PR, and work with Lutmila to merge it once tests pass.
- Prashant Srivastava / Eric: Follow up with Surya on Slack if the PR should be split further (for example, per span and metric type).

## Participants
Trask Stalnaker, Josh Bonczkowski, Jeff Leva, Prashant Srivastava, Surya Teja, Leighton Chen
