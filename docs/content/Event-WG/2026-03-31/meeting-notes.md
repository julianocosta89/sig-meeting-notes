## Meeting Notes

### Attendees
- Liudmila
- Robert
- Trask

### Agenda
- Review [https://github.com/open-telemetry/community/issues/3312](https://github.com/open-telemetry/community/issues/3312)
  - KubeCon feedback on span events
    - Dash0 - [https://www.dash0.com/changelog/span-event-to-log-record-conversion](https://www.dash0.com/changelog/span-event-to-log-record-conversion)
    - Dan Gomez: tail-sampling is not possible anymore
  - Possible to still do it in the collector (according to Dmitry A)
    - Can cover both - logs -> span events and tail sampling
  - Do it in the SDK or collector
    - Much easier to do in the SDK - context is there, no buffering
    - Convert all events to span events
    - Spec: document mapping and declarative config (named processor)
      - Not specific on where (sdk or contrib) - can deprecate it in X years
      - AI: Robert
  - Tail-sampling in the collector supporting logs
    - Brings feature-parity with span events
    - **Let's wait for more feedback before taking any steps**
- Need to stabilize semconv recording exceptions document
  - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md)
  - Start with http, db exceptions
    - This is forced by Java agent instrumentation stability in vNext
  - Then stabilize the principle in the exceptions-logs.md
- [https://github.com/open-telemetry/semantic-conventions/issues/3503](https://github.com/open-telemetry/semantic-conventions/issues/3503)
  - Needed for [https://github.com/open-telemetry/opentelemetry-go/issues/7975](https://github.com/open-telemetry/opentelemetry-go/issues/7975) - wrapping and joining errors is common in Go
  - Java: automatically unwrap well-known junk exceptions
    - Done in the instrumentations, SDK uses the original exceptions
    - Let's recommend it in semconv? MAY / hint
      - [https://github.com/open-telemetry/semantic-conventions/issues/3588](https://github.com/open-telemetry/semantic-conventions/issues/3588)
  - Exception.type | message | stacktrace
    - exception.cause - structured thing
      - List<Cause> {message, type, stacktrace}
      - Stacktrace: list {}
    - exception.suppresed
  - .NET: aggregated with list of inner exceptions
