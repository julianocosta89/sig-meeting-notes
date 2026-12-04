## Meeting Notes

### Attendees
- Rafael Roquetto (Isovalent)
- [Gregor Zeitlinger](mailto:gregor.zeitlinger@grafana.com) (Grafana)
- Stephen Lang (Grafana)
- Tyler Yahn (Splunk)
- Giuseppe Ognibene (Coralogix)
- Roy Reshef (Kubex)
- Nikola Grcevski (Grafana)
- Mike Dame (Odigos)
- Endre Sara (Causely)
- Nimrod Avni (Coralogix)
- Mario Macias (Grafana)
- Marc Tuduri (Grafana)
- Mattia Meleleo (Coralogix)

### Agenda
- [Tyler] [1.0.0-rc.2](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/releases/tag/v1.0.0-rc.2)
- [Tyler] [Propagate Java HttpClient context before TLS](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3798#top)
- [Tyler] [dynamic-instrumentation](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/tree/dynamic-instrumentation) (Issue: [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3829](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3829))
- [Gregor] Lightweight connection info - does it fit OBI’s scope?
  - emits one presence series per connection label set instead of request/error counters and latency histograms, whose buckets multiply the series count.
  - For illustration, replacing 20 series with one means **95% fewer connection-metric series**
  - PoC: [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3796](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3796)
  - From meeting
    - Yes good fit
- [Gregor] Don’t make contributors manage tool versions
  - Docker generation already solves this for BPF
  - [mise](https://mise.jdx.dev/) extends it across development tasks, natively and without Docker
    - You automatically have the right version of clang when you enter the project dir or when you call “mise run <task>”
  - Issue: [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3753](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3753)
  - PR: [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3729](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3729)
  - From meeting
    - Create a make wrapper that calls into mise (and errors if not installed)
    - go:[github.com/cilium/ebpf/cmd/bpf2go](http://github.com/cilium/ebpf/cmd/bpf2go) should be aligned with go.mod (add test or so)
- [Rafael] can we close [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1831](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1831)
