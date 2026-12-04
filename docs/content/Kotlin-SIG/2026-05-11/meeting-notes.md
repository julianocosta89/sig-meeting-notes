## Meeting Notes

### Attendees
- Jamie (Embrace)
- Hanson Ho (Embrace)
- Jason Plumb (Splunk)

### Agenda
- Attributes/Baggage API
  - Carlos confirmed that (4+5) is ok current behavior
  - opentelemetry-java implementation for AnyValue: [https://github.com/open-telemetry/opentelemetry-java/blob/main/api/all/src/main/java/io/opentelemetry/api/common/AttributeKey.java#L87](https://github.com/open-telemetry/opentelemetry-java/blob/main/api/all/src/main/java/io/opentelemetry/api/common/AttributeKey.java#L87)
  - Action: Add task to create AnyValue function signature
    - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/499](https://github.com/open-telemetry/opentelemetry-kotlin/issues/499)
  - 6/7/8 ok after discussion (no objections yet)
  - Baggage/Propagators implementation in place, Carlos can review when time
- Context propagation
  - Global vs thread-local implementations exist, global is default right now
  - Java has similar problems with lightweight virtual threads
    - Related java issue [https://github.com/open-telemetry/opentelemetry-java/issues/8002](https://github.com/open-telemetry/opentelemetry-java/issues/8002)
  - Action: Hanson write up Context storage tradeoffs for writing instrumentation + storage (code examples helpful)
- (jason) Any updates about the kotlin folks contrib?
  - Marcin
  - Vsevolod
  - Action: Jason reply to thread
