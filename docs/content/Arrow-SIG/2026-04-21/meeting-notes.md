## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Laurent Querel (F5)
- Albert Lockett (F5)
- Gokhan Uslu (Microsoft)
- Jake Dern (F5)
- Aaron Marten (Microsoft)
- Utkarsh Umesan Pillai (Microsoft)
- Max Jacinto
- Cijo Thomas (Microsoft)
- Tom Tan (Microsoft)

### Agenda
- [Triage]
  - Note! Try to modify triage labels
  - Through #2725
- [About processor chain]
  - 2569 and 2669: initial requirements are much smaller in scope
  - We seem to have difficulty, consider just solving the instrumentation problem
- [About crates publishing: start with opentelemetry-otap-views
- [Live reconfiguration]
  - [https://github.com/open-telemetry/otel-arrow/pull/2618](https://github.com/open-telemetry/otel-arrow/pull/2618) will review next day or two, hoping to merge <= Friday
  - The two approaches
    - This raises the requirements for clean shutdown: we can burden ourselves now, but would prefer not to. 2618 proposes to move forward without fixing our clean-shutdown challenges.
    - We may instead move forward with live reconfiguration, address clean-shutdown challenges as we move forward.
  - Proposal is to move forward with 2618; strengthen tests, especially shutdown under load for all components, to ensure clean shutdown.
  - Today, we have a low-level API for controlling the engine.
    - Built on that, HTTP endpoints for control
    - Built on that, a client/server “admin” SDK (protocol agnostic)
      - We could build an HTTP client or OpAmp or CLI with this.
