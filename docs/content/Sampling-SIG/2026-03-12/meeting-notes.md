## Meeting Notes

### Attendees
- Peter F
- Josh M
- Otmar E
- Chris Marchbanks

### Agenda
- Talk about “partial trace sampling”, about Jaeger remote sampling
  - Background: Peter worked on OTEP 250 which covered some requirements for partial trace sampling. The intention was to work towards declarative configuration.
    - Some push-back was felt. Many companies do not want to accept or work with partial traces.
    - We anticipate that OpAmp with support for declarative configuration support of the “agent” to configure sampling
  - Paper on partial tracing is fairly old now, vision for the future
    - [opentelemetry-specification/oteps/trace/4673-experimental-probability-sampling.md at main · open-telemetry/opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/trace/4673-experimental-probability-sampling.md) talks about producer and consumer recommendations, mainly the important mode here is “sub-trace completeness”.
  - Josh talks about Goode-Turing frequency estimates, Anne Chao’s research into frequency estimates, expectation maximization algorithms, Jaeger remote sampling, correspondence analysis. Chris will dig in!
