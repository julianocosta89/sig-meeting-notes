## Meeting Notes

### Attendees
- Jamie Lynch (Embrace)
- Jason (Splunk)
- Hanson Ho (Embrace)
- Francisco Prieto (Canary technologies)

### Agenda
- [Jamie] API Stabilisation feedback from Carlos actions last week:
  - Baggage PR [https://github.com/open-telemetry/opentelemetry-kotlin/pull/707](https://github.com/open-telemetry/opentelemetry-kotlin/pull/707)
  - Context PR [https://github.com/open-telemetry/opentelemetry-kotlin/pull/706](https://github.com/open-telemetry/opentelemetry-kotlin/pull/706)
    - Action: Jamie ping Carlos, merge by next week if no feedback
  - Investigating whether no-op global LoggerProvider is considered part of the **API** spec and therefore a blocker
  - Review of Propagators API
    - The OpenTelemetry API MUST use no-op propagators unless explicitly configured otherwise.
      - Internal
      - Use-case: app trying to instrument an operation but still wants calls to do something. OpenTelemetry SDK might be disabled, but other telemetry collectors may want this
      - Hanson: disabled SDK should typically not do things
      - Carlos: spec could use updating for rationale of _why_ this is a requirement
    - Implementations MUST offer a facility to group multiple Propagators from different cross-cutting concerns in order to leverage them as a single entity.
      - For folks configuring the SDK (sdk-api)
  - Whether api + noop implementation should be bundled together
    - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/746](https://github.com/open-telemetry/opentelemetry-kotlin/issues/746)
    - Initial feedback: keep them together?
      - But only because of the global object?
    - Action: Carlos ask Jack about global object
- [Jamie] Continue discussing Tracing API stabilisation
  - TraceFlags should have enum not boolean? (probably not as they’re bit flags)
  - SpanLinkCreator name not jason’s favourite (creator)
  - Container? Consistent with AttributeContainer
  - **AI: Jason to open issue on SpanLinkCreator**
- [jason] Should we bump version to 1.0.0 when we have all the API components stable?
  - Hanson: only when everything is present
  - Does this require TC review?
  - opentelemetry-android did community issue requesting feedback on API
  - Should modules all be versioned the same or should some be alpha?
- [jason] What’s up with instrumentation(s)?
  - Is there a specific need or set of needs already?
  - Cart before the horse?
  - We really just have ktor and it serves as a nice integration point that leverages the api and sdk.
  - Instrumentation obvs not a high priority
  - No specific user asks for this yet.
