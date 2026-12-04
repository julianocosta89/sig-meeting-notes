## Meeting Notes

### Attendees
- Jacob Aronoff (Cribl)
- Jack Shirazi (Elastic)
- Isha Bhardwaj ( Devtron)
- Raphael Menderico (Google)

### Agenda
- Post-transformation filter [PR](https://github.com/jaronoff97/opentelemetry-proto/pull/14)
- [jack s] policy delivery
  - OpAMP
    - We should be more specific about how this is delivered via mechanisms like OpAMP
    - We should specify a key value pair in the attributes
  - Http
    - Same thing, we should specify some specific request/response body
  - File
    - We should define the expected structure here
    - JSON is fine here
    - We should specify some merging semantics
    - If binary comes pre-configured with a policy can another provider override it?
      - It is always a full override
      - There is a possibility of two of the same priority providers responding with a policy of the same ID
  - [Jack’s previous investigations of issues](https://github.com/open-telemetry/opentelemetry-specification/issues/5218)
- [jack s] existing implementations
