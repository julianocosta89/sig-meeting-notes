## Meeting Notes

### Attendees
- Trask
- Liudmila
- Robert

### Agenda
- [trask] [Default severity for exception events](https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/16259/changes#diff-c2f4ce648dd47c21b965387aec350b94b5aad791f0093b746af53e290d418fa4)
  - Global exception handler? What event name to use?
    - `{instrumentation scope name}.exception`
      - Normalized? Lowercase? Special characters? Whitespace
    - `exception`
      - `unhandled.exception`
        - Global crashing exception? fatal
    - Semconv
      - `http.server.request.exception`
      - `http.client.request.exception`
      - Important for future in order to have exception-specific structure
    - Fallback if no other context:
      - Event name:
      - Severity: WARN? ERROR?
- [Liudmila] [https://github.com/open-telemetry/semantic-conventions/pull/3311/](https://github.com/open-telemetry/semantic-conventions/pull/3311/)
- [Robert] in chat: blog post after [https://github.com/open-telemetry/opentelemetry-specification/pull/4430](https://github.com/open-telemetry/opentelemetry-specification/pull/4430)
  - AI Robert volunteers
- [https://github.com/open-telemetry/semantic-conventions/issues/1550](https://github.com/open-telemetry/semantic-conventions/issues/1550)
  - Example
    - Log4j bridge - opentelemetry-log4j-
    - Auto-instrumentation
    - Javaagent/Spring starter - distro
    - Instrumentation
    - Instrument
