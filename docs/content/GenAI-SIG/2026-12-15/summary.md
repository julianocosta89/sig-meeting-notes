## Key Topics
- **Model Serving Signals project:** Omer Aplatony presented a project that uses an exporter to translate metrics from model servers (vLLM, SGLang, TensorRT-LLM) into common GenAI semantic conventions. Trask Stalnaker suggested federating the semantic conventions using Weaver tooling, either in the main repo or in a project-owned registry.
- **Python release:** Dylan Russell proposed a Python release this week, which may include breaking changes such as metric renames and removal of the token usage metric. A pending PR on that metric needs a decision before release. Aaron Abbott will handle the release mechanics.
- **Tool-call authorization and denial tracking:** Rajesh Soma, representing Arjun, presented draft PR 844, which adds a GenAI authorization event and links it to the tool span so denied tool calls aren't lost. The group discussed span vs. event placement and noted overlap with the earlier guardrail span proposal.
- **Gateway server address clarification:** Endre Sara confirmed that the `server.address` attribute should reflect the address the client connects to, such as a gateway, and agreed to propose a small clarification PR.
- **Other proposals:** Trask mentioned a proposed general GenAI task ID attribute, generalizing the existing A2A task ID, and progress on a GenAI user ID PR. OpenTelemetry meetings are canceled for the next two weeks.

## Action Items
- Omer Aplatony: Review the Weaver tooling and semantic convention workflow.
- Trask Stalnaker: Write documentation on how new projects can get started with Weaver (noted as an outstanding to-do).
- Dylan Russell: Review pending changes for the Python release and summarize them in Slack; decide on the token metric PR.
- Aaron Abbott: Complete the Python release once the pending items are settled; review PR 844 and the reference scenarios for authorization spans.
- Rajesh Soma: Mark PR 844 ready for review so it can get Copilot and maintainer review; review the guardrail span proposal.
- Endre Sara: Draft a clarification PR for the gateway case in the GenAI `server.address` specification.

## Participants
Trask Stalnaker, Omer Aplatony, Dylan Russell, Aaron Abbott, Rajesh Soma, Nikhil Chitlur Navakiran, Endre Sara
