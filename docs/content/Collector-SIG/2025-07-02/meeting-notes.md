## Meeting Notes

### Attendees
- [Evan Bradley](mailto:google@evanbradley.org) (Dynatrace)
- Israel Blancas (Coralogix)
- Josh MacDonald (Microsoft)
- Mikołaj Świątek (Elastic)
- [David Ashpole](mailto:dashpole@google.com)(Google)
- Christos Markou (Elastic)
- [Yang Song](mailto:yang.song@datadoghq.com) (Datadog)
- [Jade Guiton](mailto:jade.guiton@datadoghq.com) (Datadog)
- Dakota Paasman (Bindplane)
- [Sam DeHaan](mailto:sam.dehaan@grafana.com)(Grafana Labs)
- David Boney  (University of Houston)
- [Jordi Vilaseca Corderroure](mailto:jvilaseca@tinybird.co) (Tinybird)
- [Srinivas Venkata Bevara](mailto:venkata-srinivas.bevara@broadcom.com) (DX O2 - Broadcom)
- Raj Nishtala (SumoLogic)
- Dmitry Anoshin (Splunk)
- [Paulin Todev](mailto:paulin.todev@grafana.com)(Grafana Labs)
- Ron Korland (Sawmills.ai)

### Agenda
- [Jade] RFC amendment announcement: [https://github.com/open-telemetry/opentelemetry-collector/pull/13260](https://github.com/open-telemetry/opentelemetry-collector/pull/13260)
- [Vihas] (will not be able to attend) RFC announcement: [https://github.com/open-telemetry/opentelemetry-collector/pull/13256](https://github.com/open-telemetry/opentelemetry-collector/pull/13256). Here’s a summary of my RFC:
  - This RFC revamps the configuration merging by introducing support for merging lists across different configurations.
  - One of the approaches is to use URI query params while specifying configuration sources.
  - Pablo suggested exploring the YAML [custom tags](%20https://yaml.org/spec/1.2.2/#tags) and checking if we can achieve the same result using that. I’m currently working on a POC to check if we can do it.
- [Josh M] Briefly mentioned:
  - [Un-document recommendation to use batchprocessor component · Issue #7244 · open-telemetry/opentelemetry.io](https://github.com/open-telemetry/opentelemetry.io/issues/7244)
  - [Document "Functional Composition" pattern used in core interfaces by jmacd · Pull Request #13263 · open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector/pull/13263)
  - [Add separate print commands for initial and validated configuration by jmacd · Pull Request #13278 · open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector/pull/13278)
  - [Print qualified type name when ErrorUnused=true causes errors for unused keys in embedded fields by jmacd · Pull Request #113 · go-viper/mapstructure](https://github.com/go-viper/mapstructure/pull/113)
  - [Add runtimemetrics instrumentation by jmacd · Pull Request #7499 · open-telemetry/opentelemetry-go-contrib](https://github.com/open-telemetry/opentelemetry-go-contrib/pull/7499)
    - New runtime metrics, co-developed with the Go team: [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/runtime/go-metrics.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/runtime/go-metrics.md)
    - Perfect! Thanks @dashpole. I closed the PR above, all I need here is multi-dimensional CPU time according to the Go team. -jmacd.
  - [Tail sampling processor update for OTEP 235 by jmacd · Pull Request #40832 · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/40832)
  - From last week re: rate limiter APIs [https://github.com/open-telemetry/opentelemetry-collector/pull/13265#discussion_r2165644851](https://github.com/open-telemetry/opentelemetry-collector/pull/13265#discussion_r2165644851)
- [Mikołaj] Subcomponents status support: [https://github.com/open-telemetry/opentelemetry-collector/issues/13210](https://github.com/open-telemetry/opentelemetry-collector/issues/13210)
- [David Boney]
  - Introduction
  - Streaming analytics project for processors in the collector
- [Paulin] I’ve been working on [a feature](https://github.com/open-telemetry/opentelemetry-collector/pull/13155) which generates config.go files for components from schema located in each component's metadata.yaml file. I wonder if the broader group of collector maintainers would find such a feature useful and if you'd like me to work on it in a particular way?
  - Related [Slack thread](https://cloud-native.slack.com/archives/C01N6P7KR6W/p1750755336351849).
- [Evan] k8s semconv migration – question on how to proceed
- [Ron] Keda Scaler Exporter - I need help with find a sponsor for my PR
- [Sam] scraperhelper [parallel scraping](https://github.com/open-telemetry/opentelemetry-collector/pull/13167)
