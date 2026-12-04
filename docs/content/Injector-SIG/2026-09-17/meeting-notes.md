## Meeting Notes

### Attendees
- Jacob Aronoff (Tero)
- Jack Berg (Grafana Labs)
- Nikola Grcevski (Grafana)
- Bastian Krol (Dash0)
- Michele Mancioppi (Dash0)
- Diego Hurtado (Dash0)

### Agenda
- Is node auto instrumentation safe?
  - Know it doesn’t break the app, but does it double instrument?
- [jack] Codifying whether auto instrumentation “do no harm”: [https://github.com/jack-berg/semantic-conventions-conformance/tree/do-no-harm/scenarios/smoke](https://github.com/jack-berg/semantic-conventions-conformance/tree/do-no-harm/scenarios/smoke)
  - Related to [https://github.com/open-telemetry/opentelemetry-specification/pull/5308](https://github.com/open-telemetry/opentelemetry-specification/pull/5308)
  - Need a common language of different success/failure modes
  - Need to be more precise about exact scenarios and where those scenarios are generalizable
  - Send me cases you’re aware of here: [https://cloud-native.slack.com/archives/C09025GKPAL/p1789607489137549](https://cloud-native.slack.com/archives/C09025GKPAL/p1789607489137549)
