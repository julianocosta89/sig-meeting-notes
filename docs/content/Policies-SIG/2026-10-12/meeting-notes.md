## Meeting Notes

### Attendees
- Josh Suereth
- Jack Shirazi (Elastic)

### Agenda
- Jacob OOO - still working on [https://github.com/open-telemetry/opentelemetry-proto/pull/865](https://github.com/open-telemetry/opentelemetry-proto/pull/865)
- Long discussion on SDK vs. Collector
  - What should be shared what isn't?
  - Is "Filter" and "Disable" the same policy?
  - Is "Enable instrumentation" a new policy type?
  - What about "Log Level" selection? (not quite a real filter, has built in hierarchy)
  - Next Steps:
    - Propose what policies are truly different from the proposed.
    - Ensure proposed policies are SDK friendly.
