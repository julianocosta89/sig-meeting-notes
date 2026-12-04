## Meeting Notes

### Attendees
- Michael Bushe ([Dartastic.io](http://Dartastic.io))
- Cleo Schneider (Google/Firebase)
- Martin Kuba (Grafana Labs)
- Ted Young (Grafana Labs)
- Jason (Splunk)
- Stephan Gay, João Oliveira (Datadog)
- Hanson Ho (Embrace)

### Agenda
- [Hanson Ho] Bootstrapping [Client-Side semconv repo](https://github.com/open-telemetry/semantic-conventions-client-side%20)
  - Current maintainers: Hanson Ho, Martin Kuba, Jared Freeze
  - TODOs:
    - Initial setup
    - Decide which namespaces this repo should own
      - Plan out migration of conventions in those namespaces to this repo
    - Figure out process to review and approve new conventions
  - Open questions:
    - iOS: how will they get looped in?
    - Do platform specific namespace belong in this repo?
      - Browser has [this open PR](https://github.com/open-telemetry/opentelemetry-browser/pull/404)
  - Action Items:
    - Update the communities doc about cadence of this meeting (to weekly) [Hanson]
    - Update README before the first big commit [Hanson]
    - Reach out to iOS about participating [Ted]
    - Clarify where platform specific conventions live per recommendation [Hanson]
  - Example of android published artifacts: [https://mvnrepository.com/artifact/io.opentelemetry.android/semconv](https://mvnrepository.com/artifact/io.opentelemetry.android/semconv)
- [jason] what’s up with [https://github.com/orgs/open-telemetry/teams?query=semconv-client-approvers](https://github.com/orgs/open-telemetry/teams?query=semconv-client-approvers)
  - Do we need another look at this?
    - Guessing the emeritus automation doesn’t handle this because it’s basically component owners
  - I think it’s the one for the main semconv repo, and the other one for the new repo is [https://github.com/orgs/open-telemetry/teams/semconv-client-side-approvers](https://github.com/orgs/open-telemetry/teams/semconv-client-side-approvers)
