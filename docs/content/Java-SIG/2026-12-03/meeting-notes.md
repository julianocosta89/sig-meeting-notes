## Meeting Notes

### Attendees
- Jonathan Halliday (IBM)
- Jay DeLuca (Grafana Labs)
- Trask Stalnaker (Microsoft)
- Pranav Sharma (Google)
- Jack Shirazi (Elastic)
- Sylvain Juge (Elastic)
- Jason (Splunk)
- Peter Findeisen (Cisco)
- [John Watson](mailto:john.watson@sublimesecurity.com)(Sublime Security)
- Marylia (Grafana Labs)

### Agenda
- [marylia] Feedback from first pr merged survey
  - Core:
    - Replies: 9
    - Avg: 4.7/5
    - Feedback: only compliments about good experience, including docs and project setup
  - Instrumentation
    - Replies: 10
    - Avg Score: 4.8/5
    - Feedback: Mostly compliments about good experience, with helpful feedback from approvers/maintainers.
    - Suggestions: Adding better AI review tooling; Add documentation about usage of reviewer-routing for PR dashboard (feedback done at beginning of September)
- Java Instrumentation v3 review
- [Lauri] Do we need a preview flag for genai [https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/21527#discussion_r4717160113](https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/21527#discussion_r4717160113)
- [Sylvain] servlet request body capture [#20620](https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/20620)
  - Related semconv issue to simplify/clarify things [#4307](https://github.com/open-telemetry/semantic-conventions/issues/4307)
- [jack] Java agent injectable distribution contract [https://github.com/open-telemetry/opentelemetry-specification/pull/5308](https://github.com/open-telemetry/opentelemetry-specification/pull/5308)
  - What it would include
    - Activation mechanism
    - Pre-reqs that have to be evaluated outside of the agent
    - Changes follow semver
  - What happens when -javaagent attached to pre Java 8?
    - What about Java 1.3 with no -javaagent arg? 👎🏻
  - What if conflicting instrumentation exists? (Micrometer tracing / native spring boot otel starter / quarkus otel library)
    - Conflicting context / ends up with bad telemetry
    - Exception log spamming
      - [jack] This is a security advisory vector
  - Today
    - Back off for internal java commands
    - Back off if it’s the second -javaagent
  - Other -javaagents
- [jack] We Jonathan’s process context sharing PR merged. Should we incorporate it into the agent? [https://github.com/open-telemetry/opentelemetry-java/pull/8718](https://github.com/open-telemetry/opentelemetry-java/pull/8718)
- [jack] Could use on PR to guard sdk internal log recursion [https://github.com/open-telemetry/opentelemetry-java/pull/9087](https://github.com/open-telemetry/opentelemetry-java/pull/9087)
- [jack] Anything we need to prioritize to address the ominous post-quantum encryption buzz
  - 2031!!
