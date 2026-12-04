## Meeting Notes

### Attendees
- Nathan Smith
- Matthieu Noirbusson
- Jan Korona

### Agenda
- [https://github.com/open-telemetry/opentelemetry-collector/issues/14284](https://github.com/open-telemetry/opentelemetry-collector/issues/14284)
  - How to handle Identity attribute disabled while its entity is enabled ?
    - Options: Throw an error on config load? Drop silently? - We should discuss at next meeting when more people are present.
  - Relationships to a disabled entity
    - Disabled target, enabled dependent.
      - Cascade
      - Drop the link only
      - Validation error
