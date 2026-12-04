## Meeting Notes

### Attendees
- Robert Pająk (Splunk)
- Antoine Toulme (Splunk)
- Trask Stalnaker (Microsoft)
- Jason (Splunk)

### Agenda
- [Add otel.event_name attribute reserved for OpenTelemetry #2597](https://github.com/open-telemetry/semantic-conventions/issues/2597)
  - PTAL
- [Allow adding new attribute types #4602](https://github.com/open-telemetry/opentelemetry-specification/issues/4602)
  - Any ideas on how to proceed? Plan:
    - Add corresponding spec PR to [https://github.com/open-telemetry/opentelemetry-proto/pull/683](https://github.com/open-telemetry/opentelemetry-proto/pull/683) to remove the “major bump when adding attribute types” section
    - Create draft PRs for changes in proto (remove attribute restrictions) and spec (add new attribute types)
    - Create blog post
- Follow-up from spec meeting on log filter draft PRs
  - AI Trask to send Java POC
