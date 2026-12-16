## Key Topics
- **Span events in the API:** The group discussed whether to deprecate span events at the API level. Trask and Carlos favored deprecating or omitting them from the API while keeping them in the SDK and proto. Robert noted feedback that span events are tightly coupled to spans and used by some users. Liudmila wants to deprecate them to avoid two overlapping signals.
- **Logs stabilization prerequisite:** Span event deprecation was blocked on fully stabilizing logs and prototyping a semantic convention for events. Liudmila suggested prototypes may now exist and deprecation could start soon.
- **Removal of deprecated exporter spec:** Robert asked for reviews on a PR removing the deprecated exporter specification, which already has 4 approvals, with a goal of shipping it in the upcoming release.
- **OTLP proxy configuration proposal:** cleverchuk requested reviews on proxy configuration options for the OTLP exporter. Jack Berg explained it would standardize a common need and support declarative config.
- **Meeting logistics:** Discussion of who runs the meeting via the TC on-call rotation. This was the last meeting of the year.

## Action Items
- Jason Plumb: Bring the span events discussion to the spec call the next day.
- Liudmila Molkova: Prepare remaining logs/events work and prototype status so deprecation can start at the next meeting.
- Maintainers: Review the PR removing the deprecated exporter specification.
- Maintainers (language SIGs): Review the OTLP exporter proxy configuration proposal.

## Participants
Jason Plumb, Robert Pająk, Trask Stalnaker, David Ashpole, Carlos Alberto Cortez, Liudmila Molkova, Jack Berg, cleverchuk
