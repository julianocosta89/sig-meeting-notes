## Meeting Notes

### Attendees
- Trask
- Robert
- Liudmila

### Agenda
- [Robert] PTAL [https://github.com/open-telemetry/opentelemetry.io/pull/9342/](https://github.com/open-telemetry/opentelemetry.io/pull/9342/)
  - [OTEL_SEMCONV_EXCEPTION_SIGNAL_OPT_IN](https://github.com/open-telemetry/semantic-conventions/pull/3410)
- [Robert] In order to help following [https://opentelemetry.io/docs/specs/semconv/general/recording-errors/#recording-exceptions](https://opentelemetry.io/docs/specs/semconv/general/recording-errors/#recording-exceptions), we may add something like span.endWithException to Trace API (similar to setException for Logs API) or maybe span.recordException should work differently (add the error/exception attributes, the behavior could be controlled e.g. via env var for backwards-compatibility)
  - setStatus(exception):
    - sets (ERROR, ex.message)
    - Maybe if there is no error.type then set it
  - Do we want to report exception attrs on spans
    - Previously didn't agree to this because of inconsistency
  - Logs:
    - Having error.type and exception.type is duplicative but consistent and useful
- [trask] [Reporting logger name, log bridge name and version](https://github.com/open-telemetry/semantic-conventions/issues/1550)
