## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Yuanyuan Zhao (Independent)
- Chris Marchbanks (Grafana Labs)
- Peter Findeisen (Cisco)
- Otmar Ertl (Dynatrace)

### Agenda
- Josh’s wishlist: a Collector sampler that does sampling and serves SDK sampling configuration in a feedback loop.
  - This would use the declarative configuration that Peter introduced like [opentelemetry-configuration/schema/tracer_provider.yaml at main · open-telemetry/opentelemetry-configuration](https://github.com/open-telemetry/opentelemetry-configuration/blob/main/schema/tracer_provider.yaml)
  - Main challenge is to return sampling instructions through the response channel or a side-channel. Jaeger uses a side-channel. DataDog Agent uses a direct response.
  - Can we use Jaeger remote? Idea is to experiment with a Collector extension that:
    - Advertises on port N for JRS
    - Talks to the Collector sampling processors, which give it feedback
