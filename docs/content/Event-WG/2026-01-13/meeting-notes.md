## Meeting Notes

### Agenda
- Exceptions, errors, and span events
  - [Add optional Exception parameter to Emit LogRecord #4824](https://github.com/open-telemetry/opentelemetry-specification/pull/4824)
  - [Update exception recording guidelines to not use span events #3256](https://github.com/open-telemetry/semantic-conventions/pull/3256)
  - TODO from prev SIG meetings regarding [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md) (event name and severity)
- AI on Liudmila: Severity: extract from otep and contribute to semconv into exception-logs with development status
- Deprecate error.message?
  - Log body is the message and severity says if it’s an error?
  - Event dashboard
    - Timestamp
    - Severity
    - (Maybe scope name)
    - Event name
    - (Maybe error.type)
    - Body (makes sense for logs dashboard but not for events)
      - Event body could be human readable summary (optional)
  - AI on Liudmila: send PR with proposal, gather feedback from FF
- PTAL [https://github.com/open-telemetry/semantic-conventions/pull/3256#discussion_r2682978549](https://github.com/open-telemetry/semantic-conventions/pull/3256#discussion_r2682978549) (I may be overthinking)
