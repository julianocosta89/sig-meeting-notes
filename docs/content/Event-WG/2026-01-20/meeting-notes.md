## Meeting Notes

### Attendees
- Liudmila (first 30 mins)
- Trask
- Robert (15 min late)

### Agenda
- Exceptions, errors, and span events:
  - Deprecate `error.message`: [https://github.com/open-telemetry/semantic-conventions/pull/3308](https://github.com/open-telemetry/semantic-conventions/pull/3308)
  - `Exception.message` is sensitive
  - Update log-based exception doc with severity and event name [https://github.com/open-telemetry/semantic-conventions/pull/3311](https://github.com/open-telemetry/semantic-conventions/pull/3311)
    - Event name is a grouping key
    - Name starts with `exception.*`  is a possibility
