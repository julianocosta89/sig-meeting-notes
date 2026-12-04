## Meeting Notes

### Attendees
- Viorel (Kobudei)
- Jason (Splunk)
- Ivan

### Agenda
- JSON Encoding / File Export
  - Viorel working on it
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/688](https://github.com/open-telemetry/opentelemetry-kotlin/pull/688)
  - Where should SerializableLogRecordData live?
  - It’s currently in integration-test package/module here [https://github.com/open-telemetry/opentelemetry-kotlin/blob/main/integration-test/src/commonMain/kotlin/io/opentelemetry/kotlin/framework/serialization/SerializableLogRecordData.kt](https://github.com/open-telemetry/opentelemetry-kotlin/blob/main/integration-test/src/commonMain/kotlin/io/opentelemetry/kotlin/framework/serialization/SerializableLogRecordData.kt)
  - Is there a non-test module where this can live for use in both places?
  - Copy/paste is also an option, but less favorable.
- [carlos] update from the spec meeting
  - Global propagators
    - Spec doesn’t allow this to be optional
      - It’s more useful for auto-instrumentation
    - Spec meeting summary - Leave it out for now, add it later when needed (it won’t be)
    - Carlos to PR relaxed language to spec
  - NoOp api
    - Things that really shouldn’t require an sdk implementation:
      - Span context propagator
      - Baggage propagator
        - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/707](https://github.com/open-telemetry/opentelemetry-kotlin/pull/707)
    - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/979](https://github.com/open-telemetry/opentelemetry-kotlin/pull/979)
- General discussion
  - [https://github.com/open-telemetry/opentelemetry-kotlin/tree/main/api](https://github.com/open-telemetry/opentelemetry-kotlin/tree/main/api)
  - [https://github.com/open-telemetry/opentelemetry-android/blob/main/demo-app/src/main/java/io/opentelemetry/android/demo/OtelDemoApplication.kt#L35](https://github.com/open-telemetry/opentelemetry-android/blob/main/demo-app/src/main/java/io/opentelemetry/android/demo/OtelDemoApplication.kt#L35)
