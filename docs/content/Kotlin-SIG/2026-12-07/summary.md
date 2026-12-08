## Key Topics
- **Kotlin API review of PRs:** Reviewed the revised SpanContext API (companion-object factories, `isSampled` getter) and the Baggage API (`baggage.create`/`baggage.empty`). The group approved both, and `asMap` was kept as the name.
- **Scope and attach/detach:** Agreed to keep the strict `attach`/`detach` pattern with no auto-closeable wrapper for now. Discussed whether "attach" is the right name compared with Java's "makeCurrent," and noted the spec describes attachment to the current execution unit.
- **TextMapPropagator and TextMapSetter/Getter:** Reviewed the interfaces and the baggage propagator example. The group found them consistent with the spec, with one implementation of the setter and getter over string maps.
- **Examples and docs:** Jamie showed that the docs code snippets are compiled against the API through a Gradle task and checked in PRs. Jason suggested growing this into a broader examples collection.
- **Context API design:** Debated whether span and baggage accessors belong on the `Context` interface. Java separates these via an implicit-context interface, while Python keeps them in the same package. The group leaned toward making the Context API generic and moving key-specific accessors elsewhere, pending further review.

## Action Items
- Jamie Lynch: Return next week with a proposal for the Context API, including whether to remove span and baggage accessors from `Context`.
- Jamie Lynch: Optionally open a follow-up issue on an auto-closeable scope helper, noting the exception-handling concerns.
- Carlos Alberto Cortez: Research how other languages (Java, Python) handle span and baggage accessors on Context, and share findings after the call.
- Carlos Alberto Cortez: Send any outstanding review requests to Jamie, Hanson, or Jason before leaving for the holidays.

## Participants
Hanson Ho, Jason Plumb, Rafael Nicolau, Jamie Lynch, Carlos Alberto Cortez
