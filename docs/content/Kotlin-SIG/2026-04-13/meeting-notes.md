## Meeting Notes

### Attendees
- Jamie (Embrace)
- Hanson Ho (Embrace)

### Agenda
- Jamie: release workflow failing due to new branch permissions
  - Release branch protection added means otelbot can’t push branches
  - Jamie: Check what opentelemetry-android is doing?
- Jamie: Continue Logging API stabilisation discussion
  - Logging API depends on things that require stabilisation first:
    - Context
    - Attributes
    - Baggage
    - OpenTelemetry object itself?
    - No-op implementation
    - Propagation
  - Logging + Tracing API need to be stable together at same time
- Hanson: No-op implementation followup
  - api + noop in separate packages
  - Docs of current suggested approach: [https://github.com/open-telemetry/opentelemetry.io/pull/9345/changes#diff-1d03868115c58fa764691d96790757249e993b3207873e56aa842c9b1ccb5e0fR135](https://github.com/open-telemetry/opentelemetry.io/pull/9345/changes#diff-1d03868115c58fa764691d96790757249e993b3207873e56aa842c9b1ccb5e0fR135)
  - General approach: global object that gets no-op or actual implementation
    - Java discourages due to init/order problems
