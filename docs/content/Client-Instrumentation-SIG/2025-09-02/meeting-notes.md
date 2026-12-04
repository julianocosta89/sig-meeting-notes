## Meeting Notes

### Attendees
- Martin Kuba (Grafana Labs) - unable to join today
- Hanson Ho (Embrace)
- Valentin Pertuisot (Datadog)
- Jason (Splunk)
- Bee Klimt (Honeycomb)
- Wolfgang Therrien (Honeycomb)
- Jamie Lynch (Embrace)

### Agenda
- [Hanson] Adding more client recommendations to the website documentation
  - Disrecommendation about using OTel metrics is on-going from Santosh
  - Other ideas include session usage, sampling, etc.
  - Please add more ideas: even if you don’t plan to do it
      - We should keep a running list of items that we want for there
- [jason] - jank PR got merged - [https://github.com/open-telemetry/semantic-conventions/pull/2552](https://github.com/open-telemetry/semantic-conventions/pull/2552)
    - Android impl [https://github.com/open-telemetry/opentelemetry-android/blob/main/instrumentation/slowrendering/src/main/java/io/opentelemetry/android/instrumentation/slowrendering/PerActivityListener.kt#L33](https://github.com/open-telemetry/opentelemetry-android/blob/main/instrumentation/slowrendering/src/main/java/io/opentelemetry/android/instrumentation/slowrendering/PerActivityListener.kt#L33)
- [Hanson] - Kotlin API/SDK Update
    - This repo: [https://github.com/embrace-io/opentelemetry-kotlin](https://github.com/embrace-io/opentelemetry-kotlin)
    - API defined, SDK implemented, more feedback requested
    - Specific feedback request:
      - Usage of API in non-Android multiplatform use cases
      - Ergonomics
      - Whether departures from Java API is sufficiently explained
- [jason] Application not responding - ANRs on web/ios?
    - Context [https://github.com/open-telemetry/opentelemetry-android/pull/1101/files#r2237348445](https://github.com/open-telemetry/opentelemetry-android/pull/1101/files#r2237348445)
    - Maybe it also means android not responding?
    - ANRs are more complicated now on Android and there could be other ways that they get generated?
      - Are there apis for this?
    - “Slow event loop” on react
