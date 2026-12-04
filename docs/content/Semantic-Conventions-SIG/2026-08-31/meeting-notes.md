## Meeting Notes

### Attendees
- Christophe Kamphaus
- Sven Cowart
- Iwa Wong
- Ruediger Schulze (IBM)
- Hanson Ho (Embrace)
- Riccardo Magliocchetti (Elastic)
- German Eichberger (Microsoft)
- Armin Ruech (Dynatrace)
- Liudmila Molkova (Google)
- [Daniel Dyla](mailto:dyladan@gmail.com)(Dynatrace)

### Agenda
- [Rayhan] Review MongoDB Trace Context Propagation design PR: [[db] Add MongoDB trace context propagation via the comment field by hossain-rayhan · Pull Request #4038 · open-telemetry/semantic-conventions](https://github.com/open-telemetry/semantic-conventions/pull/4038)
- [trask] [Clarify server.address for database clients configured with multiple servers or service discovery](https://github.com/open-telemetry/semantic-conventions/issues/4041)
  - Proceeding with [Liudmila’s proposal](https://github.com/open-telemetry/semantic-conventions/issues/4041#issuecomment-5458955875), will send PR
  - [Java implementations](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/19899)
- [Sven] “Typed” namezspaces to be used as siblings to anywhere `*.address` is used
  - As an alternative, we should provide an IP address best practices
    - [https://github.com/open-telemetry/semantic-conventions/issues/1264](https://github.com/open-telemetry/semantic-conventions/issues/1264)
    - [https://github.com/open-telemetry/weaver/issues/892](https://github.com/open-telemetry/weaver/issues/892)
- [Sven] Network address and port usage guidance: [https://github.com/open-telemetry/semantic-conventions/pull/4045](https://github.com/open-telemetry/semantic-conventions/pull/4045)
  - Open questions:
    - Client namespace code owners?
    - [https://github.com/open-telemetry/semantic-conventions/pull/4045/changes?diff=unified#diff-6c1fb1ee832c9b51eb4d4846020ebcf2e0cc5d7ac53c5162afed06cb963490b9R232](https://github.com/open-telemetry/semantic-conventions/pull/4045/changes?diff=unified#diff-6c1fb1ee832c9b51eb4d4846020ebcf2e0cc5d7ac53c5162afed06cb963490b9R232)
