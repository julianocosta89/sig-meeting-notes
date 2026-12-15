## Key Topics
- **Meeting schedule:** The Christmas Eve meeting is cancelled. The next meeting is set for around January 6.
- **Migration PR:** Robert suggests creating an intermediate copy that preserves commit authors (using Git Filter Repo) before moving code into the new repo. The team agreed the plan should shift from one large import to piece-by-piece contributions, starting with the repo scaffold.
- **PR approvals and CLA:** PR #14 needs an approval from Michael before merging. Everyone who committed to the repo must sign the CLA, and one contributor has no reachable contact information.
- **Semantic conventions:** Robert's draft PR (#26, which builds on Yusuf's package structure) generates typed semantic conventions in place of enums. Open questions include how to handle stable versus incubating semantics without forcing major version bumps.
- **Client SIG and cross-platform naming:** Michael has about 7 unposted PRs and roughly 100 items to review in the client SIG. Robert plans an earlier internal sync with Martin Kulba to contribute mobile work. Both want common naming across platforms (e.g., ANR vs. "hang") for shared concepts like app crashes and lifecycle events.

## Action Items
- Michael: Review and approve PR #14, resolve outdated comments, and merge it.
- Michael: Remove "Dartastic" trademarks from the repo.
- Michael: Chase down contributors who have not signed the CLA.
- Michael: Revise the migration plan and decide on the stable/incubating semantics approach, with input from Martin Kulba if needed.
- Michael: Review client SIG PRs and compare them with his own work before posting.
- Robert: Rebase his semantics PR on main once PR #14 merges.
- Robert: Possibly take over the migration PR if Michael is short on time.
- Robert: Set up an internal sync with Martin Kulba to coordinate client contributions.
- Both: Hold the next meeting around January 6.

## Participants
Michael Bushe, Robert Magnusson
