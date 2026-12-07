## Key Topics
- **Write relabel configs:** Michael Burt's draft processor is about 50% slower than his exporter prototype, which is expected given the OTLP-to-Prometheus round trip. The group agreed to proceed with the processor and explore an OTTL-based alternative. Kyle Eckhart will assess how hard it would be to embed Prometheus relabeling in the exporter.
- **Default target-info attributes (server.address, server.port, url.scheme):** The group agreed to drop url.scheme and keep server.address and server.port as "May" attributes, with a config option to disable them in the Prometheus receiver. Discussion covered whether a Prometheus-namespaced alternative like `prometheus.target.address` makes sense long term.
- **LE/quantile label normalization:** Prometheus scrapes normalize labels to 1.0, but the OTLP endpoint emits 1. The group agreed to specify OpenMetrics-style formatting in the compatibility spec and fix the OTLP endpoint behind an experimental flag, then flip it in Prometheus 4.0.
- **Include/exclude in Prometheus 4.0:** The group agreed to align with OTel SDKs and the Collector by adding include/exclude, noting it's a breaking change that needs coordination with the 4.0 lead.
- **Entities and resource model:** David Ashpole updated the entity mapping, which shows entities can be supported without breaking the current resource model. Arve Knudsen proposed an opt-in Prometheus flag that treats all resource attributes as identifying. The group agreed to experiment before any spec language is finalized, and resource-spec MUSTs may need softening before stabilization.

## Action Items
- Michael Burt: Continue refining the processor PR and link it to the exporter branch; prototype an OTTL-based approach and follow up with David Ashpole on GitHub.
- David Ashpole: Review Michael's PR; review the OTTL prototype; pick up the include/exclude change and notify the 4.0 lead; review the LE-normalization fix; and review Arve's entity-related PRs.
- Kyle Eckhart: Research how complex and disruptive embedding Prometheus relabeling in the exporter would be.
- krajo: Create a Prometheus 4.0 issue to check whether the remote-write receiver should normalize LE/quantile labels.
- Arve Knudsen: Finish the draft auto-spec PR (option C.1) and open a PR for the opt-in resource-attributes-as-identifying flag in Prometheus.
- David Ashpole: Soften resource-spec MUSTs before stabilization, if the group proceeds with that approach.
- All: Next meeting is January 8 (no meetings on January 1 or the cancelled late-December sessions).

## Participants
Arthur Sens, Arve Knudsen, David Ashpole, Michael Burt, Kyle Eckhart, krajo
