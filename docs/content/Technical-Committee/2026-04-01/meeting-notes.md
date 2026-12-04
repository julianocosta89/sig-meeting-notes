## Meeting Notes

### Attendees
- Armin
- David
- Jack
- Josh M
- Tigran

### Agenda
- Triage: spec empty, community, empty
- [Reiley] Follow up on the Mar. 4th topic - Out of the box OTel node: [https://github.com/nodejs/node/pull/61907](https://github.com/nodejs/node/pull/61907)
  - Carlos and Reiley will help from the TC side.
  - Reiley has identified two members from the .NET team, they would like to help and share the learnings from .NET.
  - Reiley will start a skeleton doc (Google doc) and work with Carlos & .NET folks to fill in the initial content, once done, will bring back to TC discussion.
  - Jack - .NET started with OpenTelemetry API integration at a very early stage, [Node.js](http://Node.js) might face additional challenges such as “how do we migrate from the existing API package to the runtime APIs”.
- [Tigran] Review system packages project proposal for TC sponsorship [https://github.com/open-telemetry/community/pull/3252](https://github.com/open-telemetry/community/pull/3252)
  - Will talk to GC before making comment on the issue. Will talk to GC asynchronously, and try to get on their calendar for next week.
- [jack] Uptick in security advisories
  - Should we change anything about our process? I.e.
    - Is contrib treated the same way as core repos?
      - [reiley] everything within otel org is treated with same bar from security standpoint
    - Does status play a role? I.e. development / alpha / beta / stable
  - Can we create a SOP for how to help drive consistency about how on call TC members react to the various categories of situations? I.e.
    - When to accept advisory?
    - When to request CVE?
    - Scoring
    - Responsibilities of TC vs. maintainers
    - [sig-security/security-response.md at main · open-telemetry/sig-security](https://github.com/open-telemetry/sig-security/blob/main/security-response.md)
