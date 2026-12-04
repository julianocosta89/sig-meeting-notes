## Meeting Notes

### Attendees
- ~~Tigran Najaryan (Splunk)~~, can’t join this time.
- Dakota Paasman (Bindplane)
- Mikołaj Świątek (Elastic)
- Evan Bradley (Dynatrace)
- Douglas Camata (Coralogix)
- Stanley Liu (Datadog)

### Agenda
- [Mikołaj] Is supporting unix domain sockets/Windows npipes controversial as a feature in opamp-go? See [#601](https://github.com/open-telemetry/opamp-go/issues/601).
  - Uncontroversial, implementation will soon commence.
- [Mikołaj] There hasn’t been a release of opamp-go for a while and the spec has since moved. In particular, that’s blocking [this extension issue](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50330).
- [Stanley] Review for Message Attestation prototype [https://github.com/open-telemetry/opamp-go/pull/599](https://github.com/open-telemetry/opamp-go/pull/599)
- [Douglas] Health status aggregation in the opampextension could use some thoughts when it comes to dedupping events.
  - See [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50197](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50197)
  - [https://github.com/open-telemetry/opentelemetry-collector/issues/13210](https://github.com/open-telemetry/opentelemetry-collector/issues/13210)
