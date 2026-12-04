## Meeting Notes

### Attendees
- Nikola Grcevski (Grafana)
- Bastian Krol (Dash0)
- Michele Mancioppi (Dash0)
- Antoine Toulme (Splunk)
- Jacob Aronoff (Tero)

### Agenda
- No PRs open!
- Jacob: docs on [opentelemetry.io](http://opentelemetry.io)
- Antoine: update on s390x
  - still in legal discussions
  - qemu is ok to try meanwhile
- Stable?
  - Packages
  - Operator - use the injector with a proof in the field
  - ties to declarative config
  - [https://github.com/open-telemetry/opentelemetry-injector/issues/199](https://github.com/open-telemetry/opentelemetry-injector/issues/199)
  - Document a breaking change, API contract
    - Config interface
    - Location of files
    - Env vars
    - Michele: automatically injectable
  - Discussion and next steps:
    - Defining configuration explicitly instead of grown into the current form
    - Commit to a date?
    - CFP for KubeCon EU
- Jacob: Zig update
