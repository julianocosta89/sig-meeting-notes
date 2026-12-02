## Meeting Notes

### Attendees
- Reiley Yang (Microsoft)
- [Florian Lehner](mailto:florian.lehner@elastic.co) (Elastic)
- Jason (Splunk)
- Jack Berg (Grafana Labs)
- Matt Wear (Dash0)
- Trask Stalnaker (Microsoft)
- Josh Suereth (Google) [first 30 min only]
- David Ashpole (Google)
- Tyler Yahn (Splunk)
- Riccardo Magliocchetti (Elastic)
- Parneet Kaur (Amazon)
- Trent Mick (Elastic)
- Armin Ruech (Dynatrace)
- Bob Strecansky (Intuit)
- Josh MacDonald (Microsoft)
- Ted Young (Grafana Labs)

### Agenda
- [jack] Can we add the [issue dashboard](https://github.com/open-telemetry/shared-workflows/tree/main/pull-request-dashboard) ([example](https://github.com/open-telemetry/opentelemetry-java/issues/8439)) to the spec repo?
  - Reiley +1
- [trask] [https://github.com/open-telemetry/semantic-conventions-conformance](https://github.com/open-telemetry/semantic-conventions-conformance)
  - Related links
    - [https://github.com/open-telemetry/community/issues/3605](https://github.com/open-telemetry/community/issues/3605)
    - [https://github.com/open-telemetry/community/issues/3254](https://github.com/open-telemetry/community/issues/3254)
    - [https://trask.github.io/semantic-conventions-conformance-prototype/](https://trask.github.io/semantic-conventions-conformance-prototype/)
- [suereth, 5-10min] UTF-8 Handling - stick with the last decision and write it down? [https://github.com/open-telemetry/opentelemetry-proto/issues/814](https://github.com/open-telemetry/opentelemetry-proto/issues/814)
  - [https://github.com/open-telemetry/opentelemetry-specification/issues/3421](https://github.com/open-telemetry/opentelemetry-specification/issues/3421)
- [Michele Mancioppi] Packaging update
  - The first version has been released.
    - Works on java, dotnet, python, node on linux
    - apt-install/yum install opentelemetry
    - Can install all, or a subset (e.g. injector and java).
  - Depends highly on the quality of upstream instrumentation (conformance program is promising!).
  - Not included yet:
    - No OBI yet. They are prioritizing a 1.0 release over integration with the packaging
    - No Collector yet. Needs engagement with collector maintainers to write out a spec.
    - No Ruby yet. Ruby just released an auto-instrumentation gem, but it doesn’t support declarative configuration yet.
  - Blog post covering the first release: [https://opentelemetry.io/blog/2026/packaging-first-repo/](https://opentelemetry.io/blog/2026/packaging-first-repo/)
  - Exploring launchpad and copper. Might need help hosting infrastructure. Would need DNS, SSO, signing cert.
