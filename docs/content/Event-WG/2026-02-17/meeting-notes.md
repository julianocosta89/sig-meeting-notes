## Meeting Notes

### Attendees
- Robert
- Trask
- Liudmila

### Agenda
- [Robert] Event body
  - [https://github.com/open-telemetry/semantic-conventions/pull/3343](https://github.com/open-telemetry/semantic-conventions/pull/3343)
  - Stronger recommendation that it only be used for string display message?
- [Robert] Plan steps towards stabilization of [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/recording-errors.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/recording-errors.md) as I think this might be needed for [https://github.com/open-telemetry/opentelemetry-specification/pull/4825](https://github.com/open-telemetry/opentelemetry-specification/pull/4825)
  - Related PR that needs reviews: [https://github.com/open-telemetry/semantic-conventions/pull/3311](https://github.com/open-telemetry/semantic-conventions/pull/3311)
- [Liudmila] requirement levels [https://github.com/open-telemetry/semantic-conventions/issues/3431](https://github.com/open-telemetry/semantic-conventions/issues/3431)
- Spec overview call
  - Exceptions
    - Have PR ready to stabilize semconv exceptions/errors
    - Will have PR to deprecate recordexception as soon as they stabilize
  - Events general
    - Body as string representation
    - TODO [https://github.com/open-telemetry/opentelemetry-specification/issues/4393](https://github.com/open-telemetry/opentelemetry-specification/issues/4393)
    - Plan to deprecate Span addEvent
  - TODO [https://github.com/open-telemetry/opentelemetry-specification/issues/4393](https://github.com/open-telemetry/opentelemetry-specification/issues/4393)
  - TODO [https://github.com/open-telemetry/semantic-conventions/issues/2913](https://github.com/open-telemetry/semantic-conventions/issues/2913)
    - AI Trask to add to Java
  - [https://github.com/open-telemetry/semantic-conventions/issues/1550](https://github.com/open-telemetry/semantic-conventions/issues/1550)
  - [https://github.com/open-telemetry/opentelemetry-specification/issues/4006](https://github.com/open-telemetry/opentelemetry-specification/issues/4006)
    - Single attribute total size limit?
