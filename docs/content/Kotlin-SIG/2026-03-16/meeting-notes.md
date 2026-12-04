## Meeting Notes

### Attendees
- Jamie (Embrace)
- Jason (Splunk)
- Hanson Ho (Embrace)
- Francisco Prieto (Canary Technologies)

### Agenda
- Hanson: Issue templates
  - Should create a couple of issues as a template
  - Consensus: defer until it becomes painful
- Hanson: Policy for AI disclosure in PRs
  - opentelemetry-android has [AGENTS.md](http://AGENTS.md) for reference
  - Checkbox to disclose AI tools as part of PR (see Java for example)
  - Action: Hanson take a look
  - May potentially need to remove a year or so from now?
  - Related: [https://github.com/open-telemetry/community/pull/3166](https://github.com/open-telemetry/community/pull/3166)
  - Related java instrumentation PR template example: [https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/15563](https://github.com/open-telemetry/opentelemetry-java-instrumentation/pull/15563)
- Jamie: Please review getting started docs: [https://github.com/open-telemetry/opentelemetry.io/pull/9345](https://github.com/open-telemetry/opentelemetry.io/pull/9345)
- Jamie: Still need to get a link on the community calendar: [https://github.com/open-telemetry/community/pull/3262](https://github.com/open-telemetry/community/pull/3262)
  - Jamie: recreate PR and fix build breakages
- Hanson: [Readable Span interface in API](https://github.com/open-telemetry/opentelemetry-kotlin/issues/259)
  - Proposed extension function to get readable span (currently non-public)
  - Internal/unstable symbol that isn’t part of the library consumer API would be acceptable
  - Needs an explicit opt-in annotation (separate from ExperimentalApi?) or separate module
  - Action: Hanson alter issue to be like spec, add explicit opt-in API
- Jason: security issues on the repo
  - Action: Jamie initial triage and bump
- Fran: data instrumentation, where should it go?
  - Do we want to maintain donated instrumentation at this point?
  - Good to accept for now under an instrumentation module, mark as alpha etc & provide with warnings
  - Action: Jamie create subdirectory named instrumentation
  - Action: Jamie initial review of PR
- RecordException function deprecated
  - Action: Carlos check with spec about whether this can be deleted
