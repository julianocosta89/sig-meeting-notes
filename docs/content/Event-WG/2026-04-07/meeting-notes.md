## Meeting Notes

### Attendees
- Liudmila
- Robert
- Trask

### Agenda
- SemConv: [Exception / error.type: suggest unwrapping 'junk' exceptions #3588](https://github.com/open-telemetry/semantic-conventions/issues/3588)
  - AFAIK we already have it in Go and Java
  - Waiting for triaging before making a PR in semconv
  - AI [Robert]: Create a PR
- Spec: [[Logs] Add event to span event bridge #5006](https://github.com/open-telemetry/opentelemetry-specification/pull/5006)
  - Related to deprecating both Span.RecordException and Span.AddEvent
  - Additional processors as follow-up if there is a pushback from users
  - Simplify the bridge (we do not need to add new attributes)
- Spec: [Add Span.SetErrorStatus method #5005](https://github.com/open-telemetry/opentelemetry-specification/issues/5005)
  - Related to deprecating Span.RecordException
  - This would be already helpful in Go instrumentations
  - No prototype yet, I can create one for next week, but wanted to discuss it first
  - We do not always want “error.type” as the “exception.type” (the type from the language runtime). We need to have possibility to set it manually
    - If someone adds “error.type” as attribute then it should have precedence over calculating from the exception/error object
    - Optional parameter to set “error.type” manually
