## Meeting Notes

### Attendees
- Liudmila
- Trask
- Robert

### Agenda
- [Stabilize recording exceptions in logs #3554](https://github.com/open-telemetry/semantic-conventions/issues/3554)
- [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/how-to-write-conventions/README.md#defining-events](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/how-to-write-conventions/README.md#defining-events)
  - [https://github.com/open-telemetry/semantic-conventions/issues/1855](https://github.com/open-telemetry/semantic-conventions/issues/1855)
- Network timing [https://github.com/open-telemetry/semantic-conventions/pull/3727](https://github.com/open-telemetry/semantic-conventions/pull/3727)
  - Timestamp is not timestamp of the event, but start of http call
  - Observed timestamp has special meaning (when even is emitted)
  - For bridging / mapping we can use external timestamps
  - Should	we have a pattern of event with a lot of timestamps
    - Why those are not just attributes on span?
    - Or a log per occurrence of important event (dns.resolved)
      - It should be ok to emit lots of events (proto small)
      - Better to have unique marker (UI/analytics) - no need to know what specific attributes mean - a lot more semconv knowledge to render it well
  - This potentially comes from client SIG
    - There are ~20-30 attributes, if emit as individual logs, the size overhead (at least trace context)  becomes more critical
    - This PR is an edge case - consistent with browser timing events and relative timestamps
    - We might model it differently for regular HTTP clients with some parts being in common
    - AI: trask to leave a comment checking if these could be span attributes instead
- [https://github.com/open-telemetry/semantic-conventions/pull/3716](https://github.com/open-telemetry/semantic-conventions/pull/3716) and related PRs
  - Spec SIG: instrumentation scope attributes are complicated
    - Jack: performance concerns around extra lookup
      - you normally cache your logger
      - appenders in the bridges don't cache
      - Static (start time) bridge name / version
        - Can cache instance of Attributes with scope name/version
      - Can probably optimize further
    - Also Jack: OTel instrumentations: tracers and meters use lib name as instr scope name
      - End users probably want more granular (and should have more granular scope names)
