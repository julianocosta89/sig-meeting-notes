## Meeting Notes

### Attendees
- Josh M.
- Kent Q
- Peter F
- Otmar E

### Agenda
- [https://github.com/open-telemetry/opentelemetry-specification/issues/4601](https://github.com/open-telemetry/opentelemetry-specification/issues/4601) any more thoughts?
  - Discussion about [https://github.com/open-telemetry/opentelemetry-specification/issues/4601#issuecomment-3103421153](https://github.com/open-telemetry/opentelemetry-specification/issues/4601#issuecomment-3103421153)
  - Action: Josh will write up a more detailed response on this thread. [https://github.com/open-telemetry/opentelemetry-specification/issues/4601#issuecomment-3188979079](https://github.com/open-telemetry/opentelemetry-specification/issues/4601#issuecomment-3188979079) [TraceIdRatioBased deprecation plan, "ProbabilitySampler" by jmacd · Pull Request #4627 · open-telemetry/opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification/pull/4627)
- [jmacd] Have studied the tailsamplingprocessor config:
  - Some talk about composite-rate-limited sample: [opentelemetry-collector-contrib/processor/tailsamplingprocessor/README.md at main · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/tailsamplingprocessor/README.md)
  - Peter recommends a two-phase approach: complex rules can shape a stream of spans without considering rate limits.
  - Otmar studied the problem at hand: mixture of rate limits
    - Thought experiment is:
    - Composite rate limited sampler:
      - Spans “A” have 100/sec
      - Spans “B” have 500/sec
  - Action: Josh will meet with Sean Porter tomorrow afternoon.
- [Peter] Has a pull request: $4566
  - Action: Josh will push to the branch one sentence explaining the modification after release. [Add note about PR 4569 after release · open-telemetry/opentelemetry-specification@d189076](https://github.com/open-telemetry/opentelemetry-specification/commit/d1890766b1241cbaa39b4da4cf52de98be190f7f)
