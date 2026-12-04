## Meeting Notes

### Attendees
- Peter F
- Josh M
- Yuanyuan Z
- Otmar E

### Agenda
- Java OTel SDK to handle W3C Trace Context Level 2 specification Random Trace-Id flag: [https://github.com/open-telemetry/opentelemetry-java/pull/8012](https://github.com/open-telemetry/opentelemetry-java/pull/8012) - please review
  - Small PR! Please review. Reminds me [https://github.com/open-telemetry/opentelemetry-go/pull/5645](https://github.com/open-telemetry/opentelemetry-go/pull/5645)
- FYI: New sampling “pruning” processor [Component donation: Span Pruning Processor · Issue #45654 · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/45654)
  - See note about including TraceState in the group_by function.
  - Josh will review & follow up
- Span metrics [Span Metrics Connector support for extrapolated metrics from tracestate `ot.th` · Issue #45539 · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/45539)
  - Draft PR attached
  - Regex performance is bad!
  - Has stochastic division, uses two attribute values
