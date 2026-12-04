## Meeting Notes

### Attendees
- Trask
- Robert
- Liudmila

### Agenda
- [trask] [Default severity for exception events](https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/16259/changes#diff-c2f4ce648dd47c21b965387aec350b94b5aad791f0093b746af53e290d418fa4)
  - Based on local root doesn’t work so well because can’t detect via API
  - Better to have the SDK handle this instead of requiring every instrumentation to handle it
  - Severity is contextual
    - Local root is one possible strategy
    - Support multiple strategies
  - Option A
    - Instrumentation sets severity
    - SDK overrides severity based on strategy
    - How does that overlap with isEnabled(Severity, EventName, Context)
      - isEnabled can also use same strategy
    - Could say can only override to lower the severity
    - Losing opportunity for optimization by not setting correct Severity up front
  - Option B
  - Option C
    - “isEnabled returns severity”
  - Instrumentation
- [liudmila] Semconv severity and naming [https://github.com/open-telemetry/semantic-conventions/pull/3311](https://github.com/open-telemetry/semantic-conventions/pull/3311)
- [liudmila] Event body thread on slack [https://cloud-native.slack.com/archives/C0697EXNTL3/p1771855140241789](https://cloud-native.slack.com/archives/C0697EXNTL3/p1771855140241789)
