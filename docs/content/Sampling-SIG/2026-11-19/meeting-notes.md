## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Peter Findeisen (Cisco)
- Otmar Ertl (DynaTrace)
- David Ashpole (Google)
- Robb Kidd (Honeycomb) - late arriving ~~span~~ attendee

### Agenda
- Stabilize Consistent Probability Sampling?
  - Josh will follow up
- Telemetry policies (w/ David Ashpole)
  - SpanSamplingPolicy
    - [https://github.com/open-telemetry/opentelemetry-proto/pull/865](https://github.com/open-telemetry/opentelemetry-proto/pull/865)
  - [opentelemetry-specification/oteps/4738-telemetry-policy.md at main · open-telemetry/opentelemetry-specification · GitHub](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/4738-telemetry-policy.md)
    - Consider a case user wants “100% of errors sampled and 10% of spans”, except we do not know the error state up front.
    - Conclusion: We should consider this to be 10% sampling (with proper propagation), but we should allow (e.g. as part of span filter) exporting a span that was not sampled.
    - There is already a way to set the count to zero so non-sampled spans don’t count towards metrics. [Add zc sub-key to OpenTelemetry TraceState to mark spans with zero adjusted count · Issue #5407 · open-telemetry/opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification/issues/5407)
    - [Let SDKs export all the spans regardless of their sampled flag · Issue #2986 · open-telemetry/opentelemetry-specification · GitHub](https://github.com/open-telemetry/opentelemetry-specification/issues/2986)
    - Note: It is safer to propagate context that says something wasn’t sampled, and then later preserve a span than to propagate context that
- Span “priority”, “verbosity”, “level” settings: how does a user configure and control which spans are selected. (Text below).
  - The big problem we see is that an unsampled span is not “transparent”, in other words we need a way to ensure that missed spans do not break ancestry relations.
  - Previously, we’ve proposed somehow to propagate the number of skips, i.e, how may parents we passed through w/o creating a span
  - Proposal: Keep the span ID of the closest (or last) parent for propagation. E.g., to add a tracestate field indicating
  - What should the API look like? An enum (e.g. Debug, Info, etc with an implied rate)? A relative sampling rate?
