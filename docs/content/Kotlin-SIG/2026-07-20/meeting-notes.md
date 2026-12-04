## Meeting Notes

### Attendees
- Anton Makeev [JetBrains/KMP]
- Jason (Splunk)
- Hanson Ho (Embrace)
- Francisco Prieto (Canary technologies)

### Agenda
- [Anton Makeev] introduce, ask about the ongoing KMP SDK work
  - [https://www.cncf.io/blog/2026/03/24/announcing-a-kotlin-multiplatform-api-and-sdk-for-opentelemetry/](https://www.cncf.io/blog/2026/03/24/announcing-a-kotlin-multiplatform-api-and-sdk-for-opentelemetry/)
  - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/646](https://github.com/open-telemetry/opentelemetry-kotlin/issues/646)
  - Please feel free to open issues if/when things are discovered [https://github.com/open-telemetry/opentelemetry-kotlin/issues](https://github.com/open-telemetry/opentelemetry-kotlin/issues)
- [Hanson] API for span context propagation via coroutines context
  - Approximates thread local context propagation that survives suspensions
  - Limited to JVM/Android
  - Review approach: [https://github.com/open-telemetry/opentelemetry-kotlin/pull/684](https://github.com/open-telemetry/opentelemetry-kotlin/pull/684)
- [jason] Still going to switch the build/release over to using environment secrets.
  - Tried to get to it Friday but didn’t. Soon!
