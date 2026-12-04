## Meeting Notes

### Attendees
- Tigran
- JoshS
- Jack
- David
- Armin
- Reiley
- Liudmila

### Agenda
- Spec inbox: empty
- Community inbox: empty
- [josh] Profiling + Dictionaries in OTLP
  - What’s reasonable to ask of the profiling SIG?
    - Fair to ask benchmarks / justify
    - Not fair to not read benchmarks before blocking
  - Need to take some time to understand profiling
  - [josh] Data model is important, representation on wire secondary
    - Dictionary needs to be shared across all the process or it becomes very unwieldy
    - Dictionary is shared symbol table used throughout payload, not just a table for payload
    - Original ask was to include resource attributes in the dictionary so profile resource could be consistent with the rest of profile message structures. Has since changed to making a shared dictionary for entire message.
  - What needs to be consistent? What does not?
    - Do we expect collector to manipulate profile resource / scopes similar to metrics, logs, traces?
    - Do we expect collector processors to operate on profiles similar to metrics, logs, traces?
  - [jack] Straw man:
    - Encode profile resource and scope same as metric, log, and traces
    - Treat the lower level profile data type (i.e. the equivalent of LogRecord, metric DataPoint, Span) as a sort of “black box” which the collector doesn’t attempt to manipulate via standard processors (i.e. no OTTL manipulation via transform processor, not attribute processor, etc)
    - If needed, collector can add profile specific processors for profile specific tasks
    - From collector standpoint, no need to solve problem of how to expose dictionary manipulation via pdata
- https://github.com/open-telemetry/opentelemetry-specification/pull/4665
