## Key Topics
- **Release cadence:** The team agreed to release this week (last release was November 27) to keep to a two-week cycle, given recent API changes. Jason will handle it. There is no documented patch-release process yet.
- **OTLP gRPC transport:** Ilia's research found no single Kotlin Multiplatform gRPC library covering all targets. The plan is a new gRPC module that starts with JVM and Android using OkHttp, the same client the HTTP transport uses. Work will be tracked as sub-issues under one overarching issue. Jason noted that Android has parallel gRPC work in a Kotlin-adjacent repo.
- **Context and baggage API review:** Span and baggage access moved onto context (`current`, `fromContext`, `storeInContext`), which the group found more consistent. Naming of `attach` was questioned, and the `runWithContext` helper may move onto the context interface or be marked experimental. Open question: whether returning root context when nothing is attached matches the spec, which may need clarification from the spec team.
- **Span links and events:** Span link API looks good. Span events are slated for deprecation in an OTEP, but the spec hasn't formally deprecated them yet. Juan suggested the default event timestamp should be the current time rather than zero, and Jamie agreed.

## Action Items
- Jason Plumb: Stage and publish the release this week; ask about span event deprecation status on the spec call tomorrow.
- Jamie Lynch: Open an issue to document the patch release process; suggest alternative names for `attach`; raise an issue on wrapping executor services and coroutine scopes; ask Carlos in January about the root-context return behavior; move the config provider's "in development" annotation to the property level.
- Ilia Liferov: Create gRPC sub-issues linked to the overarching issue and start the JVM/Android gRPC module PRs; review the Android gRPC work Jason linked.
- Team: Default span event timestamp to current time (agreed in principle).

## Participants
Jamie Lynch, Ilia Liferov, Juan Vega, Jason Plumb
