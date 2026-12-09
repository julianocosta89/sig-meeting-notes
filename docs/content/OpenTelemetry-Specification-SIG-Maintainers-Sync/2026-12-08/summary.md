## Key Topics
- **Security advisory triage (Robert Pająk):** Proposal to allow fixes for low/medium-severity security issues to be handled via public PRs instead of private forks, still tracked as security incidents. Concerns raised about private fork CI limitations; decision deferred ~5–7 days, with TC majority approval as a possible merge path since Riley (SIG Security) is out.
- **API versioning spec clarification (Robert Pająk):** PR clarifying "latest minor of last major" backport language for API versions. Discussion revealed ambiguity over whether the requirement covers SDK bug fixes; Trask Stalnaker argued "must backport all bug fixes" is too strict. Jack Berg suggested maintainers have discretion, and a follow-up PR relaxing the language would be welcome.
- **Trace continuation strategy OTEP (Carlos Alberto Cortez):** Proposal from Ricardo for a new "Decider" component and an egress method on Tracer to control trust-boundary propagation. Jack Berg questioned whether this fits as part of the Sampler and noted it needs an owner to move forward. Joshua MacDonald encouraged bringing it to the Sampling SIG; trace experts should review before merge.
- **Attributes Advisory parameter (David Ashpole):** Static opt-out/opt-in attribute lists break dynamic attributes (e.g., Go HTTP labeler, baggage-to-attribute translation). Options discussed: opt-in vs. opt-out list semantics, treating context-scoped attributes as unaffected by advisory, and whether the API shape is right. Tyler Yahn asked for a pause to check the path forward; discussion moved to a GitHub issue.

## Action Items
- Review Robert's security triage PR asynchronously; dissenting opinions requested; TC members may merge if majority approves.
- Carlos Alberto Cortez to relay feedback on the trace continuation OTEP to Ricardo, including the Sampler-integration question and the need for an organized owner.
- Joshua MacDonald to confirm Sampling SIG discussion of the trace continuation OTEP; next Sampling SIG postponed to mid-January.
- Trask Stalnaker (optional) to open a PR relaxing the "must backport" language; Jack Berg would review.
- David Ashpole, Tyler Yahn, and Go SIG to follow up on the attributes advisory issue on GitHub.

## Participants
Jack Berg, Robert Pająk, Tyler Helmuth, Carlos Alberto Cortez, Joshua MacDonald, Trask Stalnaker, David Ashpole, Tyler Yahn
