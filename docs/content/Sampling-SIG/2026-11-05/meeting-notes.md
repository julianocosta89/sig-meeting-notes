## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Peter Findeisen (Cisco)
- Chris M (Grafana Labs)
- Juan Vega (New Relic)
- Otmar Ertl (DynaTrace)

### Agenda
- Rust probability sampler work merged!
  - [feat(sdk): add standalone ProbabilitySampler by darkraider01 · Pull Request #3817 · open-telemetry/opentelemetry-rust](https://github.com/open-telemetry/opentelemetry-rust/pull/3817)
- (Chris) what to do about trace state for restored traces
  - A span or trace is not selected by a sampler but stored for later or lazy evaluation; later, it is retrieved on demand and sent to storage. Do we have (or want) a way to indicate zero-adjusted-count.
    - Are storage systems required to deduplicate for this mechanism to work?
    - What would this feature look like in a tail sampler? An attribute “dont_count_me”, which means approximately “no threshold is known”. or `sampling.priority=1` e.g., `tracestate: ot=zc` for zero count (exclusive with `th`)?
    - [Add zc sub-key to OpenTelemetry TraceState to mark spans with zero adjusted count · Issue #5407 · open-telemetry/opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification/issues/5407)
- [OTEP: Span-derived metrics by srprash · Pull Request #5377 · open-telemetry/opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification/pull/5377)
  - Request is to generate metrics directly from span instrumentation
  - Josh thinks a semantic convention is appropriate so that metrics derived from sampled spans in Collector’s `span_metrics` connector have expected value equal to metrics derived from span instrumentation in an SDK.
