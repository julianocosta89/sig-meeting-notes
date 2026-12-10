## Key Topics
- **Release timing and Traceloop breakage:** No formal release schedule exists, despite a quarterly goal set after 3.0. A Python SDK change broke the Traceloop dependency bump (Traceloop 0.631 fails to import the log exporter). The team is weighing whether to hold the bump until upstream fixes land. Juliano plans a release soon, without this bump.
- **Dropping the chatbot service:** The group agreed to move the chatbot into the frontend as a chat bubble with suggested prompts, removing one service to maintain. Shenoy noted the separate service dated from when the agent service was new. Juliano still needs to verify it works with MCP.
- **Weaver validation for resource attributes:** Matt's issue about a dropped `process.command_line` resource attribute prompted a proposal to validate attributes in CI with Weaver. The group preferred hard checks over soft ones so that schema and code stay in sync. Weaver was bumped to 0.29, and resource attribute validation may need an upstream issue.
- **Agent instrumentation options:** Felix raised replacing Traceloop with Vertex AI or LangChain instrumentation. Juliano noted OpenInference's donation to OTel is unclear. Shenoy found gaps between the current GenAI implementation and the OTel semantic conventions for agent and MCP spans, and opened a meta issue.
- **CI approval gating:** Repeated approvals cancel running telemetry tests, forcing extra approvals. The CI concurrency setting cancels in-progress runs when new approvals arrive, and the group agreed to change it.

## Action Items
- Juliano: Cut a release (after the CVE check); reply to Shenoy on the CI approval issue; test the chatbot removal with MCP; open a Weaver issue for resource attribute validation if unsupported; await Dash0 CLA sign-off for the Traceloop fix PR.
- Som: Clarify the contribution.md instructions per Matt's review comment and clean up the cassette.
- Shenoy: Check whether the CVE fix is in progress (report to Juliano tomorrow); update the CI concurrency check; merge the chatbot PR once telemetry tests pass; create a next-steps issue on GenAI/agent instrumentation with Felix.
- Felix: Evaluate Vertex AI and LangChain instrumentation as Traceloop alternatives.

## Participants
Juliano Costa, Som Banerjee, Felix Felix, Srinjoy Mukherjee, Shenoy Pratik
