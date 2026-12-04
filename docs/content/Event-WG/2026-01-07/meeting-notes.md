## Meeting Notes

### Attendees
- Liudmila
- Trask
- Liudmila
- Alex
- Alan
- Robert

### Agenda
- Exceptions, errors, and span events
  - [https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/4430-span-event-api-deprecation-plan.md](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/4430-span-event-api-deprecation-plan.md)
  - [https://github.com/open-telemetry/opentelemetry-specification/pull/4333](https://github.com/open-telemetry/opentelemetry-specification/pull/4333)
  - Semconv
    - Logs: [https://github.com/open-telemetry/semantic-conventions/pull/3228](https://github.com/open-telemetry/semantic-conventions/pull/3228)
    - Error vs exception (closed, not merged) [https://github.com/open-telemetry/semantic-conventions/pull/2296](https://github.com/open-telemetry/semantic-conventions/pull/2296)
- [Deprecate Span Events](https://github.com/open-telemetry/opentelemetry-specification/pull/4333)
  - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-spans.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-spans.md)
    - Deprecate this (after we have agreed on stable path forward, see next bullet)
  - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md)
    - **TODO Need to document severity and event name considerations**
      - **Also something about duplication?**
      - **Severity [liudmila]**
    - Event name
      - Whatever event you have, you can attach exception to it
    - E.g. HTTP database span exceptions
      - error.type = connection_reset_by_peer
      - exception.type = SocketException
      - Event name:
        - span name?
        - Span type?
        - Error.type?
        - Exception.type?
        - “Exception”
        - {span_name} {error/exception.type}
        - {span_name} exception
      - If you don’t have a convention:
        - “Exception”
      - If you do have a convention, e.g. HTTP spans, then we should define the Event name as part of that
  - **TODO Introduce LogRecordBuilder.setException [trask]**
    - exception.type, exception.message, exception.stacktrace
    - Delay serializing to attributes, pass around the Exception objects to processors
  - Change semconv for errors
    - Currently span events
