## Meeting Notes

### Attendees
- Aaron
- Liudmila
- Trask
- Kalaivani
- dylan

### Agenda
- Null vs absent [https://github.com/open-telemetry/semantic-conventions-genai/pull/771](https://github.com/open-telemetry/semantic-conventions-genai/pull/771)
  - Make sure Nulls in arrays are preserved
  - Default: don't set Nulls; Instrumentations MAY apply language-specific logic to preserve Nulls if they believe they are meaningful
