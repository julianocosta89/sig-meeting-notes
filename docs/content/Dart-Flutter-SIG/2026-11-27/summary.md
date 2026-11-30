## Key Topics
- **Semantic conventions code generation:** Robert is building generated Dart semantic-convention code with Weaver, based on PR 14. The team agreed to keep it compatible with the current Dartastic API and to ignore the unreleased upstream client registry until it reaches 1.0.
- **Enum vs. string constants:** The group debated typed enums versus plain string constants. They leaned toward keeping enums for type safety and autocomplete, though enums make custom values harder. Changing the `.key` and `get`/`value` attribute pattern would break users, so Robert will prototype both options.
- **PR review status:** PR 14 (workspace bootstrap and CI) is nearly ready and was approved pending Robert's open comments. A small dock-system PR was squashed and merged. PR 15 is a paused draft that Robert is using as a reference.
- **Any-value API and SDK work:** The any-value API change has been merged, with follow-up PRs pending. Michael has about 17 unlisted SDK items to submit and has not yet reviewed the SDK PRs.
- **Contributor credit and CLA:** Commits from contributors need to move to the new repo so they get credit. This depends on legal review, and a CLA signature is required. Michael also wants to remove commits authored by Claude.

## Action Items
- Robert: Open draft PRs comparing the enum and string-constant approaches, and share them for offline discussion.
- Robert: Resolve open review comments on PR 14 and get it merge-ready with Michael.
- Michael: Review the SDK PRs and submit the outstanding any-value follow-ups and the ~17 unlisted items.
- Michael: Create an issue for migrating existing commits to the new repo with proper credit, and work on cherry-picking commits.
- Michael: Explore whether a Bloomberg mentee could help contribute.
- La Pyae: Sign the CLA and get help from Michael if needed.
- La Pyae: Compare the local PR against the API pull request template and open a follow-up PR for any differences.

## Participants
Robert Magnusson, Michael Bushe, Harshit Kushwaha, La Pyae oo
