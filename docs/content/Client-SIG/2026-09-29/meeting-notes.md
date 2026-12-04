## Meeting Notes

### Attendees
- Hanson Ho (Embrace / Palo Alto Networks)
- Ted Young (Grafana Labs)
- Cleo Schneider (Google/Firebase)
- Stephan Gay (Datadog)
- João Oliveira (Datadog)
- Martin Kuba (Grafana Labs)
- Jason (Splunk)
- Michael Buhe ([Dartastic.io](http://Dartastic.io))
- Jared Freeze (Palo Alto Networks)

### Agenda
- [Hanson Ho] Bootstrapping [Client-Side semconv repo](https://github.com/open-telemetry/semantic-conventions-client-side%20)
  - Initial repo setup PR (infra setup, validation, no actual conventions): [https://github.com/open-telemetry/semantic-conventions-client-side/pull/8/](https://github.com/open-telemetry/semantic-conventions-client-side/pull/8/)
- [Martin Kuba] Source code generation and publication
  - Should we, for a small handful of languages, generate and publish consumable artifacts for basic semconv constants for easier consumption (e.g. like [semantic-conventions-java](https://github.com/open-telemetry/semantic-conventions-java))?
  - Issue: [https://github.com/open-telemetry/semantic-conventions-client-side/issues/13](https://github.com/open-telemetry/semantic-conventions-client-side/issues/13)
  - Action Item:
    - Hanson: Get feedback from other federated repos (GenAI)
- [Hanson Ho] Change approval process
  - For semantic conventions themselves: [mirror other federated registries?](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/.github/POLICIES.md) (i.e. one approval for editorial-only changes, two approvals from folks from different organizations for new/breaking changes)
  - Tooling and documentation changes? Same as above?
  - “Big” changes to be discussed in SIG first?
- [Hanson Ho] Migration of existing namespaces
  - Which ones?
    - app, session
    - Under CODEOWNERS, there are assignment of ownership to the client namespace
    - Action Item:
      - Martin: Create issues for each namespace to discuss how to do migrate each
  - What prerequisites do we need in place to start?
  - Process?
- [Martin Kuba] Documenting platform specific conventions
  - [https://github.com/open-telemetry/semantic-conventions-client-side/issues/11](https://github.com/open-telemetry/semantic-conventions-client-side/issues/11)
