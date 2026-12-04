## Meeting Notes

### Attendees
- Aaron
- Trask
- Mikolaj
- dylan
- Max

### Agenda
- [Tracking]()
- [Tatsuhiko (not in call)] Reviews: [#536](https://github.com/open-telemetry/semantic-conventions-genai/pull/536) (token histograms per option 1 in [#530](https://github.com/open-telemetry/semantic-conventions-genai/issues/530)), [#548](https://github.com/open-telemetry/semantic-conventions-genai/pull/548) ([#502](https://github.com/open-telemetry/semantic-conventions-genai/issues/502)), and conformance [#259](https://github.com/open-telemetry/semantic-conventions-conformance/pull/259) (mock fixtures for zero/failed calls, needed for the reference scenario).
  - AI Trask to review 536
- Reviews needed
  - Partial content (failures) [https://github.com/open-telemetry/semantic-conventions-genai/pull/459](https://github.com/open-telemetry/semantic-conventions-genai/pull/459)
    - 2 approvals, but from the same company
    - AI Trask to review
  - [PR #520](https://github.com/open-telemetry/semantic-conventions-genai/pull/520) defines the severity of the inference operation-details event included in [#511](https://github.com/open-telemetry/semantic-conventions-genai/issues/511).
    - 2 approvals, but from the same company
  - formally defines `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT`
    - [https://github.com/open-telemetry/semantic-conventions-genai/pull/543](https://github.com/open-telemetry/semantic-conventions-genai/pull/543)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/562 - inference operation](https://github.com/open-telemetry/semantic-conventions-genai/pull/562) - clarify scope
    - [aaron] ✅
  - [PR 521](https://github.com/open-telemetry/semantic-conventions-genai/pull/521) - inference duration rename
    - [aaron] ✅has
- [https://github.com/open-telemetry/semantic-conventions-genai/pull/571](https://github.com/open-telemetry/semantic-conventions-genai/pull/571) (partial fix for [https://github.com/open-telemetry/semantic-conventions-genai/issues/477](https://github.com/open-telemetry/semantic-conventions-genai/issues/477))
