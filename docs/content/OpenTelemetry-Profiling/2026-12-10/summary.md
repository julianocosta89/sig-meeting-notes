## Key Topics
- Profiling SDK proposal (generic, language-independent SDK design): judged as long, LLM-heavy, and lacking SIG pre-discussion; agreed to respond on the PR requesting changes and asking authors to join the Profiling SIG and explain their problem statement.
- Process/PID/container filtering in the eBPF Profiler (RFC from Roger/Grafana): debate over data correctness and maintenance burden; consensus leaned toward custom external probes and a collector observer pattern rather than an upstream filtering interface.
- Proto versioning for breaking changes: Nayef proposed catching semantic-only version bumps via an enum-based version field (vs. a Makefile-generated variable); Felix leaned toward the enum approach and a spec update.
- Profile protocol changes and pending work: the breaking-change PR was held back pending a collector proof of concept by Nayef; other items (well-known sample types, period type, profiler name/version resource attributes, field renaming) were reviewed or deferred.
- Next meeting skipped; period type discussion carried over to async work on Slack.

## Action Items
- Felix: reply to the Profiling SDK proposal PR with request-changes, asking the authors to join the SIG and share their problem statement.
- Nayef: run the collector proof of concept for detecting protocol version changes, then update the breaking-change PR to be mergeable.
- Nayef: raise a PR against the OTel spec to adopt the enum-based proto version approach.
- Roger: investigate custom probe and observer-pattern alternatives for filtering, check perf counter multiplexing limitations raised by Frederic, and reply on the RFC.
- Roger: follow up on guidelines for instrumentation scope versus profiler version attributes.
- Frederic: rebase and merge the pending PR after Florian's review; resolve the version-bump question.
- Florian: review Frederic's PR and open the field-renaming PR once Jonathan's change merges.
- Felix: review the well-known sample types PR and work on period type asynchronously, pinging people on Slack.

## Participants
Frederic Branczyk, Florian Lehner, Felix Geisendörfer, Jonathan Halliday (IBM), Ivo Anjo, Roger Coll, Alexey Alexandrov, Nayef Ghattas
