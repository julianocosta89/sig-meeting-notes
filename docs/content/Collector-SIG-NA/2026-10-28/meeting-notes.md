## Meeting Notes

### Attendees
- [Sam DeHaan](mailto:sam.dehaan@grafana.com) (Grafana)
- [Yang Song](mailto:yang.song@datadoghq.com) (Datadog)
- Alex Boten (Grafana)
- [Jade Guiton](mailto:jade.guiton@datadoghq.com) (Datadog)
- Yevhenii Kurasov
- SeongSoo Kim (kakao)
- [Evan Bradley](mailto:google@evanbradley.org) (Dynatrace)
- [Emilia Ferreyra](mailto:eferreyra@newrelic.com) (New Relic)
- [Pablo Baeyens](mailto:pablo.baeyens@datadoghq.com) (Datadog)
- Vibhanshu Singh
- Matt Wear (Dash0)
- Dylan Strohschein (Bindplane)
- Ansen Garvin (New Relic)
- Kyle Eckhart (Grafana)
- Dakota Paasman (Bindplane)
- Douglas Camata (Coralogix)
- Josh MacDonald (Microsoft)
- Mikołaj Świątek (Elastic)

### Agenda
- [15 min] Go through high priority issues for [stability phase 1](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/44130) listed on the [**board**](https://github.com/orgs/open-telemetry/projects/178)
- Discuss [alex] Strategy for supporting users with integrations that exist in both prometheus and collector receivers [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/52244](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/52244)
- Discuss [Pablo] Fut[https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/52244](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/52244)ure of Zipkin and Jaeger components
  - Prior step [https://github.com/open-telemetry/opentelemetry-collector-releases/issues/1683](https://github.com/open-telemetry/opentelemetry-collector-releases/issues/1683)
  - We could separate receivers from exporters in this discussion (exporters maybe are easier to deprecate)
- Discuss [SeongSoo] configgrpc: support pick_first shuffleAddressList (gRFC A62) [https://github.com/open-telemetry/opentelemetry-collector/issues/16235](https://github.com/open-telemetry/opentelemetry-collector/issues/16235)
