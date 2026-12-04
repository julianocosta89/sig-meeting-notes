## Meeting Notes

### Attendees
- Pablo Baeyens (Datadog)
- Roger Coll (Elastic)
- Braydon Kains (Google)

### Agenda
- [Roger] [https://github.com/open-telemetry/opentelemetry-collector/pull/16037](https://github.com/open-telemetry/opentelemetry-collector/pull/16037)
  - Questions
    - Would it make sense to continue our efforts toward host metrics stabilization in SemConv? How can we prioritize SemConv work?
      - Will we be able to release v2 aside from core/other components when semconv host metrics are stable?
    - SemConv maintainers perspective?
    - What is the motivation of components v1 if the telemetry they are emitting is not?
      - E.g system.memory.usage currently not being compliant with SemConv metric guidelines
  - Live discussion
    - Goal with stability is not to say that semantic conventions are stable, but to say that they won't change on a first major version
    - Hosmetrics receiver is a bit of a special case insofar as its semantic conventions are defined externally in the semantic-conventions repository
    - The current wording of the RFC may be too generic and the previous discussion was specifically around hostmetrics receiver
    - Have libraries migrated to the new host/process metrics?
  - Options we have
    - RFC current state
    - Do not mark hostmetrics receiver as v1 until its semantic conventions are stable, keep going with RFC but stating that some components on the high priority list may not go v1 by the time the core distro goes v1
      - What is the state of other components?
        - Filelog receiver seems fine for KCEU 27
          - Stanza rewrite would be nice but can wait
        - Prometheus receiver is in good shape
          - There's an open discussion on the spec, otherwise it's fine
        - Resource detection processor
          - Similar state to hostmetrics receiver
          - Look into a subset of attributes?
        - Transform processor and filter processor
          - Seems fine?
        - K8sattributes processor
          - Done
    - ~~Do not mark hostmetrics receiver as v1 but wait until the core distro goes v1~~
  - Points from Roger
    - It would help to have the strategy written down
    - Release cadence
    - Relationship between metric mdatagen declared stability and semantic conventions stability
