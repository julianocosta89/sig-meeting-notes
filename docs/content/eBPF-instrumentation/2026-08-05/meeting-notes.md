## Meeting Notes

### Attendees
- Tyler Yahn (Splunk)
- Roy Reshef (Kubex)
- Giuseppe Ognibene (Coralogix)
- Stephen Lang (Grafana)
- Nikola Grcevski (Grafana)
- Mattia Meleleo (Coralogix)
- Nimrod Avni (Coralogix)
- Marc Tudurí (Grafana)

### Agenda
- [Tyler] [v0.11.0](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/milestone/13) (9 more business days):
  - I need volunteers to review to finish the config-v2 gate:
    - [Preserve Config v2 rule semantics](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/2883)
    - [Separate runnable Config v2 example](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/2884)
    - [Enable standalone Config v2 runtime loading](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/2682)
    - After those merge I can mark [Harden and document Config v2 migration](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/2799) ready
  - I need volunteers to review [Activate Go Auto SDK instrumentation](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/2810#top)
  - Is [Add Config v2 migration end-to-end coverage](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2699#top) a release gate? Does it need to be resolved in this milestone?
  - Decide if [Filtering (for traces) should allow to skip unaffected spans](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1282) should just be a documented limitation or commit to implementing it.
- [Nimrod] deprecate old spanmetrics preset ([2923](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2923))
