## Meeting Notes

### Agenda
- Draft blog post [https://github.com/open-telemetry/opentelemetry.io/pull/7735](https://github.com/open-telemetry/opentelemetry.io/pull/7735)
  - Suggestions from Carlos and Juraci
    - Make this a two-part post:
    - Part 1: “Hi this is OTel and we sample”
    - Part 2: More of the content in the PR 7735
  - Yuanyuan: a roadmap will be good for users!
    - Maybe “coordinated” is confusing
    - Are we only focused on traces? Shouldn’t we say something about logs?
    - How about logs and metrics? We can see this work for logs (e.g. the probabilistic sampler processor), but it’s not in the specification.
    - Open question: how do we address other signals
  - Kent:
    - Hears from customers: fear FEAR around sampling means losing important or vital information
    - How to tell customers that when they are debugging something particular, sampling will (likely) not harm. Reduce precision to reduce cost -> statistics say it doesn’t matter.
    - Nervousness about one piece of missing information e.g., the cosmic ray problem.
    - The idea that if something rare is lost it is either imaginary or will happen again.
  - Peter: too much math! Might scare people.
    - An introductory post should be lightweight, for customers.
    - Simplify, pointers to advanced material. “56” does is enough don’t dwell on error rates.
- From Slack [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/41877](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/41877)
  - High-level: the idea is to make sure rare things pass through, by some definition.
  - Kent: talking about the refinery, “EMA” (exponential moving average…)
    - This adjusts sampling probabilities dynamically, always ensures
    - This may be an effort to do something similar.
  - YY: Datadog has a “Rare” sampler policy, triggers to bypass uniform sampling when a signature is unique within an interval.
