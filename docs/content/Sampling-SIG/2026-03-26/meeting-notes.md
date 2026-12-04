## Meeting Notes

### Attendees
- Peter F
- Josh M
- Chris Marchbanks
- Yuanyuan

### Agenda
- The discussion about th=0 and unknowns
  - Current span-metrics connector counts unknown threshold as 1
  - It also inserts an attribute with two values
    - Extrapolated (using adjusted counts)
    - Counted as 1 (legacy case)
  - If th=0, counts as 1 with extrapolated
  - Is it worth it to support a new state indicating “known zero”
- Review Yuanyuan’s PR [https://github.com/open-telemetry/opentelemetry-go-contrib/pull/8714](https://github.com/open-telemetry/opentelemetry-go-contrib/pull/8714)
