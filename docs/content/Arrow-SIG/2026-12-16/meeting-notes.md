## Meeting Notes

### Attendees
- Laurent Querel (F5)
- Pierre Mariani (Microsoft)
- Albert Lockett (F5)
- Josh MacDonald (Microsoft)
- Jake Dern (F5)
- Aaron Marten (Microsoft)
- Drew Relmas (Microsoft)
- Bhala Ranganathan (Microsoft)
- Swapnil Ashtekar (Microsoft)

### Agenda
- [Triage] [Issue Triage · OTel-Arrow](https://github.com/orgs/open-telemetry/projects/139/views/4)
- [Laurent] Multi-tenancy support
  - What is in scope:
    - Out-of-scope: external controller, shared memory
  - Engine -> Group -> Pipeline
  - CPU isolation
  - Memory isolation
  - Issues and related docs:
    - [Strong telemetry isolation / tenancy across signals (hard vs. soft tenancy) · Issue #4948 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/issues/4948)
    - CPU:
      - [otel-arrow/rust/otap-dataflow/rfcs/0007-hierarchical-cpu-limits.md at main · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/blob/main/rust/otap-dataflow/rfcs/0007-hierarchical-cpu-limits.md)
    - Context:
      - [otel-arrow/rust/otap-dataflow/rfcs/0004-pdata-context.md at main · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/blob/main/rust/otap-dataflow/rfcs/0004-pdata-context.md)
      - [RFC 0006: Context propagation and transfer by jmacd · Pull Request #4421 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/pull/4421)
      - [RFC: Context lookups, edits, and merges by maksmara · Pull Request #4914 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/pull/4914)
    - Memory
      - Much has been done, looking at malloc libraries, per-node “retained” accounting, imagining a per-pipeline limit, and/or why we want our own malloc library. No library will expose their internal state.
      - This is getting complicated! Tracking memory use explicitly–having doubts.
      - Laurent has a proof-of-concept for this. Good balance of complexity, requires engine/malloc coordination instead of node/malloc, gives a way to measure memory per node automatically. Does not require retained-work accounting.
      - Because we own the Rust async runtime, we always know which node is active and responsible for a malloc.
- [Josh] Why I’m blogging: [[blog] images of the dual OTAP/OTLP pipeline by jmacd · Pull Request #5120 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/pull/5120)
- [Jake] [docs: RFC 0012 - Entity Reporting by JakeDern · Pull Request #4798 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/pull/4798/changes)
