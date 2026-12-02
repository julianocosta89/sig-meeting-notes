## Meeting Notes

### Attendees
- Robert Pająk (Splunk)
- David Ashpole (Google)
- Alex Boten (Grafana Labs)
- Jack Berg (Grafana Labs)
- Israel Blancas (Coralogix)
- Michele Mancioppi (Dash0)
- Jason (Splunk)
- Matt Wear (Dash0)
- Liudmila Molkova (Google) first 30 min
- Armin Ruech (Dynatrace)
- Jay DeLuca (Grafana Labs)
- [Ivo Anjo](mailto:ivo.anjo@datadoghq.com) (Datadog)
- Igor Peschinskii (Datadog).
- Tristan Sloughter (Serve)
- Ted Yong (Grafana Labs)
- Mario Román Dono (Twilio)
- Tyler Yahn (Splunk)

### Agenda
- [Reiley, 10 minutes] I shared this PR in the previous meeting and have received lots of good feedback [https://github.com/open-telemetry/sig-security/pull/324](https://github.com/open-telemetry/sig-security/pull/324), now I’ve addressed most of them, let’s have a synchronous discussion to align folks.
- [jack, 2 minutes] Last call on [https://github.com/open-telemetry/opentelemetry-specification/pull/5323](https://github.com/open-telemetry/opentelemetry-specification/pull/5323)
- [Mario, 5 minutes?] BatchSpanProcessor / BatchLogRecordProcessor: add opt-in blocking mode when queue is full
  - [https://github.com/open-telemetry/opentelemetry-specification/issues/5178](https://github.com/open-telemetry/opentelemetry-specification/issues/5178)
- [alex <1 minute] FYI Collector published a RFC for v1 by Kubecon EU 2027
  - [https://github.com/open-telemetry/opentelemetry-collector/pull/16037](https://github.com/open-telemetry/opentelemetry-collector/pull/16037)
- [Ted/Alex, 30 minutes] ABI, C/C++ SDK with language wrapper (Rust/Zig ftw)
  - [https://github.com/open-telemetry/community/issues/3483](https://github.com/open-telemetry/community/issues/3483)
  - Original goal was to cut down latency and resource consumption of OTel SDK and instrumentation, starting with Python
  - Using pybind, attaching the C++ SDK to the Python API achieved significant reduction on both counts. Avoiding the GIL is a big win with this approach.
  - But it does not appear to be the case that this approach works well in every language. FFI calls can have significant overhead in some languages, depending on how they are invoked.
  - The intention is not to replace native SDKs. Our reference implementations are flexible frameworks. The goal of this effort would be to provide a high performance option at the expense of providing options
  - Example overhead analysis for OTel SDKs/instrumentation:
    - [https://docs.coroot.com/tracing/opentelemetry-overhead/conclusion](https://docs.coroot.com/tracing/opentelemetry-overhead/conclusion)
