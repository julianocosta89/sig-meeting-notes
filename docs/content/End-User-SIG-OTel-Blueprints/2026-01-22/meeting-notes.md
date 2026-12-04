## Meeting Notes

### Attendees
- Dan
- Tiffany
- Alain
- Alexandre
- Neil
- Amine
- Lukasz

### Agenda
- Slack channel: [#otel-blueprints](https://cloud-native.slack.com/archives/C0A844D6ZCH)
- [Neil] I am working on a Blueprint reference implementation. It's super early to share, and I didnt want to join and add myself to the agenda right away,...but its empty at the moment so…
- [Alexandre] Newcomer into Otel, looking to see where I can help
- [Tiffany] Comms SIG is interested in how we plan to create diagrams. Any thoughts?
  - We should pick a tool that’s free and open.
      - OTel website supports Mermaid
      - Whimsical? - is it free?
  - We should aim for consistency in Blueprint diagrams, and hopefully make them easy-ish to update.
  - Reference architectures are meant to be snapshots in time (like a blog post), and they’ll come from end users, so we won’t be prescribing how they create diagrams.
  - The Blueprints template should specify how diagrams should be created.
  - Issue: [https://github.com/open-telemetry/sig-end-user/issues/244](https://github.com/open-telemetry/sig-end-user/issues/244)
- [Dan] Review next actions on board [https://github.com/orgs/open-telemetry/projects/181/views/1](https://github.com/orgs/open-telemetry/projects/181/views/1)
- [Dan] Decide on starting blueprints
  - Ideas
  - Centralised telemetry platform:
      - Challenges to solve:
        - Consistency in SDK config across teams and languages
        - Collector config sprawl across clusters
        - Scalable + reliable ingest pipelines
        - Data optimisation and telemetry governance
  - OTel-based Kubernetes observability:
      - Challenges to solve:
        - Tool and daemonset sprawl
        - Prometheus interop and OTLP support
        - KSM and single points of failure
        - Semconv consistency across multiple signals and layers (i.e. app to infra)
  - Observability in serverless environments:
      - Challenges to solve:
        - Metric aggregation in ephemeral workloads
        - Cold start latency and auto-instrumentation
        - Aggregation/export overhead in latency bound workloads.
        - Context propagation across asynchronous sources
  - Others worth considering: IoT, client-side (incl. exposing Collectors publicly), legacy infra.
- [Alain] given this is otel centric, lots of users are still running things like prom exporters, is it ok to describe that within the blueprints.
- [Alexandre] Do we have any suggestions on the format of the Reference Architecture Template? ([reference](https://github.com/orgs/open-telemetry/projects/181/views/1?pane=issue&itemId=143808940&issue=open-telemetry%7Csig-end-user%7C236))
