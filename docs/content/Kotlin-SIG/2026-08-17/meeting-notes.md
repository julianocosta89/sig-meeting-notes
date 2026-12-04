## Meeting Notes

### Attendees
- Jason (Splunk)
- Jamie (Embrace)
- Hanson Ho (Embrace)
- Viorel (Kobudei)

### Agenda
- [Jamie] Release this week?
  - If one or two of the stabilisation PRs get merged, yes, otherwise next week
  - Jamie to release
- [Jamie] Can we merge the Baggage/Context/Logger interface stabilisation PRs yet?
  - Logger ok to merge
  - Jamie: check composite propagators are in API surface
  - Jamie: create issue for setting API to use ‘not no-op’ implementation by default that allows propagation when SDK disabled/not present
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/707](https://github.com/open-telemetry/opentelemetry-kotlin/pull/707)
    - [Carlos] Want to confirm the implementation lives in the API, so users don’t need to import the SDK to use it (propagation may still exist without a valid SDK)
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/751](https://github.com/open-telemetry/opentelemetry-kotlin/pull/751)
    - [Carlos] I can’t fetch the latest updates, but last time I checked (a month ago?) It looked fine.
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/706](https://github.com/open-telemetry/opentelemetry-kotlin/pull/706)
    - [Carlos] Need to confirm a couple of things
      - No-op propagators depend on the “globality”/no-op case, so we can work on that when that part is done.
      - Grouping of propagators (composite) should be offered at the API level (no reason to do it at the SDK level).
- [Carlos] Didn’t talk to Jack on the global part (the Get part, rather than the Set one). Started to check how native instrumentation works amidst a lack of global OpenTelemetry (something Liudmila brought up). The deadline for me to provide an answer to this should be Wednesday, so we stop postponing/avoiding it.
  - Jason: mental model is that a library/instrumentation should support passing in OpenTelemetry as a parameter rather than global OpenTelemetry (otherwise causes race condition with global state)
  - Hanson: suggest additive use-case
- [Viorel] Working on PR comments for JSON encoding feature.
  - For the file export PR, have a look in the Otel-Java codebase
