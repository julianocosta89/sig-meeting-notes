## Meeting Notes

### Attendees
- Tyler Yahn (Splunk)
- [Gregor Zeitlinger](mailto:gregor.zeitlinger@grafana.com) (Grafana)
- Mike Dame (Odigos)
- Mattia Meleleo (Coralogix)
- Roy Reshef (Kubex)
- Mario Macias (Grafana)
- Endre Sara (Causely)
- Rafael Roquetto (Grafana)
- Marc Tudurí (Grafana)
- Giuseppe Ognibene (Coralogix)
- Stephen Lang (Grafana)

### Agenda
- [Tyler] Out next week
- [Tyler] [Decide the Auto SDK repository and module layout](https://github.com/open-telemetry/opentelemetry-go/issues/9714#top)
- [Tyler] [Configure resource detectors through OTel](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/4424#top)
- [Tyler] [Align BPF source licenses with GPL-only helper use](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/4459#top)
- [Giuseppe] [https://github.com/jaegertracing/jaeger/issues/10279](https://github.com/jaegertracing/jaeger/issues/10279)
- [Giuseppe] Shall we add something like this in #otel-ebpf-instrumentation?
  - [https://cloud-native.slack.com/archives/C02AB15583A/p1796655425774439](https://cloud-native.slack.com/archives/C02AB15583A/p1796655425774439)
- [Mattia] Config v1 and v2 apparently use 2 different yaml libraries
  - Somewhat related: [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/4371](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/4371)
- [Stephen] semconv 1.45 update ([OBI PR](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/4494))
- [Giuseppe] Coccinelle proposal:
  - Draft pr [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/4528](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/4528)
