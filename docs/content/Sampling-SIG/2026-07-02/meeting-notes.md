## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Mike Goldsmith (Honeycomb)
- Yingrong (Honeycomb)
- Otmar (DynaTrace)
- Peter (Cisco)
- Chris M (Grafana)

### Agenda
- [Carlos][offline] [Amend Composite Sampler PR](https://github.com/open-telemetry/opentelemetry-specification/pull/5161) - it would be nice to get an additional review from an additional person from this group. Otherwise LGTM
  - Looks good to us
- [Mike] (As Josh complains about logs volume!)
  - Logs “DRAIN” algorithm, a contrib processor which auto-templatizes logs
  - This pairs well with logs dedup processor.
- [Mike] Dynamic Sampling PR and tracking issue
  - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/48899](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/48899)
  - [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/48898](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/48898)
- About storage extensions for collector samplers
  - PebbleDB has been proposed as a tails sampling
  - About retroactive sampling proposal
  - About load balance, shuffling, and multi-collector ingest patterns.
- About the [Go consistent sampling PR](https://github.com/open-telemetry/opentelemetry-go/pull/8123)
  - Josh will press on this.!
