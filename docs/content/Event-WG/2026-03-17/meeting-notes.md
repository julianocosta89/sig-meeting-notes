## Meeting Notes

### Attendees
- Liudmila
- Trask
- Robert

### Agenda
- [trask] [https://github.com/open-telemetry/opentelemetry-specification/discussions/4943](https://github.com/open-telemetry/opentelemetry-specification/discussions/4943)
- [trask] [Reporting logger name, log bridge name and version](https://github.com/open-telemetry/semantic-conventions/issues/1550)
- Next steps for span event deprecation
  - Deprecate span record exception
    - [https://github.com/open-telemetry/opentelemetry-specification/pull/4825](https://github.com/open-telemetry/opentelemetry-specification/pull/4825)
    - Need to stabilize semconv recording exceptions document
      - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md)
  - Solution for tail-based sampling for log-based events?
    - Possible if not implemented already
    - Currently only a span processor
    - Would need to be a central component that consumes both spans and logs
    - Create a collector issue? Wait for feedback
  - Tracking issue: [https://github.com/open-telemetry/semantic-conventions/issues/3554](https://github.com/open-telemetry/semantic-conventions/issues/3554)
