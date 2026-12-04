## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Yuanyuan Zhao (Independent)
- Chris Marchbanks (Grafana Labs)
- Peter Findeisen (Cisco)
- Otmar Ertl (Dynatrace)

### Agenda
- Talk about Slack threads
  - [[processor/adaptive_tail_sampling] fleet-wide goal_throughput via fleet-size division · Issue #50577 · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50577)
  - [feat(samplers/jaegerremote): add opt-in probability sampling by csmarchbanks · Pull Request #9847 · open-telemetry/opentelemetry-go-contrib](https://github.com/open-telemetry/opentelemetry-go-contrib/pull/9847)
- About adaptive sampling and feedback to Jaeger remote samplers from tail samplers.
- About  9847:
  - When rate limiting (using Jaeger’s token-bucket config), “th” is erased.
