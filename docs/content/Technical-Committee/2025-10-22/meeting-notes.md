## Meeting Notes

### Attendees
- Josh S
- Liudmila
- David
- Reiley
- Armin
- Carlos
- Josh M

### Agenda
- [suereth] PHP donation due diligence: [Elastic PHP Donation: Due Diligence](https://docs.google.com/document/d/1LCe1g1yzhwu3qcWZOO9979HuJTe9RGHp3q42uqHYJqM/edit?tab=t.0#heading=h.wwnjy4r0b9o4)
  - Josh considers this as good to go, asking the TC to provide feedback.
- [suereth] Need owner for Due Diligence on: [https://github.com/open-telemetry/community/issues/2975](https://github.com/open-telemetry/community/issues/2975)
  - Who has knowledge about Android, Java, mobile?
  - [Liudmila] Jack should have the domain knowledge.
  - [Josh] Both Jack and Carlos should have the domain knowledge. However, Jack just did one review recently (also Liudmila, Reiley and Bogdan). It’ll be great to have someone who hasn’t done this recently.
  - [Carlos] will take it.
- [suereth] Zipkin support - [https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/trace/sdk_exporters/zipkin.md](https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/trace/sdk_exporters/zipkin.md)
  - [JoshS] One option is to reach out to Zipkin and see if we can support OTLP ingestion and deprecate Zipkin exporter.
  - [Reiley] At least for .NET, the download numbers indicate that we have Zipkin exporter users than Jaeger exporter users - even if the Jaeger exporter has been deprecated long time ago.
  - [Liudmila] Java has the largest user base of Zipkin, we should reach out to Java SIG. Will start a conversation with folks who will be affected.
  - [JoshS] what about events?
- [suereth] Profiling dictionary support
  - Discussions on how to model things, Profiling group avoiding using Resource due to lack of dictionary support.
  - Stateless - Dictionary needs to be sent every time.
  - Could we, in the future, share the dictionary for future calls? no
  - AIs
    - Tell Profiling SIG to fill out resource appropriately (per OTEL datamodel)
    - Allow dictionary support on resource (for profiling signal)
      - Future: figure out if we want this across all signals
