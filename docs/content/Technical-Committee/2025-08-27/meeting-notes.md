## Meeting Notes

### Attendees
- Reiley
- Tigran
- Armin
- Josh Suereth
- Liudmila
- Carlos

### Agenda
- [suereth] PHP Donation Due Diligence - Ask the PHP maintainers
  - Draft Document: [Elastic PHP Donation: Due Diligence](https://docs.google.com/document/d/1LCe1g1yzhwu3qcWZOO9979HuJTe9RGHp3q42uqHYJqM/edit?tab=t.0)
  - *Note: Guests arriving for discussion*
- [suereth] Triage proto repository
  - High Level
    - Consuming protos is confusing and could use some clarification fixes
    - Metrics needs a round of cleanup / "phase 2" efforts
    - Documentation clarity
    - "others"
  - Details
    - Lack of proto packaging for languages or packaging issues
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/670](https://github.com/open-telemetry/opentelemetry-proto/issues/670)
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/638](https://github.com/open-telemetry/opentelemetry-proto/issues/638)
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/604](https://github.com/open-telemetry/opentelemetry-proto/issues/604)
      - [open api] [https://github.com/open-telemetry/opentelemetry-proto/issues/517](https://github.com/open-telemetry/opentelemetry-proto/issues/517)
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/434](https://github.com/open-telemetry/opentelemetry-proto/issues/434)
    - Error / Retry semantics
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/640](https://github.com/open-telemetry/opentelemetry-proto/issues/640)
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/624](https://github.com/open-telemetry/opentelemetry-proto/issues/624)
    - Features
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/524](https://github.com/open-telemetry/opentelemetry-proto/issues/524)
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/515](https://github.com/open-telemetry/opentelemetry-proto/issues/515) <- map<string,Value> vs. repeated KeyValue
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/166](https://github.com/open-telemetry/opentelemetry-proto/issues/166) - Sampled flag on Span
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/470](https://github.com/open-telemetry/opentelemetry-proto/issues/470) - Partial retry capabilities
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/507](https://github.com/open-telemetry/opentelemetry-proto/issues/507) - Span sampled flag + sampling decisions
    - Cleanups
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/207](https://github.com/open-telemetry/opentelemetry-proto/issues/207) - comment style
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/460](https://github.com/open-telemetry/opentelemetry-proto/issues/460) - document how fixed64 is encoded in JSON
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/506](https://github.com/open-telemetry/opentelemetry-proto/issues/506) - improve error code usage documentation
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/680](https://github.com/open-telemetry/opentelemetry-proto/issues/680) - Doc restructuring
    - Metric Cleanups / features
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/286](https://github.com/open-telemetry/opentelemetry-proto/issues/286) - Metrics - allowing "int" then "double" for same timeseries
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/303](https://github.com/open-telemetry/opentelemetry-proto/issues/303) - Histograms with negative measurements
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/188](https://github.com/open-telemetry/opentelemetry-proto/issues/188) - metric description
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/319](https://github.com/open-telemetry/opentelemetry-proto/issues/319) - More confusion on "int" vs. "double" for timeseries.
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/675](https://github.com/open-telemetry/opentelemetry-proto/issues/675) - Multivariate metrics (sort of)
    - Best Practices
      - [https://github.com/open-telemetry/opentelemetry-proto/issues/431](https://github.com/open-telemetry/opentelemetry-proto/issues/431) - Don't expose proto-generated libraries as "stable" without including the version of protoc.
- [reiley] Do we want to provide TC help on [https://github.com/open-telemetry/opentelemetry-specification/pull/4318](https://github.com/open-telemetry/opentelemetry-specification/pull/4318)?
