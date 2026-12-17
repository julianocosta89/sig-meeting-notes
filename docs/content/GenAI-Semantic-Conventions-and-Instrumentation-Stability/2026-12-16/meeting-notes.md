## Meeting Notes

### Attendees
- Trask Stalnaker
- Liudmila
- Max
- Serge
- Aaron
- Dylan

### Agenda
- Status codes
  - Gen_ai.response.status_code -> maybe raw
    - Motivation: status_code is DB and RPC is raw provider-specific code
    - Gen_ai.response.status_canonical? -> normalized
  - https://opentelemetry.io/docs/specs/semconv/rpc/rpc-spans/#rpc-client-span
  - [https://opentelemetry.io/docs/specs/semconv/rpc/grpc/](https://opentelemetry.io/docs/specs/semconv/rpc/grpc/)
- [dylan] genai context: [https://github.com/open-telemetry/opentelemetry-python-genai/pull/1297](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1297)
  - 3rd party instrumentation
    - Util-genai
      - Otel-instrumentation
        - Genai-context
        - Otel-api
      - Genai-context ?
