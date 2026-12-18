## Meeting Notes

### Attendees
- [John Watson](mailto:john.watson@sublimesecurity.com)(Sublime Security)
- Jason (Splunk)
- Jack Shirazi (Elastic)
- Jonathan Halliday (IBM)
- Peter Findeisen (Cisco)
- Robert Niedziela (Splunk)
- cleverchuk(Solarwinds)
- Bruno Baptista (IBM)
- Jay DeLuca (Grafana Labs)
- Cijo Thomas (Apple)
- Pranav Sharma (Google)

### Agenda
- [jack] opentelemetry-java 1.69.0 release tomorrow. Prep [PR](https://github.com/open-telemetry/opentelemetry-java/pull/9126). Anything need to get in?
- [jack] Idea - autoconfigure v2
  - Rather than incrementing the major version of all of opentelemetry-java, introduce a new opentelemetry-sdk-extension-autoconfigure2 package, deprecating and eventually stopping publishing opentelemetry-sdk-extension-autoconfigure
  - Scope
    - Change default protocol
    - Rip out deprecated SPIs like SdkTracerProviderConfigurer
  - Refine entry point APIs to better reflect env var OR declarative config based configuration
- [cleverchuk] [https://github.com/open-telemetry/opentelemetry-java/pull/9064](https://github.com/open-telemetry/opentelemetry-java/pull/9064)
- [Jay] where did we land on towncrier in the agent?
- [jack] Bumping this old PR Trask [https://github.com/open-telemetry/opentelemetry-java/pull/8915](https://github.com/open-telemetry/opentelemetry-java/pull/8915)
- [jack] OTel Unplugged is in Brussels at end of January [https://opentelemetry.io/blog/2026/otel-unplugged-fosdem-2027/](https://opentelemetry.io/blog/2026/otel-unplugged-fosdem-2027/)
