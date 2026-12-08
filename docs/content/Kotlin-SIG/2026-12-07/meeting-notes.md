## Meeting Notes

### Attendees
- Jamie (Embrace)
- Hanson (Embrace)
- Jason (Splunk)
- Rafael (OLX)

### Agenda
- [Jamie] API review
  - SpanContext updates [https://github.com/open-telemetry/opentelemetry-kotlin/pull/1750](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1750)
    - Consensus: happy
  - Baggage [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1712](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1712)
    - Consensus: happy
  - Scope [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1773](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1773)
    - Consensus happy
  - TextMapPropagator: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1713](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1713)
  - TextMapSetter: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1714](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1714)
  - TextMapGetter: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1715](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1715)
    - Consensus: happy
  - Context: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1794](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1794)
    - Java has ImplicitContextKeyed (makeCurrent etc), inverts syntax. E.g. Span.current()
    - Allows for context to be in its own module in Java (not strictly required)
    - Java uses makeCurrent() as attach() is missing a subject
    - Action: Jamie investigate new APIs
- [jason] - these review issues remind me….
  - Turns out we do have docs and examples already, and they even compile! And they even compile on PRs!
  - 🤯
