## Meeting Notes

### Attendees
- Josh MacDonald (Microsoft)
- Juan Vega (New Relic)
- Otmar E
- Peter F
- Chris M

### Agenda
- [Josh]: From this week’s Spec SIG
  - [Juliano, 10 min] [Trace verbosity proposal](https://julianocosta89.github.io/otel-span-verbosity/#proposal)
    - [jack] Similar to [OTEP: Instrumentation Stability API](https://github.com/open-telemetry/opentelemetry-specification/pull/5399).
      - We should not build both.
      - Instrumentation stability is cross signal and addresses other problems
    - Follow-up: OTEP that could be based on [OTEP: Instrumentation Stability API](https://github.com/open-telemetry/opentelemetry-specification/pull/5399) (or referring to it)
  - Two things:
    - How to connect the grandparent span and the grandchild span
    - How to know how many levels of ancestry are missing
  - If we know we are not collecting a span, we would like to propagate a context that tells the child
  - If adding attributes to spans; if we allow the grandparent span to become “current” it means SetAttributes() in context will apply to the wrong span
  - This calls for:
    - propagating the **last-sampled parent** span ID. The grandparent or first-ancestor that is sampled. *This is a specification extension.*
    - Added information: how many spans were skipped? This could be part of the tracestate, because it should cross inject/extract points.
    - OTOH, we could _simply_ replace the parent_span_id we currently store with the **nearest-sampled-ancestor parent** span ID.
- [Chris M] Working towards Jaeger Remote Sampler integrated with Consistent Probability Sampling 🎉 and will have a demo soon, expect next time.
- [Chris M] Ongoing work on `zc`: [Add zc sub-key to OpenTelemetry TraceState to mark spans with zero adjusted count · Issue #5407 · open-telemetry/opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-specification/issues/5407) discussed: we think this can be proposed w/o an OTEP.
