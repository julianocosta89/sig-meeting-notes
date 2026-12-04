## Meeting Notes

### Attendees
- Christos Markou (Elastic)
- Igor Peschinskii (Datadog)
- Dónal O’Sullivan (Elastic)
- Braydon Kains (Google)
- Roger Coll (Elastic)

### Agenda
- [Igor] host.id PR [https://github.com/open-telemetry/semantic-conventions/pull/3916](https://github.com/open-telemetry/semantic-conventions/pull/3916)
- [Donal]
  - Process metrics missing from semconv
    - Process.disk.operations
      - In system namespace
    - Process.memory.utilization
      - In system namespace
    - Process.signals_pending
      - Can this instrumented via procfs
    - SIG decided we should add these metrics to process semconv asap
      - Its fine that they are in system, they are instrumented differently in process
  - Stability level for process scraper metrics
    - Move metrics to Beta
