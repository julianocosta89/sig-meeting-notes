## Meeting Notes

### Attendees
- Jack Berg (Grafana )
- Nikola Grcevski (Grafana)
- [Jacob Aronoff](mailto:jacob@usetero.com) (Tero)

### Agenda
- Language SDK requirements for injection
  - PR or OTEP
    - See if we can get away with spec PR, rather than more complex OTEP path
  - Sketch of requirements
    - Can activate instrumentation via environment manipulation
    - Can package instrumentation in a way that facilitates this
    - Can detect version of runtime and version of instrumentation such that you can short circuit injection based on known incompatibilities
    - [jack]
      - Instrumentation goes to great lengths to short circuit rather than break the application. I.e. dependency requirements of instrumentation are obfuscated or avoided or otherwise don’t get in the way.
      - Spec compliance matrix entry
      - ??? Maintain smoke tests in
