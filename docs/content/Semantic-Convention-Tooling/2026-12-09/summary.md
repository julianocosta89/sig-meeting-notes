## Key Topics
- Security hardening of Weaver: a threat model was formalized, focusing on untrusted inputs (Weaver Config, Resolver, Forge, Rego, downloaded packages), path traversal, resource exhaustion, and credential leaks; several PRs are merged or pending review.
- Input and resource limits: proposed max message sizes for gRPC/OTLP, file reads, WeaverServe API parameters, JQ and Forge output size, indent limits, and LiveCheck sample retention and stats cardinality (with overflow bucket), with an "unlimited" config option to restore current behavior.
- LiveCheck report vs. streaming mode: samples are collected in memory only in report mode; Liudmila will verify whether conformance needs report mode for stats only, and a separate switch may be needed.
- Package supply-chain safety: discussion of signed/hashed packages, GPG keys, and Renovate support as future steps.
- V2 status and release planning: remaining V2-blocker issues (including reverting requirement levels on signals and refining refinements), goal of stability or RC this year, and whether to cut a release before the holiday break.

## Action Items
- Josh Suereth: Send the remaining security-fix PRs to the public repo, tagging Jeremy Blythe as reviewer, and push the indent-limit fix.
- Jeremy Blythe: Review the LiveCheck security PRs assigned to him.
- Liudmila Molkova: Review Josh's security PRs, check whether conformance needs report mode without samples, and create an issue or PR for a stats-only switch.
- Liudmila Molkova: Review the PR on unresolved attribute refs in internal attribute groups; take on V2-blocker issues.
- Josh Suereth and Liudmila Molkova: Decide next week whether to cut a release before the holidays or go on hiatus until next year.

## Participants
Brendt Gerics, Josh Suereth, Liudmila Molkova, Jeremy Blythe
