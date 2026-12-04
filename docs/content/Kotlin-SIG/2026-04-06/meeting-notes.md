## Meeting Notes

### Attendees
- Jason (Splunk)
- Hanson Ho (Embrace)

### Agenda
- [jason] - security issues remaining
  - Much better shape now – just two remaining
    - New repo “maintained” detected (will fix itself)
    - Jason will make the release branches protected
- [carlos] Logging API stabilization
  - Anything that the API depends on HAS to be stabilized as well, e.g. AttributesMutator, PLUS anything global that is exposed, e.g. OpenTelemetry object.
    - Essentially, everything in the API package, e.g. Context.
  - Noop implementation has to exist in the API.
    - [https://github.com/open-telemetry/opentelemetry-specification/blob/62472705e13651a5d75adeb16367ccd30bcd8834/specification/logs/noop.md](https://github.com/open-telemetry/opentelemetry-specification/blob/62472705e13651a5d75adeb16367ccd30bcd8834/specification/logs/noop.md)
    - We have them, but they are in a separate package. Is this ok?
    - Does this pass muster at the spec level?
    - The idea here is that the app decides which implementation to use – noop is available or use the jvm sdk or use the kotlin sdk.
      - Instrumentations should never pick which implementation to use
    - AI: Carlos to get a second opinion from TC
    - AI: Hanson to summarize to the kotlin group
  - Context.current() and what the default is might be a larger discussion
    - Will revisit when Jamie is back
  - Double check that Android maintainers are happy with the way AttributesMutator is defined?
    - Any is missing from the api, but we can defer that to later since it is new
    - Should we combine some of the typed methods?
    - Will weaver provide type info for attributes etc one day?
  - Severity UNKNOWN vs UNDEFINED (Java)
    - Does this really matter?
  - Does the ExperimentalApi have to go away before release?
    - Java has an incubator package for API/SDK that has experimental features available for testing.
    - In android, we like this annotation because it allows us to flag something as non-stable without having to jump through the packaging issues that java has
  - We have to stabilize the entire API – we’re not talking about just doing the logging api
    - All of this: [https://github.com/open-telemetry/opentelemetry-kotlin/blob/main/api/api/jvm/api.api](https://github.com/open-telemetry/opentelemetry-kotlin/blob/main/api/api/jvm/api.api)
  - OPTION: move stuff out, then move it back in piecemeal
    - More of a hassle really
