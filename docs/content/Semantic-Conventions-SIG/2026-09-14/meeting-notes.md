## Meeting Notes

### Attendees
- Trask Stalnaker (Microsoft)
- [Daniel Dyla](mailto:dyladan@gmail.com)(Dynatrace)
- Jay DeLuca (Grafana Labs)
- Armin Ruech (Dynatrace)
- Hanson Ho (Embrace)
- Sven Cowart (ElastiFlow)
- Martin Kuba (Grafana Labs)
- Ruediger Schulze (IBM)
- Riccardo Magliocchetti (Elastic)
- Liudmila (will join at 8:30)
- Christophe Kamphaus
- Michele Mancioppi (Dash0)

### Agenda
- [Riccardo]  using code attributes on http server spans for being more precise than http.route [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/4840/](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/4840/)
  - Trask: could make sense as opt-in, conformance tests may flag this as violation
    - Some java instrumentations may create a span at controller level and store these code attributes there
  - Josh: Ok if first span does this, not ok for followup spans as it would like a poor version of profiling
- [Hanson Ho] Federated client-side semantic conventions bootstrapping
  - [Details](https://github.com/open-telemetry/semantic-conventions/issues/3940)
- [James] In light of approval of [https://github.com/open-telemetry/opentelemetry-specification/pull/5233](https://github.com/open-telemetry/opentelemetry-specification/pull/5233)
  - should the span kind requirement in our docs now be a MUST as not even a refinement can have a different span kind to base
  - Should we split definitions which are clearly multi kind ie DB with sqlite/in-memory being an example of an internal
- [James] db semconv v2 migration blockers [https://github.com/open-telemetry/semantic-conventions/pull/3992](https://github.com/open-telemetry/semantic-conventions/pull/3992)
  - DB Refinements for NoSQL definitions need less attributes compared to the stable base. Do we introduce a minimal nosql base definition to complement the sql definition and them back in to the refinements? Or do we split it based on nosql type ie key-value, document to increase consistency
- [Sven] Network attribute selection guide location within semconv code: [https://github.com/open-telemetry/semantic-conventions/pull/4045#discussion_r3996449513](https://github.com/open-telemetry/semantic-conventions/pull/4045#discussion_r3996449513)
- [Liudmila] `*_ref` attributes and unbounded attr value annotations [https://github.com/open-telemetry/semantic-conventions/pull/4102](https://github.com/open-telemetry/semantic-conventions/pull/4102)
- [Liudmila] Asking for reviews on v2 blockers
  - [https://github.com/open-telemetry/semantic-conventions/pull/4085](https://github.com/open-telemetry/semantic-conventions/pull/4085)
  - [https://github.com/open-telemetry/semantic-conventions/pull/4084](https://github.com/open-telemetry/semantic-conventions/pull/4084)
- [Aryan] IBM MQ messaging attributes: [https://github.com/open-telemetry/semantic-conventions/pull/4080](https://github.com/open-telemetry/semantic-conventions/pull/4080)
