## Meeting Notes

### Attendees
- Jamie (Embrace)
- Jason (Splunk)
- Ben (Grafana)
- Hanson Ho (Embrace)
- Vishwan ( Grafana)
- Cesar (Elastic)
- Yash Raghubanshi

### Agenda
- [jason] Instrumentation api and kotlin
  - Is it not weird to be using an extension function (ktx) there?
    - Doesn’t this make for a bad api?
    - The AndroidClock PR is mixed up in this too [https://github.com/open-telemetry/opentelemetry-android/pull/2360](https://github.com/open-telemetry/opentelemetry-android/pull/2360)
  - What’s the long term vision for that stuff then?
- [jason] I actually like the idea of exposing services to instrumentations.
  - [https://github.com/open-telemetry/opentelemetry-android/pull/2299](https://github.com/open-telemetry/opentelemetry-android/pull/2299)
  - Prior rationale:
    - Supported API surface - we didn’t want the increased footprint
    - We didn’t want to encourage users to use our services module without the otel agent
    - We wanted the instrumentation to be allowed to be used outside of our otel agent
      - Without users needing to make their own ServicesManager
  - I like individual platform wrappers that we have called “services”, but I hate the ServicesManager.
  - Jamie has an idea around eliminating Service by making the instrumentations that need to be state aware (background, foreground) do that with a new thing
    - Possibly do a straw man PR
  - Might be nice to see the InstrumentationConfigurator PR straw man too
- [jason] More 2.0.0 triage/work
  - How do we want to stage 2.0 changes?
