## Key Topics
- **Managing the codebase in the age of AI:** Concern that AI-generated large PRs erode maintainers' mental models. Proposals include publishing design docs/plans (AI SDLC-style) before code, setting a PR size limit (about 1,000 lines for production code), and splitting work into smaller chunks. Consensus: the quality bar stays the same even if the process changes.
- **OTel Arrow formal acceptance and multi-language architecture:** Push toward OTel Arrow becoming a formal OpenTelemetry project, a sibling to OTLP. Joshua proposes extending OCB to build Rust alongside Go, with side-by-side processes (OTLP/OTAP) or WebAssembly for components like the OTTL processor. A contrib-style repo and more frequent major version bumps were also raised.
- **Feature gaps and Contrib scaling:** Google's migration to Arrow exposes missing features, and the collector-contrib repo has become too large for GitHub private forks, amid a flood of security advisories.
- **Multi-tenancy and resource isolation:** Joshua's RFCs (RFC 4, RFC 6, RFC 7 on CPU limits via cgroups) aim to map data to tenants for memory and CPU accounting. Open questions include custom memory allocators, fairness, and idle-capacity waste. Joshua asked for reviews on the oldest open PR.
- **Metrics aggregation and load balancing:** Joshua's draft RFCs propose a metrics engine that shards by metric name, using dynamic auto-sharding (Slicer/Dicer-style) rather than static hashing. Discussion covered whether designs should be shared across signals (metrics are treated as the special case; traces shard by trace ID).

## Action Items
- Pierre Mariani: write a short doc summarizing the AI-era codebase discussion and socialize it with the community.
- Bhala Ranganathan: share the AI SDLC / plan and verify Markdown examples in the notes.
- Joshua MacDonald: follow up on AI SDLC; draft an OTel Arrow roadmap for formal acceptance and the OCB Rust extension; review and merge the multi-tenancy RFCs; look into the Databricks auto-sharding library.
- Bartlomiej Plotka: continue work on the Go-to-Arrow migration PRs and the Kubernetes attributes processor refactor; help review PRs when pinged.
- Joshua MacDonald / Laurent (not present): explore a custom memory allocator for Arrow memory tracking.
- Next meeting: Tuesday next week (a quiet one), with the following meeting in the new year.

## Participants
Pierre Mariani, Joshua MacDonald, Bartlomiej Plotka, Brian Sapozhnikov, Bhala Ranganathan, Nikhil Manchanda, Aaron Marten, Jan (introduced, limited participation), Matt (introduced, limited participation)
