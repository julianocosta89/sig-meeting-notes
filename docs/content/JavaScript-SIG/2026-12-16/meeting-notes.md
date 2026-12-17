## Meeting Notes

### Attendees
- Trent Mick (Elastic)
- David Luna (Elastic)
- Marylia (Grafana)
- Matt Wear (Dash0)
- Jamie Danielson (OllyGarden)
- Marc (Dynatrace)
- Hector Hernandez (Microsoft)

### Agenda
- [trent] I have a draft PR ([https://github.com/open-telemetry/opentelemetry-js/pull/7498](https://github.com/open-telemetry/opentelemetry-js/pull/7498)) to re-implement instr-http using diagnostics_channel. There are some limitations mentioned there. If we have time, I’d like input on whether anyone considers them blockers.
- [Pranav] Requesting reviews/merge on some approved PRs in opentelemetry-js-contrib. These PRs are towards the GenAI instrumentation effort:
  - [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3996](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3996) (I would like to get this in before the next release since BeeAI instrumentation will be released for the first time in next release and this PR raises the minimum supported version)
  - [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3917](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3917)
  - [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3916](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3916)
- [mwear] Add structured getters to declarative config: [https://github.com/open-telemetry/opentelemetry-js/pull/7489](https://github.com/open-telemetry/opentelemetry-js/pull/7489)
- [marylia] appreciate reviews on several bug fixes [https://github.com/open-telemetry/opentelemetry-js/pulls?q=is%3Apr+state%3Aopen+author%3Amaryliag](https://github.com/open-telemetry/opentelemetry-js/pulls?q=is%3Apr+state%3Aopen+author%3Amaryliag)
- [Untriaged bugs](https://github.com/open-telemetry/opentelemetry-js/issues?q=is%3Aissue+is%3Aopen+label%3Atriage+label%3Abug+-label%3Apriority%3Ap1++-label%3Apriority%3Ap2++-label%3Apriority%3Ap3++-label%3Apriority%3Ap4+)
- [Untriaged contrib bugs](https://github.com/open-telemetry/opentelemetry-js-contrib/issues?q=is%3Aissue+is%3Aopen+label%3Atriage%2Cbug+-label%3Apriority%3Ap1++-label%3Apriority%3Ap2++-label%3Apriority%3Ap3++-label%3Apriority%3Ap4)
- [Old Contrib PR Triage](https://github.com/open-telemetry/opentelemetry-js-contrib/pulls?q=is%3Apr+is%3Aopen+sort%3Acreated-asc)
- [Old Core PR Triage](https://github.com/open-telemetry/opentelemetry-js/pulls?q=is%3Apr+is%3Aopen+sort%3Acreated-asc)
