## Meeting Notes

### Attendees
- Peter F
- Yuanyuan Z
- Josh M
- Kent Q
- Otmar E
- Chris Marchbanks

### Agenda
- Kent Q waves
- Chris M is a Prometheus maintainer, spending more time on tracing, coming up to speed!
  - Interest in partial trace sampling
  - We will work on tail sampling
- Update on span-to-metrics with adjusted counts
  - Comments received, PR approved by Josh
  - Should merge soon
- Update on Go SDK with random flag, randomness requirements
  - There is a complication, an issue was filed, someone else stepped in
  - Current PR is open with small step forward in review
- Carlos: ALWAYS_RECORD sampler decision.
  - Several prototypes exist.
- Off-topic:
  - Josh & Otmar & Chris discuss exponential histogram table lookup algorithms, how we think about +Inf (is it in the same bucket as MaxFloat64?), practical limits on scale, and the use of a 0-sentinel to handle the upper-inclusive boundary condition without a special case. ([WIP Rust table lookup reference impl](https://github.com/jmacd/rust-expohisto/tree/jmacd/v1))
