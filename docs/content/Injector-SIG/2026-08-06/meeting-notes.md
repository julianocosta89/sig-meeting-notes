## Meeting Notes

### Attendees
- Antoine Toulme (Splunk)
- Michele Mancioppi (Dash0)
- Diego Hurtado (Dash0)
- Jack Berg (Grafana Labs)

### Agenda
- Still no news on s390x
- Diego is working on documentation for the injector.
- Issue with Python SDK and elastic
  - Conflict with older versions of the elastic client
  - Breaks the release train - no longer mix versions of python instrumentation releases because they conflict on the version of the SDK they are bound to.
  - Can happen with other languages (Java probably not since it is shipped as a monolithic agent) especially if you have contrib dependencies
  - Need policies about stable by default, upgrade and automatic injection
    - To discuss with the GC. Discuss retirement of libraries.
