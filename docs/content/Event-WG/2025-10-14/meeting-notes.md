## Meeting Notes

### Attendees
- Robert
- Trask
- liudmila

### Agenda
- [https://github.com/open-telemetry/opentelemetry-specification/pull/4651](https://github.com/open-telemetry/opentelemetry-specification/pull/4651)
- Can publish blog post any time
- Recording errors
- Stabilize `event.name` attribute - [https://github.com/open-telemetry/semantic-conventions/issues/2913](https://github.com/open-telemetry/semantic-conventions/issues/2913)
  - 3 prototypes?
    - Log4j
    - Logback
    - Go (log processor) - [https://pkg.go.dev/go.opentelemetry.io/otel/sdk/log#example-Processor-EventName](https://pkg.go.dev/go.opentelemetry.io/otel/sdk/log#example-Processor-EventName)
  - User sets [`event.name`](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/registry/attributes/event.md) attribute
    - Used over-the wire
    - bridge should
      - Set top-level EventName top-level ?
        - Java does, go doesn’t
      - Keeps `[event.name](http://event.name)`
    - OTel API/SDK
      - ?
      - Keeps `[event.name](http://event.name)`
    - A processor instead of above
      - go
    - Event schema validation
      - That can be part of convenience API (like EmitXyzEvent)
  - [event.name](http://event.name) -> EventName is breaking
  - User sets [otel.event.name](http://otel.event.name)
    - maybe `otel.event_name`? As this is the field (not nested) in the logs data model? It follows other “otel.” conventions
    - Not blessing it over-the-wire, in semconv, etc - it’s designed for bridges
    - Only for bridges
      - Sets EventName top-level
      - Does not set attribute
    - Related issue: [https://github.com/open-telemetry/semantic-conventions/issues/2597](https://github.com/open-telemetry/semantic-conventions/issues/2597)
