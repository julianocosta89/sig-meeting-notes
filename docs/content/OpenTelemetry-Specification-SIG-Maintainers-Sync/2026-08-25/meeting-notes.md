## Meeting Notes

### Attendees
- Diego Hurtado (Dash0)
- Jack Berg (Grafana Labs)
- Bob Strecansky (Intuit)
- David Ashpole (Google)
- Alex Boten (Grafana Labs)
- Josh Suereth (Google)
- Matt Wear (Dash0)
- Jason (Splunk)
- [Ivo Anjo](mailto:ivo.anjo@datadoghq.com) (Datadog)
- [Florian Lehner](mailto:florian.lehner@elastic.co) (Elastic)
- Reiley Yang (Microsoft)
- Cijo Thomas (Microsoft)
- Trask Stalnaker (Microsoft)
- Robert Pająk (Splunk)
- Jeremy Blythe (Evertz)
- Armin Ruech (Dynatrace)

### Agenda
- [jack][10 min] How to denote unstable properties / types in declarative config [https://github.com/open-telemetry/opentelemetry-configuration/issues/689](https://github.com/open-telemetry/opentelemetry-configuration/issues/689)
  - Option 1 (what we do today): Property suffixes that denote non-stable status:
    - Forces language implementations to jump through hoops to be able to recognize properties with or without suffix, else there is bad UX when a property stabilizes, looses its suffix, and breaks users. Breaking for stabilization when nothing else changes is a bad look.
          - pull:
          - pull:
- Option 2: Denote as metadata in the JSON schema
  - Most likely in the description using some convention, since there is no other keyword for this type of thing
  - For users to discover, they need to go look at th JSON schema or [rendered documentation](https://opentelemetry.io/docs/specs/otel-config/types) to discover stability level. Much easier to unknowingly use an experimental property.
- Option 3: option 2 + top level field for users to opt into experimental features
  - Kubernetes has the same problem, and they fix this by having a file format version/json schema. If you use a stable version and use an experimental feature, this will fail.
        - pull:
- Option 4: Completely separate file containing alternative values. Two schemas (stable/unstable) - it may be a variation of option 3.
- Option 5: Maintain a branch, and do releases from them, doing releases with the proper tag so users know it’s an unstable artifact.
- What about instrumentations, that do schema on read?
- [trask, 2 min] “Maintainer meeting topic” - Zizmor and shared scorecard workflow rollout
- [carlos] Global Propagators - can we skip it (in Kotlin)?
  - Global Get() is useful in case of auto instrumentation, as you need a placeholder to expose the actual SDK but in Kotlin this may not be the case, ever.
  - “Get Global Propagator. This method MUST exist for each supported Propagator type.” Even Golang has global facilities, including the propagator: [https://opentelemetry.io/docs/specs/otel/context/api-propagators/#get-global-propagator](https://opentelemetry.io/docs/specs/otel/context/api-propagators/#get-global-propagator)
  - Multi tenancy may not be able to rely on a global object
  - Jack: Could start simple and not include the global, while remaining open to adding a global later if concrete use cases emerge.
- [carlos] Allow language SDKs to extend the scope of [service.name](http://service.name): [https://github.com/open-telemetry/opentelemetry-specification/pull/5280](https://github.com/open-telemetry/opentelemetry-specification/pull/5280) - need more reviews.
  - Clarification regarding the usage: [https://github.com/open-telemetry/opentelemetry-specification/pull/5280#discussion_r3842138254](https://github.com/open-telemetry/opentelemetry-specification/pull/5280#discussion_r3842138254)
- [cijo] Review [https://github.com/open-telemetry/opentelemetry-specification/pull/5191](https://github.com/open-telemetry/opentelemetry-specification/pull/5191)
  - It would be nice to get feedback from people writing instrumentation, e.g. contrib repos.
- [jason] SIG/WG vernacular and bootstrapping for Session
  - SIG is the way to go (WG is toast)
  - community project proposal
  - open PR
