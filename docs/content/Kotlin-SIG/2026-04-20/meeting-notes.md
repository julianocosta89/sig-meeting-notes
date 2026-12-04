## Meeting Notes

### Attendees
- Hanson Ho (Embrace)
- Jason (Splunk)
- Jamie (Embrace)

### Agenda
- Jamie: Release branch protection changes need review (taking same approach as opentelemetry-android)
  - Action: Jamie release after resolved
- Jamie: Bug reported in protobuf encoding: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/409](https://github.com/open-telemetry/opentelemetry-kotlin/issues/409)
  - Double/Float, Long/Int
  - We probably want to cast at point of input from our API
  - Ask how attributes are being set for this use-case
  - Java [https://github.com/open-telemetry/opentelemetry-java/pull/7973](https://github.com/open-telemetry/opentelemetry-java/pull/7973)
- Hanson: Semantic conventions release
  - Will be released as the new SDK is released and not independently
- Jamie: Talk about API stabilisation again? Some more milestones are created: [https://github.com/open-telemetry/opentelemetry-kotlin/milestones](https://github.com/open-telemetry/opentelemetry-kotlin/milestones)
  - Attributes probably priority, also Context/Resource next candidates?
  - Create issue for discussion, also potentially check against spec-compliance-matrix
- Carlos: Java SIG maintainers recommended NOT offering a global object by default, but offer it later on if/as needed (FYI it is a recommended but optional operation in the Spec)
  - However, if/when this gets added later, the lack of no-op objects may be problematic.
  - Already mentioned reasons:
    - Uniformity with other SIGs (e.g. Python).
    - For native instrumentation (e.g. Okhttp instrumenting their operations out-of-the-box), they need a no-op by default (and it can get cumbersome to do the differentiation between the no-op and an actual SDK when the user configures one).
