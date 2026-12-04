## Meeting Notes

### Attendees
- Stephen Lang (Grafana)
- Tyler Yahn (Splunk)
- Roy Reshef (Kubex)
- Nimrod Avni (Coralogix)
- Mattia Meleleo (Coralogix)
- Endre Sara (Causely)
- Giuseppe Ognibene (Coralogix)
- Mike Dame (Odigos) (late)

### Agenda
- [Mattia] v0.12.3 release
  - Looks like enough features to warrant a minor release: v0.13.0
  - AI (Mattia): do the release
- [Mattia] Stale PR handling: enforce maximum number of review roundtrips and/or author response deadline?
  - Possibly worth doing something similar to [https://github.com/open-telemetry/opentelemetry-specification/issues/5264](https://github.com/open-telemetry/opentelemetry-specification/issues/5264)
  - AI (Mattia): setup a shared workflow like: [https://github.com/open-telemetry/shared-workflows/pull/318/changes](https://github.com/open-telemetry/shared-workflows/pull/318/changes)
- [Mattia] AI policy tightening
  - Reviewers/maintainers should be able to read PR descriptions with eyes instead of AI tooling – how to ban walls of text?
  - Ideally, issues should also be easily readable – explicitly ask for a reproducer?
  - AI (Mattia): add guidelines to the AI policy
- [Tyler] [v0.13.0](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/milestone/15)
