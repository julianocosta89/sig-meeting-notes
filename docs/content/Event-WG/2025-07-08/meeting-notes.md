## Meeting Notes

### Attendees
- Liudmila
- Austin
- Trask
- Robert

### Agenda
- [OTEP: Extending attributes to support complex values #4485](https://github.com/open-telemetry/opentelemetry-specification/pull/4485)
  - Add future possibilities about pointer as a future optimization
- [Add otel.scope.<key> to non-OTLP exporters #2489](https://github.com/open-telemetry/semantic-conventions/pull/2489)
  - It's ok to put instr scope attrs to telemetry item attrs
    - Not ok to do both
    - Instr scope is preferred?
  - Backends are expected to
    - Support querying over instr scope attributes as if they were telemetry items
    - Or store them on telemetry items
