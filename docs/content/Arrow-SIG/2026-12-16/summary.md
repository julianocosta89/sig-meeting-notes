## Key Topics
- **Issue triage process:** The triage view was reworked into a GitHub project board, and GitHub stopped populating the "needs decision" label. Going forward, "needs discussion" is the primary column reviewed in meetings.
- **JSON codec proposals:** Laurent asked for a single configurable generic JSON codec instead of many format-specific codecs (such as ADX or variants of GSON), with new specialized codecs only when a real need arises.
- **Multi-tenancy and memory isolation:** Laurent proposed keeping tenancy in-process and out of scope for multi-process or external controllers. He suggested per-node memory accounting through a custom allocator, with tenant accounting possibly layered on later. Joshua accepted the hypothesis.
- **OTLP compatibility and documentation:** Joshua opened a tracking issue for the full OTLP compatibility matrix and drafted a blog post to add OTel Arrow content to the user-facing docs. He also reported about 250 security advisories filed against collector-contrib, most of which he is triaging.
- **Entity model RFC:** Jake proposed modeling metric scopes around standardized entities (node, topic, etc.), which he estimates reduces OTLP traffic by about 42%. It causes roughly 40–50 metric changes, so breaking-change communication is needed. Drew said Microsoft's internal transformations may need review.

## Action Items
- Drew Relmas: Iterate on the triage view with Pierre, work with Trask on a GitHub support case for the missing "needs decision" label, and empty the needs-decision queue over the holiday break.
- Joshua MacDonald: Continue triaging the OTel Arrow security advisories, request code reviews if volunteers are not found, and present the OTLP compatibility work in the new year.
- Jake Dern: Refine the entity RFC, including whether duplicate-named metrics with different data point dimensions need separate metric registrations.
- Drew Relmas and Microsoft reviewers: Review the entity RFC for impacts on internal dashboards and transformations, and ensure breaking changes are documented.
- Laurent Querel: Continue the memory allocator proof of concept and confirm the approach before the next discussion.
- Pierre Mariani: Explore the codec and JSON serialization boundaries raised in the discussion.
- All: No SIG meetings until the first week of January, per the holiday norm.

## Participants
Laurent Querel, Joshua MacDonald (Microsoft), Pierre Mariani, Aaron Marten, Albert Lockett, Drew Relmas, Jake Dern (F5, Inc.)
