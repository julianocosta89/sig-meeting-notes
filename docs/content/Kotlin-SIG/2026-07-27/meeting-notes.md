## Meeting Notes

### Attendees
- Jamie Lynch (Embrace)
- Francisco Prieto (Canary Technologies)
- Hanson Ho (Embrace)
- Jason (Splunk)

### Agenda
- [Jamie] Next release: anything to include?
  - Check if semconv is latest version
  - Jamie publicise via Slack before starting release
- [Hanson] Stabilisation of Context
  - Jamie open PR to remove experimentalApi annotation from Context interfaces, wait for Carlos to weigh in on it
  - Jason - interface is fine, implementation details such as coroutines are separate from API
- [Ramachandra] process of contributing and any good first issues?
- [Hanson] Stabilisation of Baggage
  - Jamie open PR to remove experimentalApi annotation from Baggage interfaces, wait for Carlos to weigh in on it
- [Hanson] Stabilisation of Propagator
  - Setting a global propagator - are we missing this? Do we want it?
  - Jason: spirit of requirement might mean setting after OpenTelemetry instance has been created
  - Opentelemetry-java does not implement global, it wraps the existing instance
