## Meeting Notes

### Attendees
- Jamie (Embrace)
- Ilia Liferov
- Juan Vega (New Relic)
- Jason (Splunk)

### Agenda
- [Jamie] Release this week? Last shipped Nov 27th
  - Jason to attempt release
  - Action: Jamie create instructions for patch release
- [Jamie] API review
  - Baggage/Span Context interaction: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1888](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1888)
    - Consensus: happy
  - Context: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1794](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1794)
    - Jason attach/detach - are there better names? Suggests attaching to something
    - Java uses makeCurrent
    - Spec has headings of attach/detach, but leaves wording open
    - AutoCloseable not implemented due to exception handling
    - Action: Jamie come up with some names and post on issue
  - Context Storage: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1890](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1890)
    - Java returns null context if no current set
    - Action: ask Carlos whether Context.current() should return nullable or non-null context: https://opentelemetry.io/docs/specs/otel/context/#get-current-context
  - OpenTelemetry: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1889](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1889)
    - Consensus: happy
  - RunWithContext: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1891](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1891)
    - Action: raise issue to consider similar APIs for executorService, coroutine block, etc
  - Span Links: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1892](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1892)
    - Consensus: happy
  - Span Events: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1893](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1893)
    - Jason: span events might be deprecated soon
    - OTEP will deprecate this API, and use span-event bridge processor
    - Deprecation hasn’t happened yet in spec
    - Action: Jason ask about spec
  - Status Code: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1894](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1894)
  - Clock: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1896](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1896)
- [Ilia] Sync on a strategy and next steps for implementing OTLP/gRPC [https://github.com/open-telemetry/opentelemetry-kotlin/issues/40#issuecomment-7706513855](https://github.com/open-telemetry/opentelemetry-kotlin/issues/40#issuecomment-7706513855)
  - Decompose into sub issues
  - General strategy looks good
  - Related android topic [https://github.com/open-telemetry/opentelemetry-android/issues/1507](https://github.com/open-telemetry/opentelemetry-android/issues/1507)
  - Action: Ilia review strategy on opentelemetry-android
