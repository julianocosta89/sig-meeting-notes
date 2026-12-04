## Meeting Notes

### Attendees
- Stephen Lang (Grafana)
- Tyler Yahn (Splunk)
- Nikola Grcevski (Grafana)
- Mike Dame (Odigos)
- Nimrod Avni (Coralogix)
- Mattia Meleleo (Coralogix)
- Roy Reshef (Kubex)
- Marc Tudurí (Grafana)
- Giuseppe Ognibene (Coralogix)

### Agenda
- [Nikola] Exposing configv2 outside of internal packages?
- [Tyler] [v0.11.0](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/milestone/13)
  - [Define the OBI v1 telemetry contract](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1759)
  - [Publish and propagate the OBI telemetry schema](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2561)
  - [Complete OBI telemetry registry coverage](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2562)
  - Release date: August 18, 2026 (4 working days)
- [Stephen] Inform: GenAI OTel Conformance Dashboard - [repo](https://github.com/open-telemetry/semantic-conventions-conformance) - [demo](https://trask.github.io/genai-otel-conformance/)
  - Sharing for awareness, could be good to add OBI at some point (very new project)
- [Nikola] I think I have found a way to inject headers generically for libssl in SSL_write
  - [https://pkg.go.dev/github.com/frida/frida-go/frida](https://pkg.go.dev/github.com/frida/frida-go/frida)
