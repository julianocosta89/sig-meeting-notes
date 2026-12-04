## Meeting Notes

### Attendees
- Josh
- Otmar
- Peter
- Carlos

### Agenda
- As pointed out by Trent Mick in the otel-sampling slack channel, the Java implementation of Composable CP Samplers uses different names than the spec proposal (Consistent… vs Composable…). How can we fix this with minimum friction?
  - Options considered:
    - Note in the spec that names are not finished (do nothing)
    - Fix the names when “consistent56” is changed
    - Third option (fix now) isn’t great
    - Python prototype used new names, Java using old names
  - Action: Josh will present this topic briefly in Spec SIG, ping slack
- Composite rate limited sampler (follow-on from previous meeting, discussion about tailsamplingprocessor’s “composite” rate-limit sampler).
  - Option A: Divide stream of spans into disjoint categories and apply fixed rates to each category
    - Example:
      - Category 1: spans with property A -> 100 spans/second
      - Category 2: spans with property B but not A -> 60 spans/second
      - Category 3: remaining spans (without property A and B) -> 40 spans/second
  - Option B: Define (relative) sampling weight for every span based on its attributes
    - Example:
      - Category 1: spans with property A -> w_1 = 100
      - Category 2: spans with property B but not A -> w_2 = 60
      - Category 3: remaining spans (without property A and B) -> w_3 = 40
      - Corresponding sampling probabilities are chosen proportional to their weight such that a global sampling rate (200 spans/second) is met
  - Commentary: Josh spoke with Sean Porter, current maintainer of tailsamplingprocessor. He says users don’t really understand this feature!
