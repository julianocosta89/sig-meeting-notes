## Key Topics
- **HTTP semantic convention conformance tests (Weaver):** Riccardo proposes a shared, Weaver-based test abstraction for all HTTP instrumentations. Tammy supports it. Testing surfaced issues: a deprecated attribute sent as a string, an empty `http.route` instead of omitted, duplicate metrics on exceptions, and missing server address/port in metrics.
- **Sensitive data in HTTP instrumentation spans:** A user reports query strings and exception messages leaking sensitive data. Semconv already redacts certain AWS headers from query strings, but Python is unusual in capturing exceptions by default, and exception attributes are deprecated. Options discussed: `onEnding` redaction (experimental and undocumented), a configurable contrib redaction processor, or stopping default exception capture alongside an opt-in env var in a future major SDK version. No consensus was reached.
- **PR triage and review backlog:** Tammy reviewed fresh PRs, including composable sampler spec compliance, empty-context propagator behavior, decoupling gRPC config dependencies, and async metric observation timing. Other items: AWS resource detector container ID parsing, Kafka duplicate trace headers, and multiple duplicate "common metrics" PRs.
- **Shared instrumentation logic:** Lukas has paused consolidating common instrumentation logic. He suggests picking it back up with an AI agent pointed at the semconv spec.

## Action Items
- Riccardo: Continue the Weaver HTTP test work, possibly open a PR, and address the four identified issues (including default port handling).
- Aaron: Reply to the reporter about the `onEnding` approach and suggest a contrib redaction processor. Investigate why AWS headers were special-cased in semconv and plan the exception-to-logs migration.
- Lukas: Share the declarative config custom processors PR link. Consider proposing a standard redaction processor schema.
- Diego: Draft a better reply to Lukas on the gRPC config dependency conflict.
- Riccardo: Ask the contributor submitting multiple common-metrics PRs to open just one and await feedback.
- Unassigned: Pick up consolidation of shared instrumentation logic.
- Tammy: Continue reviewing and triaging PRs.

## Participants
Riccardo Magliocchetti, Lukas Hering, Tammy Baylis, Diego Hurtado, Aaron Abbott
