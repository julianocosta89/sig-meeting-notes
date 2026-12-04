## Meeting Notes

### Attendees
- Dylan
- Christopher
- Aaron
- Wolfgang
- Liudmila
- Siri

### Agenda
- [Tracking]()
- Parts
  - Can we merge tests? One approval should be enough [https://github.com/open-telemetry/semantic-conventions-genai/pull/583](https://github.com/open-telemetry/semantic-conventions-genai/pull/583), [https://github.com/open-telemetry/semantic-conventions-genai/pull/586](https://github.com/open-telemetry/semantic-conventions-genai/pull/586) ?
  - Generic part: [https://github.com/open-telemetry/semantic-conventions-genai/pull/584](https://github.com/open-telemetry/semantic-conventions-genai/pull/584)
    - What’s the point if it has a fixed type?
    - Principles for this
      - Producers should not produce truly generic parts (just to record something)
        - Generic is just placeholder/sentinel to keep the schema open. Shouldn’t be actually passed.
      - Producers MAY produce provider-specific parts not in semconv-genai that they document themselves
        - For example something not in semconv yet
      - List of types is open
- [dylan] Add span for cached embedding call ?
  - Python cache decorator
    - No network call
    - Valuable, but no precedent
    - [Let's  create tracking issue](https://github.com/open-telemetry/semantic-conventions/issues/1747)
- Reviews needed
  - formally defines `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT`
    - [https://github.com/open-telemetry/semantic-conventions-genai/pull/543](https://github.com/open-telemetry/semantic-conventions-genai/pull/543)
    - Maybe limit to env var for stabilization and add declarative config for general genai workstream
  - [PR 578](https://github.com/open-telemetry/semantic-conventions-genai/pull/578) - embedding duration rename
- Blocked
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/562 - inference operation](https://github.com/open-telemetry/semantic-conventions-genai/pull/562) - clarify scope
    - [aaron] ✅
      - Waiting for ack from Felix
- Agent vs workflow [https://github.com/open-telemetry/semantic-conventions-genai/pull/571](https://github.com/open-telemetry/semantic-conventions-genai/pull/571) (partial fix for [https://github.com/open-telemetry/semantic-conventions-genai/issues/477](https://github.com/open-telemetry/semantic-conventions-genai/issues/477))
- Usage metrics issues
  - Drop modality on reasoning counter? [https://github.com/open-telemetry/semantic-conventions-genai/issues/591](https://github.com/open-telemetry/semantic-conventions-genai/issues/591)
