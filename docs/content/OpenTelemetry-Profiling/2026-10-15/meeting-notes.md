## Meeting Notes

### Attendees
- Jonathan Halliday (IBM)
- Felix Geisendörfer (Datadog)
- Florian Lehner (Datadog)
- Nayef Ghattas (Datadog)
- Boris Marinov (Undercover :D)
- [Ivo Anjo](mailto:ivo.anjo@datadoghq.com) (Datadog)
- Matt Tichenor (AWS)

### Agenda
- Review action items:
  - [Nayef Ghattas](mailto:nayef.ghattas@datadoghq.com) Open PR on including version in profiles payloads.
    - Document [Versioning OTLP Profiles](https://docs.google.com/document/d/1ZYf5CvxphaAXHzDxnC5PQr7Petn78-EImxjNiagwzF0/edit?tab=t.0)
    - Collector implementation
    - Update
      - PRs have been merged, including collector 🎉
  - Felix:  `time_unix_nano` needs clarification in the proto if this is start or end of collection
    - Felix: No progress due to PTO, but will get this done next week.
  - Felix: Refine the [problem statement](https://docs.google.com/document/d/1joZH-S1-ncTWtEk6CfaKJwFo8hyZtDGQQseRGeCMVqw/edit?tab=t.0) for period type handling into a proposal and action plan. See details [here](#bookmark=id.8jjiruke6z2u).
    - Felix: No progress due to PTO, but will get this done next week.
  - [Alexey Alexandrov](mailto:aalexand@google.com) Update KeyValue docs to clarify that "not set" means "the value of 0" for the key_strindex field (see the [discussion](#bookmark=id.wc2xp8dnaddt)).
    - Update Oct 1: Sent a [PR](https://github.com/open-telemetry/opentelemetry-proto/pull/873).
    - Update Oct 13: Merged.
  - [[RFC] design doc: Node.js thread context by szegedi · Pull Request #1861 · open-telemetry/opentelemetry-ebpf-profiler](https://github.com/open-telemetry/opentelemetry-ebpf-profiler/pull/1861)
    - Merged, but more feedback is welcome!
- [Roadmap to Profiling Beta · Issue #117 · open-telemetry/sig-profiling](https://github.com/open-telemetry/sig-profiling/issues/117)
  - [[DO NOT MERGE] profiles: more efficient and flexible original_payload handling. by jhalliday · Pull Request #786 · open-telemetry/opentelemetry-proto](https://github.com/open-telemetry/opentelemetry-proto/pull/786)
    - This is unblocked now that we have versioning.
    - Jonathan: I can work on this.
  - [[profiles] standardize and document the concept of SampleType · Issue #794 · open-telemetry/opentelemetry-proto](https://github.com/open-telemetry/opentelemetry-proto/issues/794)
    - Florian: Will work on this.
  - [Analyze uint{32,64} compatibility with OTTL · Issue #118 · open-telemetry/sig-profiling](https://github.com/open-telemetry/sig-profiling/issues/118)
    - Felix: Needs an owner.
    - Florian: It’s a theoretical issue for now b/c OTTL doesn’t implement the sub-messages for profiling yet. Mapping and Location are not implemented yet. You can only use OTTL for the very top messages (e.g. resource attributes). But message Profile is implemented, so we do hit type issues there.
    - Nayef: There is a unit64 in the metrics proto, we should look into how other signals are handling this.
    - Consensus: We’re not seeing this as a blocker for beta. It’s very unlikely we’ll hit the edge cases that may exist here. More importantly, OTTL folks need to probably worry about how to support all the signals, rather than the signals designing themselves around OTTL constraints.
  - Matt Tichenor: What’s the process for contributing profiling support to the SDKs?
    - Felix: Follow the paper trail from [this issue](https://github.com/open-telemetry/sig-profiling/issues/106), add comments to the SDK-specific issues or join their meetings to propose. But generally speaking, this is up for grabs. Jonathan is working on this for Java.
    - Jonathan: I’ll drop some notes in slack about where things are for Java.
    - Matt: I’ll follow up on slack.
  - Post-beta plans
    - Jonathan: Do we have plans for self-describing events or symbolication?
    - Florian: We’ll probably not go very fast from beta to stable. We can use this time to think about the symbolication protocol.
    - Felix: Yeah, we need to ship a symbolication protocol to consider OTel to fully support Profiling, but we don’t need it for the core profiling signal to go stable.
    - Florian: No SDK implemented process context yet.
    - Ivo: We’re working on Rust and Go, but it’s all still WIP.
    - Felix: We decided to not make profiling a superset of JFR because of complexity concerns, but this could be revisited after we ship v1.
    - Jonathan: I’m okay with taking a wait and see approach on this for now.
