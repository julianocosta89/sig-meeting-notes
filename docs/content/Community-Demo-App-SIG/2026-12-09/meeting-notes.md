## Meeting Notes

### Attendees
- [Juliano Costa](mailto:juliano.costa@dash0.com) (Dash0)
- Som Banerjee
- Felix George (IBM)
- Srinjoy
- Shenoy Pratik (AWS OpenSearch)

### Agenda
- If the assistant gets merged, should we remove `chatbot`?
  - [https://github.com/open-telemetry/opentelemetry-demo/pull/4342](https://github.com/open-telemetry/opentelemetry-demo/pull/4342)
  - Group agreed to remove chatbot once this is merged 🎉
- Opinions on this issue?
  - [https://github.com/open-telemetry/opentelemetry-demo/issues/4446](https://github.com/open-telemetry/opentelemetry-demo/issues/4446)
  - Group agreed to stick with Weaver, and if we can't validate resource attributes with it, raise it upstream
  - Also agreed to fail on missing defined attributes, so the PR author also updates the telemetry-schema
- Can we move the agentic instrumentation to OTel?
  - [https://github.com/open-telemetry/community/issues/3467](https://github.com/open-telemetry/community/issues/3467)
