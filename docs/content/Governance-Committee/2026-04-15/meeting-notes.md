## Meeting Notes

### Attendees
- Juraci
- Austin
- Marylia
- Trask
- Ted
- Pablo
- Alolita
- Morgan

### Agenda
- [5 min] Prioritize agenda and timebox items
- [10 min] Stability / Graduation
  - Ted] Continuing to thread the needle on packaging and stability
    - New proposal: stability is managed through declarative config
    - Separates it from packaging SIG, more universal
- [Ted, 2 min] Delegate TC sponsorship to Antoine, with Tigran as an escalating sponsor?
- [Review GC Work project board](https://github.com/orgs/open-telemetry/projects/111)
- [Spec issues](https://github.com/open-telemetry/opentelemetry-specification/issues?q=is%3Aissue%20is%3Aopen%20updated%3A%3E2023-11-01%20(-label%3Asig-issue%20-label%3Atriage%3Aaccepted%3Aready-with-sponsor%20-label%3Atriage%3Adeciding%3Acommunity-feedback%20-label%3Atriage%3Adeciding%3Aneeds-info%20-label%3Atriage%3Aaccepted%3Aneeds-sponsor%20-label%3Atriage%3Aaccepted%3Aready%20-label%3Atriage%3Adeciding%3Atc-inbox%20)%20OR%20label%3Atriage%3Afollowup) (untriaged or need to follow up)
- [pablo, 2min] Please review [https://github.com/open-telemetry/community/pull/3366](https://github.com/open-telemetry/community/pull/3366)
  - and [https://github.com/open-telemetry/community/pull/3346](https://github.com/open-telemetry/community/pull/3346)
- [pablo, 2min] Zig SIG doesn't have a project board, Github team, SIG Slack Channel [https://github.com/open-telemetry/community/issues/3325](https://github.com/open-telemetry/community/issues/3325)
- [pablo, 5min] [https://github.com/open-telemetry/community/issues/3365](https://github.com/open-telemetry/community/issues/3365)
  - We could scope it to SIGs that ask about it
- [marylia, 5min] checking with SIGs if they're looking for security vulnerabilities
  - I'm currently gathering prompts/skills that we can share with maintainers on a private repo
    - Can create on admin repo
  - [pablo, 5min] Should we talk with TC about dealing with security reports
- [marylia, 1 min] please review [https://github.com/open-telemetry/community/pull/3327](https://github.com/open-telemetry/community/pull/3327)
- [marylia, 1 min] please ask your SIGs if they have any questions for end users for a soon to come survey. I have already asked some and included their asks here: [SIG questions](https://docs.google.com/document/d/18v6afnufNCBcACWvcgAOHjubyLTlk7V2cpfeqJ8Sj0w/edit?tab=t.0#heading=h.qudnmaskrsm2)
- [alolita] Kubecon NA CFP is now open. Should we do a blog post or share with maintainers to encourage submissions. We’ve got lots of technical progress happening across the project so lots to share. CFP at [https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/cfp/](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/cfp/)
- [alolita] Was this post reviewed by anyone on the project or GC? What is the official comms on this? Seemed to indicate OTel may be impacted by → “Open source is made up of many  complex ecosystems: deep transitive dependency chains, small maintainer teams, uneven review capacity, and critical projects that are “everywhere” but owned by no one. When a project’s human bandwidth collapses – through maintainer burnout, underfunding, or a thin contributor pipeline – security and stability degrade quickly. The result is a recurring pattern the industry knows too well: emergency patch cycles, fragile forks, and “silent” maintenance debt that compounds until it becomes a business outage – sometimes even global disruption.” [https://www.cncf.io/blog/2026/03/31/sustaining-opentelemetry-moving-from-dependency-management-to-stewardship/](https://www.cncf.io/blog/2026/03/31/sustaining-opentelemetry-moving-from-dependency-management-to-stewardship/)
- [jpkroehling] status of otel-network SIG
  - Should we just… archive it ?
  - Ted will reach out to Johnathan Perry and config that we should shut it down.
  - Juraci to reach out to go-instrumentation, which seems to be in a similar position
- [ap] private session
