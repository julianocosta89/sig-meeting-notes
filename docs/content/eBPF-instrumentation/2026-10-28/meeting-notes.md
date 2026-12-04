## Meeting Notes

### Attendees
- Tyler Yahn (Splunk)
- Mike Dame (Odigos)
- Mario Macias (Grafana)
- Mattia Meleleo (Coralogix)
- Marc Tuduri (Grafana)
- Nikola Grcevski (Grafana)
- Rafael Roquetto (Isovalent)
- [Gregor Zeitlinger](mailto:gregor.zeitlinger@grafana.com)(Grafana)
- Giuseppe Ognibene (Coralogix)

### Agenda
- [Tyler] [GC Election](https://opentelemetry.io/blog/2026/gc-elections/)
- [Tyler] [OBI v1.0 Release](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1133) – This Friday
  - Maintainers please sign-off
  - The plan is:
    - [Wednesday] Branch from the v1.0.0-rc.2 commit with a new `release-v1.0.0` branch upstream
    - [Wednesday] Create a release PR on that branch for v1.0.0
    - [Friday] Merge into `release-v1.0.0` and then tag that commit at `v1.0.0`.
    - [Friday] Merge the `release-v1.0.0` branch back into `main`
      - Required for clean-up and the telemetry schema publication which only runs on `main` workflows.
- [Tyler] [Announce OBI v1.0.0](https://github.com/open-telemetry/opentelemetry.io/pull/12396#top)
- [Tyler] [Explore HTTP trace propagation for native OpenSSL](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3892#top) – looking for general feedback.
- [Nikola] Wild issue [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3957](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3957)
