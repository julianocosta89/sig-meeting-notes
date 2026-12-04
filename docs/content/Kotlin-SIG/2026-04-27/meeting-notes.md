## Meeting Notes

### Attendees
- Jamie (Embrace)
- Hanson Ho (Embrace)
- Jason (Splunk)
- Viorel (Kobudei)

### Agenda
- Jamie: out next week
  - (jason can run the meeting)
- Viorel: environment variable configuration
  - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/47](https://github.com/open-telemetry/opentelemetry-kotlin/issues/47)
  - Action: as long as it’s digestible for PRs, order doesn’t matter
  - Action: this ships as separate artifact in opentelemetry-java
  - Consider splitting into sections based on the sections in the spec, roughly: [https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/](https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/)
  - Viorel: currently envar only implemented on the JVM
    - Action: Create dedicated issue for other platforms (e.g. native)
    - Action:Create milestone for grouping issues
- Jamie: Attributes API
  - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/401](https://github.com/open-telemetry/opentelemetry-kotlin/issues/401)
  - Type encoded in name + param
  - What do other Kotlin APIs do for similar problems?
  - Action: Add support for AnyValue
  - clear/update all attributes a potential approach?
  - Carlos: all SIGs replace attributes similar to Java’s approach
  - Hanson: two span processors could potentially overwrite entire attributes, seems too powerful
  - Carlos: investigate what other SIGs are doing
  - Consensus: implement AnyValue, wait for feedback from Carlos, implement other non-contentious implementation details
