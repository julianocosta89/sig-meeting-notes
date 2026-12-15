## Key Topics
- **Reporting entities via instrumentation scope:** Jake Dern proposed letting one scope represent one entity, so an application can report many entities of the same type without repeating shared resource attributes. Josh Suereth confirmed the core problem is that resource duplication is too costly.
- **History and constraints of the one-entity-per-type rule:** The restriction exists for backward compatibility. Databases treat resource attributes as identifying, so moving identifying data elsewhere could break existing users.
- **Scope attribute adoption:** Scope attributes are newer and many backends may ignore them. Josh warned that putting identifying data in scope could cause duplicate metrics for users whose backends ignore scope. krajo noted Prometheus already treats scope attributes as identifying labels, so it would not break there.
- **Database-side expectations:** krajo asked what backends should do with entity data (searchability, usability, storage), and Jake agreed to consider this.
- **Lost history and documentation:** Earlier discussion was lost when a shared document was deleted. Josh asked that rationale be captured in publicly owned documents. The SIG also noted that OTel typically cancels meetings for the last two weeks of the year.

## Action Items
- Jake Dern: Write up a proposal (issue, PR, or design doc) on entities reported via scope, covering the OTLP and OTAP modeling implications.
- Jake Dern: Review the existing entity resource OTEP and its use-case survey.
- Jake Dern: Research how scope attributes are supported across OTLP backends and what breaking changes could arise.
- Jake Dern: Post an update in the SIG channel.
- Jake Dern: Describe expected database-side behavior (searchability, usability, storage) for entity data.
- Josh Suereth: Ensure any new documents are owned by the OTel governance account so they are not lost.

## Participants
Josh Suereth (Google LLC), Jake Dern (F5, Inc.), krajo (Grafana Labs)
