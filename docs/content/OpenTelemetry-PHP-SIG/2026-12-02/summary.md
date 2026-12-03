## Key Topics
- **Release automation:** Brett set up a secret for a tag-on-merge workflow in the OpenTelemetry PHP GitSplit repos, so merged changes can be tagged automatically with one approval. One PR is pending review.
- **Bot account cleanup:** The team discussed retiring the old OpenTelemetry bot token and account, which the team no longer controls, in favour of the new OpenTelemetry PHP bot. Removing the Emeritus maintainers' accounts from Packagist was also raised.
- **Security advisory release:** A security advisory fix is in a private fork. Plan is to merge and release quickly after publishing, with a test run of the release workflow first.
- **AI tooling and contributions:** Chris is using Claude to draft work, including a semantic conventions audit for Laravel. The team agreed to add reusable standards to the agent instructions. Brett is looking at Copilot credits for code reviews.
- **Contributor onboarding and project board:** New contributors are being given medium-sized, low-hanging issues. The team agreed to retire the unused project backlog board, and Brett will handle that.

## Action Items
- Brett: Test the full tag-on-merge release workflow and review the pending PR.
- Brett: Stop using the old bot token and account, rotate or remove the old secret, and remove the old bot references.
- Brett: Use the Packagist API to remove Emeritus maintainers' accounts (Chris may also look into this).
- Brett: Review the security advisory PR and perform a quick release after publishing.
- Brett: Retire the project backlog board.
- Brett: Assign good-first-issues to Vaishnav when he requests them.
- Chris: Review Claude-generated PRs and add the semantic conventions rules to the repo's agent instructions.
- Pawel: Update WeaveSpan in the distro (done) and start ThreadStips support for the distro.

## Participants
Brett McBride, Chris Lightfoot-Wild, Pawel Filipczak, Tobias Bachert, Vaishnav Verma
