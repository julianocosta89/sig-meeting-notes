## Meeting Notes

### Attendees
- Israel Blancas (Coralogix)
- [Stuart Buckingham](mailto:stuart.buckingham@gmail.com) (Astronomer)
- [Yang Song](mailto:yang.song@datadoghq.com) (Datadog)
- Paulo Janotti (Cisco/Splunk)
- Ansen Garvin (New Relic)
- Pablo Baeyens (Datadog)
- Tyler Helmuth (Grafana Labs)
- [Evan Bradley](mailto:google@evanbradley.org) (Dynatrace)
- [Jade Guiton](mailto:jade.guiton@datadoghq.com) (Datadog)
- [Ravishankar Gnanaprakasam](mailto:r.gnanaprakasam@sumologic.com) (Sumologic)
- [Mikołaj Świątek](mailto:mikolaj.swiatek@elastic.co)(Elastic)
- krajo (Grafana Labs)
- Dakota Paasman (Bindplane)
- Dylan Strohschein (Dynatrace)
- Sam DeHaan (Grafana Labs)
- Mohammed ElDegwi
- [Mike Goldsmith](mailto:mike@honeycomb.io) (Honeycomb)
- Matt Wear (Dash0)
- [Victor Soares](mailto:vsoares@paloaltonetworks.com) (Palo Alto Networks)
- [Anthony Yeh](mailto:ayeh@paloaltonetworks.com) (Palo Alto Networks)

### Agenda
- [15 min] Go through high priority issues for [stability phase 1](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/44130) listed on the [**board**](https://github.com/orgs/open-telemetry/projects/178)
  - K8s attributes processor
    - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49152#issuecomment-5421533468](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49152#issuecomment-5421533468)
  - Hostmetrics receiver
    - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50325](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50325)
  - Prometheus receiver
    - Relationship with Prometheus versioning
  - Confighttp becoming stable: [https://github.com/open-telemetry/opentelemetry-collector/issues/9380](https://github.com/open-telemetry/opentelemetry-collector/issues/9380)
- Action [Evan] Feature request: allow different emission strategies in the group-by-trace processor
  - Evan will submit a PR
- Inform [Blake] [pkg/exporterhelper] Keep the in-flight requests in the persistent queue when they fail during the shutdown
  - It is needed even without retry_on_failure: false, because a cancelled context will result in the events in the persistent queue being lost.
  - [https://github.com/open-telemetry/opentelemetry-collector/pull/15680#issuecomment-5294923648](https://github.com/open-telemetry/opentelemetry-collector/pull/15680#issuecomment-5294923648)
- Inform [Ravi]
  - [https://github.com/open-telemetry/opentelemetry-collector/pull/15637](https://github.com/open-telemetry/opentelemetry-collector/pull/15637)
  - [https://github.com/open-telemetry/opentelemetry-collector/pull/15225](https://github.com/open-telemetry/opentelemetry-collector/pull/15225)
- InformIntroducing myself: György Krajcsovits @ Grafana. github: krajorama . Applying to be a Triager. [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50552](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50552)
- Discuss [Stuart] Dynamic exporter targets. Paulo’s PR enables a long term need we’ve had for being able to specify sinks dynamically with k8s CRs (exporter-creator), but this was closed before as it was determined to be an anti-pattern. Is this something the community would support going forwards?
  - [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50457](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50457)
- Discuss [arthur] Collector distribution with Prometheus exporters included. [https://github.com/open-telemetry/opentelemetry-collector-releases/issues/1618](https://github.com/open-telemetry/opentelemetry-collector-releases/issues/1618)
- Action [Mikołaj] Status aggregation logic for healthcheck/opamp after partial config reload ([#49631](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/49631))
