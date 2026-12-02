## Key Topics
- **Versioning strategy doc:** Minimum Kotlin version bumps won't trigger a major version bump, since forced changes from Gradle or Kotlin are frequent. Line 88 needs clearer wording, and Hanson has approved it pending others' review.
- **Context key API:** A companion-object `create(name)` factory is preferred over a top-level function for discoverability, matching Java's static method.
- **TraceState API:** `put`/`remove` operations on string-only key-value pairs, immutable and following the W3C Trace Context spec. The team agreed it looks good, with a note to document immutability.
- **SpanContext and TraceFlags:** Debate over whether to annotate thread safety on the interface or per field, with consensus to document it once on the interface. Also agreed: use `SpanContext.invalid` and a `create` companion, and add an `isSampled` getter.
- **Stale PR automation:** The "needs author feedback" stale bot isn't closing some PRs. Many are waiting on CLA signatures, so the team plans to shorten the timeout for those.

## Action Items
- Jamie: Revise the context key API to use a companion object with the name parameter, then discuss next week.
- Jamie: Update the SpanContext docs to link the W3C spec for ID formatting, clarify the `create` DSL and duplicate-remote behavior, and apply the invalid/create companion pattern.
- Jamie: Clarify the minimum Kotlin version wording at line 88 of the versioning doc.
- Jamie: Reduce the stale timeout for PRs without a signed CLA to about one week.
- Jason: Add `isSampled` to the SpanContext interface and investigate the stale-bot auto-close issue.
- All: Review the versioning strategy doc and leave a thumbs-up or specific comments.

## Participants
Hanson Ho, Ilia Liferov, Jamie Lynch, Jason Plumb, Carlos Alberto Cortez
