## Meeting Notes

### Attendees
- Cijo Thomas (Microsoft)
- [Björn Antonsson](mailto:bjorn.antonsson@datadoghq.com) (Datadog)
- [Paul Le Grand des Cloizeaux](mailto:paul.legranddescloizeaux@datadoghq.com) (Datadog)

### Agenda
- [https://github.com/open-telemetry/opentelemetry-rust/pull/3262](https://github.com/open-telemetry/opentelemetry-rust/pull/3262)
- Reviving this PR [https://github.com/open-telemetry/opentelemetry-rust/pull/2962](https://github.com/open-telemetry/opentelemetry-rust/pull/2962)
- Discussion on the Tracing performance issues
  - We need to fix performance before calling API stable, as fixing perf most likely involve change to API itself.
  - Eg: [https://github.com/open-telemetry/opentelemetry-rust/issues/1109](https://github.com/open-telemetry/opentelemetry-rust/issues/1109)
