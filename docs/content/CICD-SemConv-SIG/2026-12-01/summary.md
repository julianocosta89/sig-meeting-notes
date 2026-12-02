## Key Topics
- **Agentic test case issue:** Participants questioned whether these tests are evals or generic tests, and whether they belong under Gen AI rather than a standalone agentic scope. A prototype is needed, and no one has claimed the issue yet.
- **Robert's .NET propagation PR:** Christophe questioned defaulting the mode to off, since parents already control propagation and can simply withhold it. Robert agreed to revisit and likely switch the default back to enabled. He also has a separate performance concern for .NET auto-instrumentation.
- **Christophe's CICD events PR and collector connector:** The PR, which is AI-assisted, has been shown to SemConv. The team agreed to keep in-progress spans out of scope and to split the collector work into a skeleton PR followed by small implementation PRs. Events arrive as regular OTLP logs with an event name that the connector uses for routing.
- **FOSDEM talk proposal:** Christophe and Dotan proposed a February talk with a CICD SemConv demo. Adriel noted that the backend is not ready and that prior talks worked by showing traces without championing a specific vendor.
- **GitHub Actions context propagation:** Adriel explained that the PR dashboard workflow passes the trace parent through environment variables, and that step names feed into deterministic IDs. The team discussed a reusable action that would wrap run commands with the OTel CLI, though no dedicated action exists yet.

## Action Items
- Christophe: Send email address to Adriel for backend access.
- Christophe: Schedule an infra discussion meeting.
- Christophe: Check whether the collector supports in-progress spans.
- Christophe: Split the collector work into a skeleton PR and separate implementation PRs.
- Robert: Address Christophe's review comments, revert defaults to enabled, and convert the PR to draft while revising.
- Adriel: Add CICD SemConv lessons learned to his to-do list and share feedback with Christophe and Dotan.
- Unassigned: Decide who takes the agentic tests prototype and whether it belongs under Gen AI.

## Participants
Christophe Kamphaus, Adriel Quinn Perkins, Robert Pająk, Carlos Alberto Cortez
