## Meeting Notes

### Attendees
- Josh S
- Tigran
- Jack
- David
- Josh M
- Carlos
- Reiley

### Agenda
- Triage
- [suereth] Profiling going to Alpha - Next steps
  - Spec/maintainer SIG review next week.
  - Profile OTLP - [https://github.com/open-telemetry/opentelemetry-proto/blob/main/opentelemetry/proto/profiles/v1development/profiles.proto](https://github.com/open-telemetry/opentelemetry-proto/blob/main/opentelemetry/proto/profiles/v1development/profiles.proto)
    - Has "dictionary" support due to large data demands.
    - Do not expect
  - May need a formal decision on whether this is blocking: [https://github.com/open-telemetry/opentelemetry-proto/issues/766](https://github.com/open-telemetry/opentelemetry-proto/issues/766)
    - Units in KeyValue
- [carlos] Out of the box OTel node: [https://github.com/nodejs/node/pull/61907](https://github.com/nodejs/node/pull/61907)
  - Other projects like Deno (related), have bundled the API/SDK
  - Current PR wants to generate spans/logs from an alternative implementation without API/SDK (OTLP/JSON output, to be exact)
  - Clash with bringing in the API, as some maintainers think most users need a simple, opinionated approach rather than the full set of features. If a user needs more, bring the official SDK, etc.
  - Daniel Dyla showing a prototype for a minimalistic API/SDK implementation (may or may not become the official one, maybe 2.0?)
- [Tigran] Rethink dependency management (dependabot/renovatebot)
