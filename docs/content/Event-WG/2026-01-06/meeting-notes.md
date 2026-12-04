## Meeting Notes

### Attendees
- Liudmila
- Trask

### Agenda
- Review [https://github.com/open-telemetry/semantic-conventions/pull/3228](https://github.com/open-telemetry/semantic-conventions/pull/3228)
- [https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/4430-span-event-api-deprecation-plan.md](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/4430-span-event-api-deprecation-plan.md)
  - What’s remaining
  - Add SetException function on LogRecordBuilder
- Error vs Exception - terminology
  - Span has status, logs have severity, metrics  have none
    - Error.type is cross-signal correlation
  - Error.type < - >  Exception.type
    - connection_reset_by_peer vs SocketException
    - 404 vs none
    - 503 vs HttpRequestException
    - Error.type means an error - should only be logged at error?
    - Exception.type can be present in info/debug/etc
    - Strong justification for having two attrs
  - Error.message < - > Exception.message
    - Got error from RPC server like {code: 42, message: foo}, Exception is RpcException with message "Got error from server, content: foo"
    - Not present on metrics
    - Appears in span status description
    - Logs have message property already!
      - All the content of the log is the message
      - Confusing on logs - mixes severity and
    - What if we don't need error.message
      - Feature_flag.response.message
      - Grpc.response.description
      - ...
  - Exception.stacktrace
  - We need both:
    - Question is how to make it consistent
- Catch (Exception ex) {
