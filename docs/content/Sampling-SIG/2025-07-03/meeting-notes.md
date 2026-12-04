## Meeting Notes

### Attendees
- Josh
- Peter
- Otmar
- Kent
- Yuanyuan
- Carlos

### Agenda
- Clarifications and small change for OTEP 250: [https://github.com/open-telemetry/opentelemetry-specification/pull/4569](https://github.com/open-telemetry/opentelemetry-specification/pull/4569)
  - About the behavior of sampling when there is no T-value present; provided the sampling flag is set, concern is that we cannot say anything about the randomness value, its distribution.
  - Initial assumption: if the threshold is not set, we can still assume the randomness value is set.
  - However, if we use the randomness value to set a T-value in this case?
  - We have to assume that randomness was used to set the sampled flag in this case, and without knowing the T value the randomness is suspect, likely not distributed uniformly.
  - Therefore, the change above proposes to synthesize a new randomness value, to be used in this situation. We cannot attach this randomness value to the span, it would be even worse to do that. (We also do not insert the threshold.)
- Random questions about tail sampling processor
  - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/40832](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/40832)
  - Josh wants to know how to limit space and rate of traces in a tail sampler.
  - We assume OTEP-235 is being used in SDKs, spans may arrive with different thresholds because of independent sampling in SDKs.
  - We want to choose a limited number of traces from this stream.
  - What I did: use a weighted sampling algorithm (Varopt) to choose randomly from the traces. Applied a `sampling.tail.adjusted_count` attribute (e.g., 1.5 when ⅔ of traces survive).
  - Yuanyuan: two cases, one is spans come with known threshold & randomness values (sampled by “conforming” samplers in earlier stages),  one can apply the “combined” sampling probability (multiplication/product of both probabilities). If spans do not carry know threshold/randomness value, we choose a different randomness value and/or sampling algorithm, using the probability at this stage. There is a non-zero chance that a clash occurs and we sample wrong. In practice, the chance is low.
  - What Peter described: has a system based on old R- and P-values. If you have accumulated 100 traces and want to have 25 traces. So to decrease traces by 4x to 25%. For each span, take threshold, convert to probability, multiple, change back into threshold.  If all spans have same threshold, no traces are broken by this.
  - What Kent described: Refinery makes trace-level decisions, will preserve all-or-none. Trace-level decisions are probability-based, but not consistent w/ OTEP 235.
  - Otmar: Peter’s technique works, it’s not the only way (preserving proportions). We could also try to balance probabilities, implies use of weights. This may not always be achievable. (Josh asks how do you pin down threshold?)
  - Peter: randomness values are only uniform random between threshold and maximum value. We are describing two categories of second-stage sampling (Which we already have terms for): proportional and equalizing.
  - Kent: this gets complicated with throughput sampling when you have late spans and changing data volumes. If you want to make sure that you continue to make the same decisions for traces that passed through earlier, you have to keep a record of the sampling decisions that were made on a per-trace basis.
  - Josh: Otmar referred to a paper on threshold sampling, let’s find it.
