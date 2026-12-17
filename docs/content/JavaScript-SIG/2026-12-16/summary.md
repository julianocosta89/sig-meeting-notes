## Key Topics
- **Diagnostic channels HTTP instrumentation (Trent's draft PR):** Proposed reimplementation on Node core diagnostic channels. Main tradeoff is that outgoing requests using `Expect: 100-continue` can't receive trace headers. Other changes include normalized auth handling in `URL.full`, new hooks (v2) replacing request-options hooks, and possible shifts in child span parenting. Open question on a possible context token memory leak, which Trent's 30k-request test didn't show.
- **PR backlog and triage:** About 100 open PRs, with roughly 40-50 waiting on maintainers. Discussed how to handle stalled PRs, signal review status, and avoid overcommitting.
- **gRPC exporter lazy-require issue:** Bundling and lazy-import problems with gRPC types, marked P1 because it blocks users from upgrading.
- **Releases and SDK changes:** Planned core feature release (tracer configurator support) and a contrib release. Lambda request to expose the context manager in the Node SDK was deferred.
- **Contributions and AI guidelines:** Matt Wear's declarative config getter helpers, an AGENTS.md file that points to the contributing guide, and a planned communication guideline covering AI-generated contributions.

## Action Items
- Trent: Investigate the context token disposal concern, finish the diagnostic channels PR, and write up limitations and breaking changes.
- Trent: Review Matt's declarative config getter PR and naming.
- Hector: Review three GenAI instrumentation PRs.
- Trent and Marylia: Coordinate the core release (tag-team).
- Marc: Push for a contrib release.
- Trent: Confirm Jackson's approval and resolve the CodeCov failure on the Bun instrumentation PR.
- Marylia: Add a cancellation notice for upcoming meetings and evaluate moving meeting subscriptions to LFX.
- Marylia: Draft communication guidelines and collect examples from maintainers.

## Participants
Trent Mick, David Luna Bistuer, Marylia Gutierrez, Marc Pichler, Jamie Danielson, Matt Wear, Hector Hernandez
