## Meeting Notes

### Attendees
- [Pavol Loffay](mailto:ploffay@redhat.com)(Red Hat)
- [Mikołaj Świątek](mailto:mikolaj.swiatek@elastic.co)(Elastic)
- Andy Keller (Bindplane)
- Jacob Aronoff (Cribl)
- Tyler Helmuth (Grafana Labs)
- Ervin Wallin
- Israel Blancas (Coralogix)
- Ishwar Kanse (Red Hat)

### Agenda
- [Pavol Loffay](mailto:ploffay@redhat.com)/[Ishwar Kanse](mailto:ikanse@redhat.com)Cross namespace RBAC, related to  CVE-2026-133354, [https://github.com/open-telemetry/opentelemetry-operator/pull/6051](https://github.com/open-telemetry/opentelemetry-operator/pull/6051)
  - A flag to enforce the value
  - Document in the [security.md](http://security.md)
  - Perf tests
- [Pavol Loffay](mailto:ploffay@redhat.com)Instrumentation v1beta1 [https://github.com/open-telemetry/opentelemetry-operator/pull/6038](https://github.com/open-telemetry/opentelemetry-operator/pull/6038)
  - Check if we could reuse the structs from the go OTEL SDK
  - Questions about handling extensions/unstable fields
  - Check if there is a tool to generate structs from the schema
  - Maybe expose only stable fields and offer untyped config as escape path if users want to use the unstable fields
  - Do we need the typed config, if we can do the validation of the config against the schema anyways?
- Review [feature gate](https://github.com/open-telemetry/opentelemetry-operator/blob/main/pkg/featuregate/featuregate.go) stability
- [all] [Issues to discuss at sig](https://github.com/open-telemetry/opentelemetry-operator/issues?q=is%3Aopen%20label%3Adiscuss-at-sig) (always last)
