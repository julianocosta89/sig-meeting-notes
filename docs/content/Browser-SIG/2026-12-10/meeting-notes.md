## Meeting Notes

### Attendees
- Jared Freeze (Palo Alto Networks)
- Joaquin Diaz (Palo Alto Networks)
- Aditya
- Martin Kuba (Grafana Labs)
- David Luna (Elastic)
- Jackson Weber (Microsoft)

### Agenda
- [jared] Review needed: skip the SDK's own export requests in resource timing (#431)
  - Self-observability docs: [opentelemetry-specification/specification/self-observability-supplementary-guidelines.md at main](https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/self-observability-supplementary-guidelines.md#avoiding-telemetry-induced-telemetry-loops)
  - Proposal [https://github.com/open-telemetry/opentelemetry-browser/pull/595](https://github.com/open-telemetry/opentelemetry-browser/pull/595)
  - OK to filter resource timing by URL? Its entries carry no Context, so the suppression flag the guidelines describe can't reach them.
    - [david] we do have a util to stash context for fetch/XHR. Could a similar approach work for suppressed tracing?
- [jared] Review needed: do not modify the configs passed to startBrowserSdk
  - [https://github.com/open-telemetry/opentelemetry-browser/pull/597](https://github.com/open-telemetry/opentelemetry-browser/pull/597)
- [jared] Review needed: per-signal export URLs and exportBaseUrl for quickStartBrowserSdk from the 11/19 decision
  - [https://github.com/open-telemetry/opentelemetry-browser/pull/598](https://github.com/open-telemetry/opentelemetry-browser/pull/598)
  - OK to remove exportUrl and root exportConfig.url without a deprecation period?
- [martin] Discussion: soft navigation and navigationId
  - [https://github.com/open-telemetry/opentelemetry-browser/issues/599](https://github.com/open-telemetry/opentelemetry-browser/issues/599)
  - Questions:
    - new event?
    - navigationId on other events?
    - browsers that don’t support soft-navigation perf entry
- [aditya] Ready to merge: name unknown HTTP method spans HTTP and add knownMethods
  - [https://github.com/open-telemetry/opentelemetry-browser/pull/587](https://github.com/open-telemetry/opentelemetry-browser/pull/587)
- [aditya] Review needed: add deprecation and migration instructions to instrumentation-web-exception
  - [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3832](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3832)
  - Approved by David, Maxime, Jared and Wolfgang, open change request from Oct 15
- [aditya] Review needed: add code location attributes to exception events
  - [https://github.com/open-telemetry/opentelemetry-browser/pull/551](https://github.com/open-telemetry/opentelemetry-browser/pull/551)
- [aditya] Review needed: migration docs for emitted data changes
  - [#541](https://github.com/open-telemetry/opentelemetry-browser/pull/541), [#542](https://github.com/open-telemetry/opentelemetry-browser/pull/542), [#543](https://github.com/open-telemetry/opentelemetry-browser/pull/543), [#544](https://github.com/open-telemetry/opentelemetry-browser/pull/544), [#545](https://github.com/open-telemetry/opentelemetry-browser/pull/545)
- [jared] Review rules
  - Modify PR template to include questions about running in a real browser and/or the demo
  - Update AGENTS to require an Issue that is settled and Assigned before raising a PR
- Triage
  - Look at Browser Phase board
  - [adi] Look at current labels and tag issues
