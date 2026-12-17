## Key Topics
- **Blocked PR and CI failures:** A PR started by Tyler (continued by Robert) is ready to merge but has a failing CI check unrelated to its changes. The team suggested rebasing, and merging if the rest of the team agrees.
- **Public API and versioning policy:** Mattia proposed moving new code and unreleased functions into `internal` packages to keep the public API small. Robert noted the project already commits to semantic versioning for Go APIs. Mario and Mike suggested more flexibility, such as stable subsections. The team deferred the full discussion to January, when Tyler is back.
- **Auto SDK relocation:** Robert proposed moving the Auto SDK hooks to an internal package in the AutoGo repo, with a companion OBI PR adding the new probes and tests. Mike agreed the SDK should not be public. Mario confirmed the approach aligns with OBI's existing OTel Go SDK support.
- **Context propagation fix:** A related context fix was discussed. Mike will review it, and the team will confirm with Brian.

## Action Items
- Robert: Rebase the blocked PR and merge if CI passes; otherwise, Mario will post in the channel on whether it is safe to merge.
- Mike: Review the Auto SDK context PR and check with Brian on the context changes.
- Robert: Add hyperlinks to the Auto SDK and context PRs in the meeting notes.
- Team: Revisit the API versioning policy in January with Tyler.

## Participants
Giuseppe Ognibene, Mario Macías, Mike Dame, Robert Pająk, Nimrod Avni, Mattia, Rafael Roquetto, Gregor Zeitlinger
