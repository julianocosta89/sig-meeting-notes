## Meeting Notes

### Attendees
- Tyler Yahn (Splunk)
- Giuseppe Ognibene (Coralogix)
- Mattia Meleleo (Coralogix)
- Nikola Grcevski (Grafana)
- Mario Macias (Grafana)
- Nimrod Avni (Corlaogix)
- Stephen Lang (Grafana)
- Rupesh Punna (Grafana Champion mentee)
- Marc Tudurí (Grafana)
- Mike Dame (Odigos)

### Agenda
- [Mario] Stop using [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pkgs/container/obi-testimg](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pkgs/container/obi-testimg) and build them before tests?
  - Original purpose: save few minutes of integration testing before we parallelized.
  - Can break easily: renovate updating a dependency and we don’t realize any breaking change because we don’t rebuild them
  - Resolution (Stephen): stay by now as we are, as some improvements have been done to improve speed/reliability of builds, as well as integration with renovate.
- [Tyler] Review: [Proposal: eBPF-based Process & I/O Observability (incl. K8s Sandbox / AI Agent workloads)](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3210)
- [Tyler] [Clarify how the AI policy applies to coding agents](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3380)
- [Mario] Metadata beyond K8s
  - (Nimrod) Consider adding an OTEL collector extension for other enrichment
    - OBI would push data there
- [Nikola] Ruby 4 doesn’t context propagate, are you taking this on Nimrod or should I look into it?
  - [Nimrod] i just added gating but im not a ruby expert so you look at this :)
