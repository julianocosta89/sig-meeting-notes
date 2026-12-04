## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Peter F (Splunk–first half)
- Otmar Ertl (Dynatrace)
- Andreas Gruber (Dynatrace)
- Yuanyuan Zhao (DataDog)

### Agenda
- Go sampler: [https://github.com/open-telemetry/opentelemetry-go/pull/8123#top](https://github.com/open-telemetry/opentelemetry-go/pull/8123#top) merged
- FYI: OpenTelemetry profiles means sampling algorithms
  - [https://github.com/jemalloc/jemalloc/blob/dev/doc_internal/PROFILING_INTERNALS.md](https://github.com/jemalloc/jemalloc/blob/dev/doc_internal/PROFILING_INTERNALS.md)
  - [https://github.com/google/tcmalloc/blob/master/docs/sampling.md](https://github.com/google/tcmalloc/blob/master/docs/sampling.md)
  - [https://github.com/open-telemetry/opentelemetry-ebpf-profiler/blob/main/design-docs/00003-memory-profiling/README.md](https://github.com/open-telemetry/opentelemetry-ebpf-profiler/blob/main/design-docs/00003-memory-profiling/README.md)
- Zoom room confusion!
- Discussion about [opentelemetry-collector-contrib/processor/adaptivetailsamplingprocessor at main · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/adaptivetailsamplingprocessor)
- Next time: what do we want to see for sampling SIG:
  - Talk of feedback between Collector and SDK (e.g., like DataDog agent or Jaeger remote); hypothesis is that OTel would like to have a sampler processor that serves an OpAmp control plane for SDKs
