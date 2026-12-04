## Meeting Notes

### Attendees
- Jamie Lynch (Embrace)
- Jason (Splunk)
- Hanson Ho (Embrace)

### Agenda
- Jamie: Calendar invite setup, Kotlin SIG PR still in-flight: [https://github.com/open-telemetry/community/pull/3262](https://github.com/open-telemetry/community/pull/3262)
  - Double-check if anything else needs changing on community repo for Kotlin
- Jamie: Blog post on [opentelemetry.io](http://opentelemetry.io) in progress, reviews welcome: [https://github.com/open-telemetry/opentelemetry.io/pull/9293](https://github.com/open-telemetry/opentelemetry.io/pull/9293)
- Jamie: Continuing to work on API’s spec compliance. In the meantime should we consider getting something added to the spec-compliance-matrix in the spec repo? [https://github.com/open-telemetry/opentelemetry-specification/pull/4907](https://github.com/open-telemetry/opentelemetry-specification/pull/4907)
  - Consensus: ok to merge after review
  - Smaller PRs for more complex areas such as context propagation
- Jamie: Release cadence?
  - Sort-of-convention on Java: monthly
  - Approvers help with release then maintainer hits merge? Spreads knowledge
  - Investigate publishing snapshots for bleeding edge integrations
  - Consensus: monthly (document in release notes, with caveat that this is just convention)
- Jason: iOS build instructions
  - XCode setup required (should add as pre-requisite for setup) (Hanson)
