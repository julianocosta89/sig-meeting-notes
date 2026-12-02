## Meeting Notes

### Attendees
- David Ashpole (Google)
- Alex Boten (Grafana)
- Robert Pająk (Splunk)
- Reiley Yang (Microsoft)
- [Florian Lehner](mailto:florian.lehner@datadoghq.com) (Datadog) [first 20min only]
- Tyler Helmuth (Grafana Labs)
- Jason (Splunk)
- Jack Berg (Grafana Labs)
- Josh Suereth (Google) [5 min late]

### Agenda
- [Recurring topic until further notice][20m] Post graduation roadmap
- [Florian | 1min] Is [telemetry.distro.*](https://opentelemetry.io/docs/specs/semconv/registry/entities/telemetry/) a good fit for external eBPF based observability?
  - [Robert, AI-assisted] **Yes. `telemetry.distro.name` and `telemetry.distro.version` fit identifying an external eBPF instrumentation agent and its version.** Both the current specification and OBI support that interpretation.
- [**OBI #1375**](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1375) **→ [PR #1374](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/1374), merged March 5, 2026.** This is the exact question in implementation form. Maintainers agreed to identify OBI through `telemetry.distro.name` and use `opentelemetry` for `telemetry.sdk.name`. The initial descriptions still propose `opentelemetry-go`; [the discussion corrects that](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/1374#issuecomment-3973672552).
- [**Specification #4903**](https://github.com/open-telemetry/opentelemetry-specification/issues/4903) **→ [PR #4905](https://github.com/open-telemetry/opentelemetry-specification/pull/4905), merged March 16, 2026.** This explicitly names OBI and Mermin and resolves the ambiguity between the observed workload and the agent producing its telemetry. It introduced the Resource clarification above.
- [**Semconv PR #178**](https://github.com/open-telemetry/semantic-conventions/pull/178)**, merged October 2023.** The naming discussion deliberately broadened `telemetry.auto.*` into `telemetry.distro.*` to accommodate more instrumentation arrangements. [PR #3650](https://github.com/open-telemetry/semantic-conventions/pull/3650) subsequently stabilized the attributes in April 2026.
- [**Semconv #759**](https://github.com/open-telemetry/semantic-conventions/issues/759)**, still open.** This adjacent discussion concerns identifying the receiver that captured data. It recommends considering instrumentation scope. The useful distinction is that distro identifies the agent/product, while scope can identify a particular instrumentation component.
- [https://github.com/open-telemetry/opentelemetry-specification/pull/5361](https://github.com/open-telemetry/opentelemetry-specification/pull/5361) - unless reviewed
- [Liudmila, 5 min] Span type follow ups:
  - data model: [https://github.com/open-telemetry/opentelemetry-specification/pull/5433](https://github.com/open-telemetry/opentelemetry-specification/pull/5433); call for review, plan to merge soon
  - consolidate requirements about signals in semconv doc [https://github.com/open-telemetry/opentelemetry-specification/pull/5435](https://github.com/open-telemetry/opentelemetry-specification/pull/5435); draft, high level feedback
  - stabilize parts of [semconv.md](http://semconv.md) [https://github.com/open-telemetry/opentelemetry-specification/pull/5434](https://github.com/open-telemetry/opentelemetry-specification/pull/5434); call for review, plan to merge soon
- [Trask, 3 min] [Give maintainers security advisory permissions](https://github.com/open-telemetry/community/issues/3856)
  - Still cannot:
    - Merge a fix from a temporary private fork
      - Related discussion: [Release privately reviewed security fixes through public PRs](https://github.com/open-telemetry/sig-security/pull/353)
    - Manually delete the temporary private fork
