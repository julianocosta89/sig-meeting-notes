## Meeting Notes

### Attendees
- Arthur
- Krajo
- Arve
- Michael
- David
- Kyle

### Agenda
- [michael-burt] Draft: Add Prometheus relabel processor:
  - Prototype in place, benchmarked against remotewrite exporter
  - We will review the Processor + exporter prototypes.
  - Michael will look into a prototype of wrapping OTTL to implement the processor.
- [dashpole] Scrape url.scheme and server.* resource attributes: [https://github.com/open-telemetry/opentelemetry-specification/pull/5475](https://github.com/open-telemetry/opentelemetry-specification/pull/5475)
  - Drop url.scheme and make server.* MAY, or remove/rename them?
- [dashpole] OpenMetrics float formatting for le and quantile: [https://github.com/open-telemetry/opentelemetry-specification/pull/5501](https://github.com/open-telemetry/opentelemetry-specification/pull/5501)
  - Should PRW specify this? Fix the Prometheus OTLP endpoint now or wait for 4.0?
  - Consensus: We should add this in 4.0 by default and make it an experimental flag in 3.x.
  - TODO: Does this need to also be fixed in PRW receivers?
- [dashpole] OTLP receiver included/excluded config: [https://github.com/prometheus/prometheus/issues/20369](https://github.com/prometheus/prometheus/issues/20369)
  - Adopt for 4.0 (or 3.x), and require explicit included when excluded is set?
