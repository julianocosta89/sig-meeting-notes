## Meeting Notes

### Attendees
- Peter F
- Josh M
- Carson I
- Yuanyuan

### Agenda
- Welcom Carson.
- Josh reviewed our progress in a doc:
  - [https://drive.google.com/file/d/11XfMdjT9xkrz06oToVyJdBifRswjguLt/view](https://drive.google.com/file/d/11XfMdjT9xkrz06oToVyJdBifRswjguLt/view)
- Yuanyuan: has a spec issue about missing text in [sdk.md](http://sdk.md)
  - [https://github.com/open-telemetry/opentelemetry-specification/pull/5039](https://github.com/open-telemetry/opentelemetry-specification/pull/5039)
  - Discussion about how to interpret “presumed randomness”
    - [https://github.com/open-telemetry/opentelemetry-specification/issues/5035](https://github.com/open-telemetry/opentelemetry-specification/issues/5035) is a proposal, challenging the presumption
    - To avoid changing the spec, we can have SpanToMetrics behave:
      - “th” present: randomness bit set: “**true extrapolated**”. This requires every span in the trace to upgrade to Level 2 (or every span in the parent); includes the case with “rv” present
      - “th” present: randomness bit not set: “**presumed extrapolated**”. This case is “almost certainly” random and we expect correct accounting, but worth distinguishing.
      - “th” not present: randomness don’t care: “**counted**”
    - Currently the cases “true extrapolated” and “presumed extrapolated” are treated the same. This is OK. We can imagine warning the user that W3C Level 2 is not widely used.
    - This makes explicit randomness less useful, in a way.
  - [jmacd] Takeaway:
    - This appears slightly incorrect: [https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/#independent-parentchild-threshold](https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/#independent-parentchild-threshold) *“The independent Parent/Child sampler base cases (i.e., AlwaysOn, TraceIDRatio) cases encode a fixed threshold based on their sampling probability.”* Our plan is to migrate to Composable(RuleBased(Root, ParentThreshold)) etc.
    - SDK specification not missing something about erasing apparently invalid thresholds, it just took a moment for me to remember: [https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/#parent-based-threshold](https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/#parent-based-threshold) in [https://opentelemetry.io/docs/specs/otel/trace/sdk/#composableparentthreshold](https://opentelemetry.io/docs/specs/otel/trace/sdk/#composableparentthreshold)
    - There may be some supplemental guidance about when and how to conceal randomness information missing, like if you’re flipping a coin to make a consistent probability sampling decision, you should not set an explicit randomness value after the fact, maybe.
