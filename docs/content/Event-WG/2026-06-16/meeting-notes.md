## Meeting Notes

### Attendees
- Liudmila
- Trask
- Robert

### Agenda
- [https://github.com/open-telemetry/semantic-conventions/issues/1550#issuecomment-4781045859](https://github.com/open-telemetry/semantic-conventions/issues/1550#issuecomment-4781045859)
- When users opt in into logs, should span events be translated to logs?
  - Not a problem
    - But it's an extra work for little benefit
  - Who's making config change
    - Dev (app or dev) - switch via new API
    - Operator: can switch to logs with env var and can convert logs back to span events to normalize if needed
- Python:
- tracer.start_span() as span:
  - raise Exception("boom")
- Results in
  - Span
    - Exception span event
