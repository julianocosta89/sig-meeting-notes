## Meeting Notes

### Attendees
- Hannah
- Kayla
- Xuan
- Matt
- Robb

### Agenda
- **OpenTelemetry [has canceled](https://github.com/open-telemetry/community/issues/3855) all meetings from Dec 21, 2026 - Jan 1, 2027. We’ll see you in the new year!**
- [Spec SIG](https://docs.google.com/document/d/1pdvPeKjA8v8w_fGKAN68JjWBmVJtPCpqdi9IZrd6eEo/preview) Update (max 15 min)
  - Future of deprecating span events is still up in the air (see notes)
  - Proxy settings for OTLP exporters [https://github.com/open-telemetry/opentelemetry-specification/pull/5415](https://github.com/open-telemetry/opentelemetry-specification/pull/5415)
- Core ([Issues](https://github.com/open-telemetry/opentelemetry-ruby/issues) / [PRs](https://github.com/open-telemetry/opentelemetry-ruby/pulls))
  - Will release the Core repo after the meeting today
  - [kayla] Review remaining work on Metrics Milestone
    - [https://github.com/open-telemetry/opentelemetry-ruby/milestone/11](https://github.com/open-telemetry/opentelemetry-ruby/milestone/11)
  - [kayla] Next major SDK release?
    - [https://github.com/open-telemetry/opentelemetry-ruby/pull/2520](https://github.com/open-telemetry/opentelemetry-ruby/pull/2520)
      - Add follow-up comment summarizing discussion (kayla)
    - Should we include metrics and/or logs in this release? (once stabilized)
      - Is there a gemspec conflicts_with option?
      - What are the consequences of adding stable metrics and logs to the 1.x SDK?
  - [kayla] Sync up API and SDK version numbers?
    - [https://github.com/open-telemetry/opentelemetry-ruby/pull/2539](https://github.com/open-telemetry/opentelemetry-ruby/pull/2539)
      - Robb will summarize our discussion and add it as a comment on the PR
- Contrib ([Issues](https://github.com/open-telemetry/opentelemetry-ruby-contrib/issues) / [PRs](https://github.com/open-telemetry/opentelemetry-ruby-contrib/pulls))
  - [https://github.com/open-telemetry/opentelemetry-ruby-contrib/pull/2769](https://github.com/open-telemetry/opentelemetry-ruby-contrib/pull/2769)
    - Don’t want to bump this until we’re using the new schema URL in the base instrumentation
    - Attributes on instrumentation scope are a different case, and we need to look into this further before we decide to add them
    - Schema URLs are blocking the semconv opt in environment variable, so we want to get that adopted first
- Auto Instrumentation ([Issues](https://github.com/open-telemetry/opentelemetry-ruby-instrumentation/issues) / [PRs](https://github.com/open-telemetry/opentelemetry-ruby-instrumentation/pulls))
  - TracePoint merge conflicts need to be resolved, then will start the release
- Burning questions?
  - AI PR review descriptions bypassing checkbox
    - Don’t do anything automated
    - Request reviews from co-pilot for first pass on things (balanced level)
      - Good for first time contributors who might be bots
      - We can do the second pass, then we can see if the contributor is still engaged
    - If people did not use the template, maybe request a review from co-pilot, can you please use the PR template and check the box that you’re human
    - Then, see what happens. If it stays as it is, then we’re free to ignore it. If the change is something we want, we can engage with the robot until it’s finished.
    - Could use a saved reply
    - We should also hold ourselves to this same standard
    - Is there something about our Agents file that isn’t picked up with Codex?
    - CNCF SLACK: Is there a way to see in the repos we’re maintainers for what Copilot spend looks like? (Robb will ask)
- ✨ Happy Reports ✨
