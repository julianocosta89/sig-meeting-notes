## Meeting Notes

### Attendees
- Jamie (Embrace)
- Jason (Splunk)
- Hanson Ho (Embrace)

### Agenda
- [Jamie] Got to drop at 17:25
- [Jamie] Release this week?
  - Action: Jamie release sometime this week
- [Jamie] API stabilization: Context and Propagators API changes on main - review from Carlos would be appreciated.
  - Overall feedback:
    - Context.extract() can be probably be confused with propagator’s extract()
    - Nesting: IIRC when you set another Context as active, you swap it (creating a Context from an existing code DOES inherit its values though) - probably worth making a note to have it super clear in the docs?
    - Action: Jamie review Carlos points
- [Jamie] Proposed approach to API: review each symbol and remove `@ExperimentalApi` annotation when folks are happy. We still reserve the right to make changes
  - SpanKind: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1670](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1670)
  - ContextKey: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1671](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1671)
  - TracerProvider: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1672](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1672)
- [Hanson] Semantic conventions external constant consumption
  - Document that kotlin-specific semconv keys should be generated with weaver (no equivalent of semconv-java yet)
