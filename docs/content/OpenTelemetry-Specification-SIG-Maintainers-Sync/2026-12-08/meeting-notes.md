## Meeting Notes

### Attendees
- Jack Berg (Grafana Labs)
- Robert Pająk (Splunk) - first 30min
- Matt Wear (Dash0)
- [Florian Lehner](mailto:florian.lehner@datadoghq.com) (Datadog)
- Tyler Yahn (Splunk)
- Jason (Splunk)
- David Ashpole (Google)

### Agenda
- [Robert, 5 min] [Allow public fixes for vulnerabilities below High severity #362](https://github.com/open-telemetry/sig-security/pull/362)
  - [Robert] I am especially looking for constructive disagreement or feedback if something is not clear
- [Robert, 5 min] PTAL [[chore] Clarify SDK maintenance during API long-term support #5500](https://github.com/open-telemetry/opentelemetry-specification/pull/5500)
  - [Robert] Releasing new API must never be taken lightly.
- [carlos, 5 min] Please review Trace Continuation Strategy: [https://github.com/open-telemetry/opentelemetry-specification/pull/5055](https://github.com/open-telemetry/opentelemetry-specification/pull/5055)
  - Trust boundaries (webhooks, third-party APIs, SaaS customer vs. internal traces, etc) may need to have their propagation reset or use the propagated context as a Link, rather than a direct Span.
  - New component called Decider, similar to Sampler: you return a decision: continue, continue with link only, continue without propagation.
  - Only Traces and Baggage supported at this time.
  - Important point: Tracer.apply_egress_continuation is a new abstract method on the API's Tracer. Potential polemical take.
- [dashpole] (default) Attributes instrument advisory parameter vs dynamic attributes:
  - [https://github.com/open-telemetry/opentelemetry-specification/issues/5494](https://github.com/open-telemetry/opentelemetry-specification/issues/5494)
