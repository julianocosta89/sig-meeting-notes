## Meeting Notes

### Attendees
- Robert
- Liudmila
- Trask

### Agenda
- [Robert] [Update exception recording guidelines to not use span events #3256](https://github.com/open-telemetry/semantic-conventions/pull/3256)
  - Any blockers?
  - [https://github.com/open-telemetry/semantic-conventions/pull/3256#discussion_r2688850777](https://github.com/open-telemetry/semantic-conventions/pull/3256#discussion_r2688850777) is there anything to do here?
- [Liudmila] Exception naming [https://github.com/open-telemetry/semantic-conventions/pull/3311](https://github.com/open-telemetry/semantic-conventions/pull/3311)
  - How to name event
    - Event name is a grouping key
      - Can also look for exception.* attributes, just more efficient
    - Name starts with `exception.*`  is a possibility
    - Option 1: it's a log record in generic case (no event name)
      - Fallback if there no convention for it
    - Option 2: it's `exception`
      - Not future-proof (changing it is breaking) compared to Option 1
      - Not essential
    - Option 3: it's specific to what failed, e.g. `http.server.exception | error`
      - Do we need to define them in semconv
        - What granularity?
        - Should be unified, so yes - semantically meaningful
        - You can convert events to metrics by name if you want to, event name becomes metric name
      - Instr can go stable without it being stable in semconv
      - Can we send PR that starts adding these events separately from generalization
        - Good way to test it in the community
        - Liudmila will send for HTTP
          - Error.type and exception attributes, the rest will come later
          - The first goal is to replace span events, we can build on this
        - Do you have to capture exception if 404 is communicated in this way
          - Consider something along the lines of [https://github.com/lmolkova/opentelemetry-specification/blob/0be3bc3fdee1a6bdcf129ee6ceb19ff02d070e62/oteps/4333-recording-exceptions-on-logs.md?plain=1#L140](https://github.com/lmolkova/opentelemetry-specification/blob/0be3bc3fdee1a6bdcf129ee6ceb19ff02d070e62/oteps/4333-recording-exceptions-on-logs.md?plain=1#L140)
    - Option 2.5:
      - It's specific but starts with `exception*`
- [Liudmila] SemConv roadmap:
  - What should/can we stabilize in the scope of logs
    - [https://github.com/pellared/semantic-conventions/blob/main/docs/general/events.md](https://github.com/pellared/semantic-conventions/blob/main/docs/general/events.md)
      - Liudmila will dig up issues on body and others
    - [https://github.com/pellared/semantic-conventions/blob/main/docs/general/logs.md](https://github.com/pellared/semantic-conventions/blob/main/docs/general/logs.md)
    - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/exceptions/exceptions-logs.md)
    - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/recording-errors.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/recording-errors.md)
      - Stabilize spans and metrics first
      - Let's target making it stable
      - Dependencies on the above
