## Key Topics
- Null vs. absent attribute semantics: agreed not to differentiate, with null-to-empty-AnyValue conversion in OTLP and guidance that producers should omit nulls unless meaningful.
- JSON schema cleanup for GenAI conventions: aligning with common JSON schema practices (dropping `anyOf` null handling), with the JSON schema positioned as reference only, not a validation target.
- Handling of arbitrary nested values (tool call arguments/results): positional nulls should be preserved, while map/keyword nulls are language-specific and optional to keep.
- OTLP null representation: an empty AnyValue is used for null, which differs from the protobuf Struct null convention.
- PR review backlog: stabilization PRs are waiting on reviewers, and the group needs to speed up reviews.

## Action Items
- Liudmila Molkova to prepare personalized PR review lists and send them to reviewers.
- Liudmila Molkova to update the spec wording: baseline is to strip nulls/absent values, with language-specific heuristics allowed to populate nulls.

## Participants
Aaron Abbott, Trask Stalnaker, Liudmila Molkova, Dylan Russell
