## Meeting Notes

### Attendees
- Josh
- Peter
- Carlos

### Agenda
- Admin: [https://github.com/open-telemetry/community/pull/2817](https://github.com/open-telemetry/community/pull/2817)
- Idea: let’s list requirements for community owned sampling component(s), which would reside in the Collector.
  - Item: for a fixed probability sampler, we have the Collector’s probabilisticsampling processor, but it has no rule base.
  - We know that users can configure filter and transform processors to configure sampling “priority”, and then we can have a simple sampling component do the logic work.
  - We need rate limit, we need it to be based on tail sampling. There were two goals with consistent probability sampling: (1) a span-to-metric pipeline, (2) as many complete traces as possible.
  - Step 1: upgrade the tail sampling processor (as it exists today) so that it knows about OTEP 235. This may require modifications, e.g., change rate-limiter algorithms to be consistent.
  - Now this processor can calculate statistics about all traces and spans; nevermind child spans for now, only looking at root spans.
  - Version 2 idea: Josh’s idea: create one component that is both a tail sampler and a sampling configuration server, it’s a feedback loop modeled on DataDog sampler, like Jaeger remote sampler, like Refinery. Peter thinks we should not reinvent anything, wait for OpAmp to be available for sampler configuration.
  - Version 1: rate-limited sampling of traces via tail sampling processor rules. The engine has some flexibility, customers can configure it. This leaves us in a place where SDKs can be configured to additionally lower cost, but this is a second-order consideration.
  - OK, so! What we need is just to update the tail sampling processor. The problem, or missing piece, is the need for rate-limits. The algorithm is more difficult in this setting, because it needs no memory, just an instantaneous update.
  - Because spans arrive in batches, we need more refinement. Rough explanation for how it worked:
    - Two-step sampling: step 1 rule-based policies using R & P,  classify traces e.g. “all traces with errors” or “all high-latency traces”
    - Step 2: merge streams and re-sample to achieve the intended average.
  - Here we are:
- Josh says: We need a blog post!
- Admin: we will not “pause” this group, just let it continue at every-other week pace.
