## Meeting Notes

### Attendees
- Josh M (Microsoft)
- Kent Q (Honeycomb)
- Peter F
- Carlos
- Patrick

### Agenda
- [carlos] Retire/deprecate TraceIdRatioBased, create new ProbabilitySampler for OTEP-235 compliant probability sampler. (https://github.com/open-telemetry/opentelemetry-specification/issues/4601)
- [jmacd] Have studied the tailsamplingprocessor config. Interesting topic.
  - “Rule-based with precedence”: mixture of must-sample and must-not-sample rules. Exists a transformation (I think) with combinatorial explosion into OTEP-250 style rules. AND- and OR- combinators observe precedence rules first.
  - Peter: “Must not” sample decisions are suspicious. We worry about the ability to derive metrics from spans.
  - Josh: Can we invert “must not” decisions, make them sampling decisions with an inverse threshold (?) this gets difficult to reason about. “Probably not” is OK.
  - Hypothesis: we can maybe do this, but it’s super complex and users may not like it.
  - Also noted: we have use-cases for limits that block data and for limits that filter and drop data.
