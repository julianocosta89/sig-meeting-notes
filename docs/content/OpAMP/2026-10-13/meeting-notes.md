## Meeting Notes

### Attendees
- Tigran Najaryan (Splunk) (can join for 30 mins)
- Israel Blancas (Coralogix)
- Andy Keller (Bindplane)
- Tyler Helmuth (Grafana Labs)
- Dakota Paasman (Bindplane)
- Stanley Liu (Datadog)
- Evan Bradley (Dynatrace)
- Kelsey Ma (Splunk)

### Agenda
- [Tyler]: What is the state of OpAMP support in Kubernetes vs other platforms?
  - Attestation: [https://github.com/open-telemetry/opamp-spec/pull/333](https://github.com/open-telemetry/opamp-spec/pull/333)
- [Israel - Had to drop 😅] Currently, there is no way to correlate supervisor and collector telemetry data. Like “these logs belong to the collector started to the logs of what supervisor?”
  - Douglas raised here [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50759](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50759)
  - Can I get some reviews here [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/52014](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/52014)?
- [Evan] Would like a second review on Cosign package verification: [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50707](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50707)
