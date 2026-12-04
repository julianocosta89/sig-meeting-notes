## Meeting Notes

### Attendees
- Mario Macias (Grafana)
- Nikola Grcevski (Grafana)
- Mattia Meleleo (Coralogix)
- Tyler Yahn (Splunk)
- Giuseppe Ognibene (Coralogix)
- Roy Reshef (Kubex)
- Gregor Zeitlinger (Grafana)
- Ittai Corem (Coralogix)

### Agenda
- [Tyler] [Require clean Copilot reviews for OBI](https://github.com/open-telemetry/shared-workflows/pull/431#top)
- [Tyler] [v1.0.0-rc.1](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/releases/tag/v1.0.0-rc.1) Pre-release
  - I plan to make the v1.0.0 from that commit
  - [Rename ContainerStoreUpdaterProvider to KubeStoreUpdaterProvider](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3663#top)
  - [Nikola] Do we block the release for the perf [regression in Go](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2578#issuecomment-6038774626)
- [Nimrod] Can I merge [3657](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3657) and similar PRS?
  - These change span naming behavior to align with otel semconv, i have a few more of those and i think it makes sense to merge before 1.0, even though it might be a breaking change
- [Nimrod] [k8s-cache usage in OBI receiver deployments](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/3617)
  - [Try donate capabilities to collector?](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2555)
- [Tyler] [Resume integration shards from saved test results](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3629)
- [Mario] Hello Gregor!
