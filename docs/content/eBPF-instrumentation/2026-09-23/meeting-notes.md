## Meeting Notes

### Attendees
- Nikola Grcevski (Grafana)
- Tyler Yahn (Splunk)
- Mike Dame (odigos)
- Nimrod Avni (Coralogix)
- Mario Macias (Grafana)
- Giuseppe Ognibene (Coralogix)
- Mattia Meleleo (Coralogix)
- Marc Tudurí (Grafana)

### Agenda
- [Mario] Proposal: remove `traces_host_info{cloud_host_id=”..”}` metric?
  - Fine with the removal.
- [Nikola] CI is the bottleneck - proposing merging the integration tests and running them on a single docker image.
- [Nikola] Should we enable some small large buffers by default or handle the small record buffers as large buffers in the code. Issue with Postgres and Rails.
- [Tyler] [v0.14.0](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/milestone/16) and the follow-up v1.0.0-rc.1
  - [Tyler]: [Generic tracer: prevent duplicate traceparent injection on pre-existing HTTP/2 and gRPC connections](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/2768)
