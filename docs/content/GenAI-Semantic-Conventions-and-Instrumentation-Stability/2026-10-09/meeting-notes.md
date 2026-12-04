## Meeting Notes

### Attendees
- Aaron
- Trask
- Dylan
- Max
- Emil
- Surya

### Agenda
- [Tracking]()
- Please review from [PR dashboard](https://github.com/open-telemetry/semantic-conventions-genai/issues/204)
  - [aaron] Fixing parts [https://github.com/open-telemetry/semantic-conventions-genai/pull/584](https://github.com/open-telemetry/semantic-conventions-genai/pull/584)
    - Do the parts guarantee that it can be serialized as AnyValue?
    - [Aaron] I think any valid JSON is valid AnyValue, because it only allows the same scalars
    - [Dylan] what about for in the code -> AnyValue. We need to make sure the instrumentations can do
      - it e.g. datetime -> RFC string?
      - Arbitrary tool call arguments
      - [https://github.com/open-telemetry/opentelemetry-python-genai/pull/821](https://github.com/open-telemetry/opentelemetry-python-genai/pull/821)
      - TODO check general semconv repo if it has Date -> AnyValue specified
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/536](https://github.com/open-telemetry/semantic-conventions-genai/pull/536)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/560](https://github.com/open-telemetry/semantic-conventions-genai/pull/560)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/490](https://github.com/open-telemetry/semantic-conventions-genai/pull/490)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/579](https://github.com/open-telemetry/semantic-conventions-genai/pull/579)
