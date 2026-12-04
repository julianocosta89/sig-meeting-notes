## Meeting Notes

### Attendees
- Jamie (Embrace)
- Jason (Splunk)
- Ilia Liferov
- Hanson Ho (Embrace)

### Agenda
- [Jamie] Move propagation/context interfaces to separate module: [https://github.com/open-telemetry/opentelemetry-kotlin/pull/1084](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1084)
  - Java bakes propagators into API by tying implementation
  - Point 3: separate compat/implementation modules? Consensus is to use implementation rather than opentelemetry-java decorators
    - If interface, possible to retrofit retroactively
  - Point 4:
    - Possible to build storage in opentelemetry-java using KMP storage layer
    - Not possible to create propagators without initializing opentelemetry-java SDK
    - Action: Jamie investigate how to set storage on opentelemetry-java SDK to assist this use case, draft PR up for discussion next week
- [Jamie] Crashes reported in OTLP export due to thread-safety problems: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/800](https://github.com/open-telemetry/opentelemetry-kotlin/issues/800)
  - Action: Jamie review withLock usage for thread-safety
  - Check opentelemetry-java implementation?
- [Ilia] FYI - still working on TelemetryExporter backpressure, designed the approach, draft PR coming soon
