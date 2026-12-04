## Meeting Notes

### Attendees
- Martin Kuba (Grafana Labs)
- Jason (Splunk)
- Hanson Ho (Embrace)
- Cleo Schneider (Google/Firebase)
- João Oliveira (Datadog)
- Ben (Grafana)

### Agenda
- Semconv
- [Android semantic conventions registry](https://github.com/open-telemetry/opentelemetry-android/tree/main/semconv) walkthrough
  - [OTel Kotlin repo has generated code checked in](https://github.com/open-telemetry/opentelemetry-kotlin/tree/main/semconv/src/commonMain/kotlin/io/opentelemetry/kotlin/semconv)
- [Client semconv registry definition issue in semconv](https://github.com/open-telemetry/semantic-conventions/issues/3940)
  - [https://github.com/open-telemetry/community/issues/3594](https://github.com/open-telemetry/community/issues/3594)
- Are we sending a schema (version url)?
  - Spec: [https://opentelemetry.io/docs/specs/otel/schemas/](https://opentelemetry.io/docs/specs/otel/schemas/)
  - Android: probably not? Unsure.
    - Could probably use a tracking issue for this
      - AI: Jason to file an issue on android
    - We think it’s important, but maybe after semconv dust clears
