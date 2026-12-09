## Key Topics
- **Upstream spec proposals:** Matt summarized a trace continuation strategy proposal about whether to propagate context on external HTTP requests, which may require a new API. He also flagged context-scoped attributes and their interaction with advisory parameters. Both were noted for awareness, not immediate action. An SDK maintenance/LTS wording issue was also discussed.
- **Declarative config:** Matt walked through a PR adding component providers for custom components (e.g., span processors, resource detectors), a registry, and a config properties API. A follow-up PR standardizes fail-fast error handling (raise in parse/create, rescue in configure), aligning with the spec.
- **Core release and metrics PRs:** Kayla deferred the pending core release PR to merge ready Metrics SDK PRs first, then release later that day. Matt merged some of Xuan's metrics PRs and left light comments on others.
- **Spec compliance:** Xuan asked about a next round of spec discrepancy checks. Kayla will rerun the check focusing on stable-spec MUST requirements, then update the compliance matrix and open a technical committee review issue once those are complete.
- **Contrib:** Kayla plans a server request duration metric PR for Rack. The group debated how to handle a batch of AI-generated documentation PRs from a first-time contributor, with Matt suggesting such PRs be discussed on the linked issue rather than merged by default.

## Action Items
- Kayla: Approve ready Metrics SDK PRs and run the core release later today.
- Kayla: Rerun the spec discrepancy check (stable MUST requirements only) and open it today.
- Kayla: Finish the Rack server request duration metric PR and post the link in the OTel Ruby channel.
- Kayla: Start a conversation on the linked issue about the AI-generated documentation PRs.
- Matt: Resolve merge conflicts on the declarative config for meter provider PR.
- Xuan: Update metrics PRs and address Matt's comments.

## Participants
Kayla Reopelle, Matt Wear, Xuan Cao
