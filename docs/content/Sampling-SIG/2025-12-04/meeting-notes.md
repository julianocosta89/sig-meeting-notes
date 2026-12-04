## Meeting Notes

### Attendees
- Josh M
- Yuanyuan
- Peter F
- Carlos
- Otmar
- Evan T

### Agenda
- Update from other SIGs:
  - Talk of when and how to stabilize and ensure complete SDK support for sampling:
    - This was discussed in Spec SIG from Nov 18, 2025, in particular getting the SDKs to implement.
    - The IdGenerator topic: we think this is covered in the spec, fairly easy, language specific.
    - TraceIdRatioBased is next, ready to stabilize, and relatively easy; we think we can stabilize the OpenTelemetry TraceState at this point.
    - ComposableSamplers can stay experimental, especially until the declarative config below is settled
- [Add schema for rule based sampler by anuraaga · Pull Request #410 · open-telemetry/opentelemetry-configuration](https://github.com/open-telemetry/opentelemetry-configuration/pull/410)
  - This is only a rule-based configuration, the immediate question is how to extend it to predicate. This is very close to the tailsamplingprocessor’s configuration.
  - There seems to be a will to have more expressive query language.
  - Also, Josh has suggested a comparative analysis with Envoy configuration	[https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/rate_limit_filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/rate_limit_filter)
  - OTTL syntax should be examined
  - This is a machine-readable configuration, not very human-readable.
- About stabilizing, we have three parts for SDKs, and then we have the OpenTelemetry TraceState keys
  - This is important. Vendors will not implement this until we stabilize.
  - Review: Something about ParentBased sampler as a requirement, group will consider this topic and return in two weeks. E.g., the "parent_threshold_invalid" bit.
