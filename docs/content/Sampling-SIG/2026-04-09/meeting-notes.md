## Meeting Notes

### Attendees
- Otmar
- Josh M
- Chris Marchbanks
- Yuanyuan

### Agenda
- Sampling SIG update:
  - OTEP 235 progress:
    - Merged to spec
    - Waiting for some implementations:
      - Have: JS, PY, GO, <TODO: check more>
      - Trying to get to parity with TraceIDRatioBased, W3C Level 2 randomness, and Random flag.
  - OTEP 250 and composable samplers
    - Not sure we have much progress
    - Likely, this was stalled because of declarative configuration
    - Maybe looking forward to OpAmp
    - Since declarative config is 1.0, now is the time
  - Collector sampling processors
    - Tail sampling processor: has new ownership (jmacd)
    - Tail sampling processor: storage extension (for disk store)
      - Extension will be trace-focused on PebbleDB
    - Trace pruning processor:
      - [Add Trace Span Pruning Processor by portertech · Pull Request #47277 · open-telemetry/opentelemetry-collector-contrib](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/47277)
      - Runs after tail sampling or after trace-grouping processor
      - Computes aggregates from duplicate trees
        - Collapses parallel-identical subtraces
        - With aggregate stats, outliers
    - Span to metrics processor
      - New update! Now recognizes OTEP 235 trace threshold.
  - Work in progress
    - Go SDK has suggestions about location for new TraceIdRatio sampler. Confusion!
    - TODO(jmacd): Review what languages have named their TraceIdRatioBased sampler. API naming question.
    - LINK: [https://github.com/open-telemetry/opentelemetry-go/pull/8123](https://github.com/open-telemetry/opentelemetry-go/pull/8123)
    - Referring to [https://opentelemetry.io/docs/specs/otel/trace/sdk/#probabilitysampler](https://opentelemetry.io/docs/specs/otel/trace/sdk/#probabilitysampler)
