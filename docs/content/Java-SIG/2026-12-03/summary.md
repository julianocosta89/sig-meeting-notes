## Key Topics
- **Contributor experience survey:** Marylia Gutierrez shared feedback from 19 respondents across core and instrumentation repos, averaging about 4.7–4.8 out of 5. Feedback praised docs, setup, and reviewers. One suggestion asked for better AI review tooling, and another asked for documentation on review routing, which Trask Stalnaker noted is a known source of confusion.
- **GenAI preview flag and renames:** Lauri Tulmin asked whether GenAI metric renames need gating. Trask Stalnaker said they can be done in 3.0 without gating, but must be gated after that.
- **Request body capture (Servlet):** Sylvain Juge (Elastic) presented a PR for capturing HTTP request bodies as text, focused on Servlet 5. Discussion covered content-encoding and charset heuristics, whether to emit text or binary, and the need for a decompressor SPI. Jack Berg noted a similar need for a decompressor registry. The team also discussed a possible byte-buffer attribute type in the SDK.
- **Injectable distributions contract:** Jack Berg proposed a contract, merged in the spec, defining prerequisites for safe auto-instrumentation injection (e.g., Kubernetes operator). Discussion covered conflicts with existing telemetry such as Micrometer tracing, and whether the agent guarantees safety. The team agreed the agent's stance is best-effort, with no crashes as the top priority, and that Jack will open an issue to gather requirements.
- **Other updates:** Process context sharing module merged (Java 25 only), and a guarded logging mechanism for log SDK diagnostics to prevent recursion was introduced.

## Action Items
- Jack Berg: Open a GitHub issue to gather requirements for the injectable distribution contract for the Java agent.
- Jack Berg: Consider using context instead of a custom mechanism for the log SDK guarded logger, and reconsider simplifying the guarded logger API.
- Sylvain Juge: Continue refining the request body capture PR, including deciding between text-only and binary attributes and simplifying related semantic conventions.
- Somebody (PR welcome): Test the process context sharing module end-to-end in Java examples and plan integration into the Java agent.
- Marylia Gutierrez: Add comparison values across other repos to future survey reports; clarify the AI review tooling suggestion if possible.
- Jack Berg: Prioritize any core-related actions if the reported cryptography warnings require changes.

## Participants
Trask Stalnaker, Marylia Gutierrez, Jack Berg, Lauri Tulmin, Sylvain Juge, Jack Shirazi, Bruno Baptista, Jay DeLuca, Jason Plumb, John Watson
