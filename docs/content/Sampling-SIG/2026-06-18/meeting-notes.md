## Meeting Notes

### Attendees
- Josh M
- Chris M
- Peter F
- Otmar E

### Agenda
- Some changes to the Composite/Composable Samplers specification, based on OTEP-0250, bringing it closer to the original document.  Please check [https://github.com/open-telemetry/opentelemetry-specification/pull/5161](https://github.com/open-telemetry/opentelemetry-specification/pull/5161).
  - Around late 2025, we added OTEP 250 text into the specification in experimental state. We discovered discrepancies!
    - A few incorrect details, naming issues
    - Missing details e.g., “AnyOf”, “Rate” – for future
  - FYi Chris is working on OTEP 250 support in OTel-Go
- Three collector sampling PRs
  - [Tail sampling threshold](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/48865) (* see topic below)
  - [Trace pruning next PR](https://github.com/open-telemetry/opentelemetry-collector-contrib/pulls?q=is%3Apr+is%3Aopen+pruning+)s
    - Has a way to save outlier traces (“trees”)
    - Sampling within a trace, to give each span independent threshold
    - This is what Otmar’s partial trace sampling paper is about
    - Yes, we can adjust the threshold for spans within a trace.
  - [Honeycomb’s sampler](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/48899)
- Josh’s question is about reservoir sampling
  - Where we use random numbers (“alpha”) for a priority sampling algorithm
  - Where we may want to emit values that did not make the sample policy
  - Concept of “reliable adjusted count” may apply
    - Can we use threshold to convey adjusted count w/o randomness i.e., an omitted randomness value (consistent): No.
    - Because when a threshold is reliable, we assume that randomness value is distributed uniformly between (th, 0xfffffffffffff]
  - For exemplars: choose the exemplar with the highest randomness value
  - For logs without randomness that were sampled? `otel.logging.adjusted_count=1001` or 0
