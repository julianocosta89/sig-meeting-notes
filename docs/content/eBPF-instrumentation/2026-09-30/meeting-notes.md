## Meeting Notes

### Attendees
- ~~Nikola Grcevski (Grafana)~~ (holiday)
- Tyler Yahn (Splunk)
- Giuseppe Ognibene (Coralogix)
- Mike Dame (Odigos)
- Mattia Meleleo (Coralogix)
- Mario Macias (Grafana)
- Stephen Lang (Grafana)
- Endre Sara (Causely)

### Agenda
- [Nikola] [Dynamic Instrumentation Probes](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3577) (post 1.0)
- [Tyler] v0.14.0 release
  - [Decide whether to enforce system capabilities by default](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3603#top)
  - (question from Mattia) What's the plan for deprecated config options? should those be dropped by v1.0.0?
  - Should we remove config v1 support? V1.0.0-rc.1?
  - (Mattia) [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3608](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3608)
- [Giuseppe] pinning clang-format and clang-tidy for local and CI
