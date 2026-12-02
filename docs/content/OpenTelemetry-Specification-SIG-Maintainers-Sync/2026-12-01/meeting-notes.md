## Meeting Notes

### Attendees
- Robert Pająk (Splunk)
- Matt Wear (Dash0)
- [Juliano Costa](mailto:juliano.costa@dash0.com)(Dash0)
- Tyler Helmuth (Grafana Labs)
- Tyler Yahn (Splunk)
- David Ashpole (Google)
- [Florian Lehner](mailto:florian.lehner@datadoghq.com) (Datadog)
- Jack Berg (Grafana Labs)
- Trask Stalnaker (Microsoft)
- Jason (Splunk)
- Diego Hurtado (Dash0)
- Armin Ruech (Dynatrace)
- Josh MacDonald (Microsoft)

### Agenda
- [Robert, 3 min] [Clarify span kinds for in-process deferred work #5467](https://github.com/open-telemetry/opentelemetry-specification/pull/5467/)
- [Juliano, 10 min] [Trace verbosity proposal](https://julianocosta89.github.io/otel-span-verbosity/#proposal)
  - [jack] Similar to [OTEP: Instrumentation Stability API](https://github.com/open-telemetry/opentelemetry-specification/pull/5399).
    - We should not build both.
    - Instrumentation stability is cross signal and addresses other problems
  - Follow-up: OTEP that could be based on [OTEP: Instrumentation Stability API](https://github.com/open-telemetry/opentelemetry-specification/pull/5399) (or refering to it)
- [Trask, 10 min] [Add an SDK metric reader uptime signal](https://github.com/open-telemetry/semantic-conventions/issues/4263)
  - Prometheus special uptime metric
  - Could have special uptime metric
    - Want derivative to be 1 with time
