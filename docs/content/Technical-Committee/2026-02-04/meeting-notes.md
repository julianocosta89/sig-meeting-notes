## Meeting Notes

### Attendees
- Jack
- Josh M
- David
- Reiley
- Liudmila
- Armin
- Carlos

### Agenda
- TC inbox triage - nothing there
- [Tigran] Please review/comment on instrument concurrency: [https://github.com/open-telemetry/opentelemetry-specification/issues/4867](https://github.com/open-telemetry/opentelemetry-specification/issues/4867)
  - Discussion: programming languages do not necessarily define concurrency, e.g., some are
  - [jack] Goal should be to make it clear that 1. Instrumentation can safely assume concurrent safe 2. Implementations need to assume concurrent calls and plan accordingly
    - The consequence of *not* having this expectation is intractable:
      - Instrumentation needs to lock itself
      - Overly simplistic SDK implementations are allowed which assume single threaded access
    - Josh: the Rust ecosystem lets you control concurrency in this way, making it possible to have the control we’re discussing
    - Jack: this really looks like a spec bug. Who doesn’t expect concurrency?
    - E.g., the case of Javascript, which does not have the concept.
  - Josh: what about just requiring “safety”. Intentionally more vague.
  - We all agree that SDK specifications should cover safety
  - Reiley proposes to add a “SHOULD” under concurrency requirements, though we know there is a disagreement.
- [group]: Talk about having so many open PRs waiting, sitting and getting stale in the spec repository.
  - Should we go back to assigning TC members
  - (to non-OTEP PRs?)
  - More rigor? Should we have issues for each PR? (Group: no, too much)
  - [Jack] proposal:
    - In the TC meeting, we check PRs and assign a TC member; make sure someone understands it, check for proper process.
  - TODO: Introduce this topic next week in the TC meeting
  - By next week, we will assign all non-OTEPs
- [jack] Packaging SIG: [https://github.com/open-telemetry/community/pull/3252](https://github.com/open-telemetry/community/pull/3252)
  - “apm install opentelemetry”
  - Super-packages, modules for partial support. Collector, agent, eBPF, injectors
  - How is a package not the same as a distro?
  - The default package should be **stable by default**
  - Orchestration for the sub-components which can overlap when configured improperly
  - Lots of questions! Will be hard to make this a good experience, and lots of overlapping interests with the Collector
