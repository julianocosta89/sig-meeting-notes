## Meeting Notes

### Attendees
- Jamie Lynch (Embrace)
- Jason (Splunk)

### Agenda
- Stabilisation PRs for Baggage/Context:
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/707](https://github.com/open-telemetry/opentelemetry-kotlin/pull/707)
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/706](https://github.com/open-telemetry/opentelemetry-kotlin/pull/706)
  - Action: Carlos will review this week
- Stabilisation of Logging API:
  - Action: Carlos investigate no-op global LoggerProvider and whether it’s part of spec + blocker
  - Action: Jamie create new issue on whether api + noop implementation should be bundled together, assign to Carlos
  - Action: Jamie update Logger.enabled docs to be more explicit that the function return value shouldn’t be cached
  - Action: Jamie update stabilisation issue to state all discussed apart from 3 actions
- Stabilisation of Propagators API:
  - Carlos will review
- Stabilisation of Tracers API:
  - [https://opentelemetry.io/docs/specs/otel/trace/api/#spancontext](https://opentelemetry.io/docs/specs/otel/trace/api/#spancontext)
  - Action: look at SpanContextFactory spec and determine where to put API creation of SpanContext objects
  - Action: reviewed Tracer + TracerProvider, Jamie make list of other interfaces to review on issue
  - (we left off before Span)
