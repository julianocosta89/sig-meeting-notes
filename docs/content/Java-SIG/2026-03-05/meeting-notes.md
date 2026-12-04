## Meeting Notes

### Attendees
- [John Watson](mailto:jkwatson@gmail.com)(Sublime Security)
- Jay DeLuca (Grafana Labs)
- Jack Shirazi (Elastic)
- Pranav Sharma (Google)
- Jason (Splunk)
- Jonathan Halliday (IBM)
- Robert Niedziela (Splunk)
- Lauri Tulmin (Splunk)
- [Gregor Zeitlinger](mailto:gregor.zeitlinger@grafana.com) (Grafana Labs)
- [Jack Berg](mailto:jack.berg@grafana.com) (Grafana Labs)
- Bruno Baptista (IBM)
- Peter Findeisen (Cisco)
- Trask Stalnaker (Microsoft)
- Felix Wong (IBM)

### Agenda
- [jack b] opentelemetry-java 1.60.0 release
  - [https://github.com/open-telemetry/opentelemetry-java/pull/8133](https://github.com/open-telemetry/opentelemetry-java/pull/8133)
  - [https://github.com/open-telemetry/opentelemetry-java/pull/8123](https://github.com/open-telemetry/opentelemetry-java/pull/8123)
- [Gregor] [Should declarative config be the default in Java Agent 3.0?](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/16317)
  - What does it mean “by default”
    - If default, should you have to supply a file?
    - is there a default representation in memory?
    - Default file that picks up env variables?
      - Use existing [migration config](https://github.com/open-telemetry/opentelemetry-configuration/blob/main/examples/otel-sdk-migration-config.yaml)
  - Other env vars, from extensions etc will no longer work
  - If on by default, could break distros
    - Distros are going to need to do work to support this either way, even if not on by default
  - [Jack] What happens if env variables are deprecated by the spec? Nothing happening yet, but has been discussed
  - [Trask] Perhaps 3.0 is too early to make a big shift like this
    - Really need instrumentation node to be stable
    - Gives distros more time to update
  - Agent could have a default location it always looks for, and if exists, automatically opt-in
    - Could then update our documentation to make this the preferred approach
- [Trask for Steve] Add try-catch logic for framework native instrumentation [https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/16376](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/16376)
  - Add try/catch to interceptors?
