## Meeting Notes

### Attendees
- Liudmila
- Robert
- Trask

### Agenda
- ✅ SemConv: [Exception / error.type: suggest unwrapping 'junk' exceptions #3588](https://github.com/open-telemetry/semantic-conventions/issues/3588)
  - PR in progress: [https://github.com/open-telemetry/semantic-conventions/pull/3623](https://github.com/open-telemetry/semantic-conventions/pull/3623) (comments need addressing)
- ✅ Spec: [[Logs] Add event to span event bridge #5006](https://github.com/open-telemetry/opentelemetry-specification/pull/5006)
  - Related to deprecating both Span.RecordException and Span.AddEvent
  - Merged.
  - It would be good to have ✅ [https://github.com/open-telemetry/opentelemetry-configuration/pull/588](https://github.com/open-telemetry/opentelemetry-configuration/pull/588)
- Deprecating span events:
  - Blocker: [https://github.com/open-telemetry/semantic-conventions/issues/3554](https://github.com/open-telemetry/semantic-conventions/issues/3554) (semconv exception events)
    - In its turn blocked on prototypes
      - Go proto?
        - Not applicable - no span event today, no stacktrace, nothing to replace
        - Just span status, description, error.type
        - OTel Go only emit log errors via logging bridges e.g.:
          - [https://github.com/open-telemetry/opentelemetry-go-contrib/pull/8775](https://github.com/open-telemetry/opentelemetry-go-contrib/pull/8775)
          - [https://github.com/open-telemetry/opentelemetry-go-contrib/pull/8719](https://github.com/open-telemetry/opentelemetry-go-contrib/pull/8719)
    - Python - Liudmila & AI will do it and seek support from maintainers, not this week
    - Liudmila will ping Cijo to check about Rust and ask python people
