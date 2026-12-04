## Meeting Notes

### Attendees
- Jason (Splunk)
- Jamie (Embrace)
- Viorel (Kobudei)

### Agenda
- Jamie: out for next 6 weeks
- Viorel: OTLP file export
  - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/42](https://github.com/open-telemetry/opentelemetry-kotlin/issues/42)
  - Probably need to support JSON encoding as a first step in this task, only support binary encoding currently
  - Should Ktor be added?
  - We should check how serialization works in ktor (e.g. kotlinx.serialization)
  - Using KMP solution would be preferred but platform-specific might be allowed if we can confine platform-specific bits to small areas
  - Could consider splitting into separate issues to keep PRs small (e.g. by separate signals - metrics/traces/logs)
- Jamie: Attributes API: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/401](https://github.com/open-telemetry/opentelemetry-kotlin/issues/401)
  - Action: Jamie attempt implementation [https://github.com/open-telemetry/opentelemetry-kotlin/issues/499](https://github.com/open-telemetry/opentelemetry-kotlin/issues/499)
  - Carlos will review
- Jason: next release?
  - 1 month ago
  - Action: Jason will attempt to release this week
