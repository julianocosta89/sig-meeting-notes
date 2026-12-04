## Meeting Notes

### Attendees
- Madhav
- Steve
- Trask
- Matthew
- Liudmila

### Agenda
- What's an error
  - Defaults + configuration
    - OTel and gRPC could have different defaults
    - gRPC can provide option to enable otel-flavored
- Madhav is to share public gRFC for this
- DEADLINE_EXCEEDED + configuration
  - [https://github.com/open-telemetry/semantic-conventions/pull/4116/](https://github.com/open-telemetry/semantic-conventions/pull/4116/)
- Bucket boundaries
  - gRPC OTel to use the same set of default boundaries as gRPC native
    - Matthew to follow up
  - Common: add a couple of lower & less ranges
