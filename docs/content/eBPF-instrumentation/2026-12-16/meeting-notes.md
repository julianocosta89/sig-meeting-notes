## Meeting Notes

### Attendees
- Stephen Lang (Grafana)
- [Gregor Zeitlinger](mailto:gregor.zeitlinger@grafana.com) (Grafana)
- Mike Dame (Odigos)
- Mattia Meleleo (Coralogix)
- Giuseppe Ognibene (Coralogix)
- [Mario Macías](mailto:mario.macias@grafana.com) (Grafana)
- Rafael Roquetto (Grafana)
- Roy Reshef (Kubex)

### Agenda
- [Mario] Open PR from Robert/Tyler: [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/4434](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/4434)
- [Mattia] Shrink public API before next release? [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/4593](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/4593)
- [Robert] PTAL [https://github.com/open-telemetry/opentelemetry-go/pull/9816](https://github.com/open-telemetry/opentelemetry-go/pull/9816) (and related PRs and issues)
  - This PR carries over the start-hook context fix from [#9029](https://github.com/open-telemetry/opentelemetry-go/pull/9029) so agents can correlate sibling spans.
  - New (existing) bugs discovered during review:
    - [https://github.com/open-telemetry/opentelemetry-go/issues/9837](https://github.com/open-telemetry/opentelemetry-go/issues/9837)
    - [https://github.com/open-telemetry/opentelemetry-go/issues/9849](https://github.com/open-telemetry/opentelemetry-go/issues/9849)
