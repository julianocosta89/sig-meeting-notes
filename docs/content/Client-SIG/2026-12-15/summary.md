## Key Topics
- **Semantic conventions repo status:** Migration of browser semantic conventions from the core registry is largely complete. Mobile conventions are still missing, and Android content still needs to be brought over.
- **Release labeling:** Both releases so far are marked pre-release, even though they're labeled "dev." Jason questioned whether this is intentional. Martin will clarify and check how other semconv registries handle it.
- **PR checks and issue cleanup:** Martin opened a PR requiring checks before merge, which Jason approved. Martin will merge it and close a stale issue from September.
- **Android migration process:** Migrating the core Android namespace means deprecating it upstream and copying PRs into this repo. Merge order matters: the new repo's merge comes first, and the dependency is pinned to that commit before the old one is deprecated.
- **Next steps:** Martin plans to work on frustration signals for mobile and browser in January and review pending browser events PRs. Templates for reuse by other projects are also in progress.

## Action Items
- Martin: Clarify the dev/pre-release labeling policy and check other semconv registries for consistency.
- Martin: Merge the approved PR requiring checks and close the related September issue.
- Jason: Link the Android migration issue in the meeting doc.
- Cleo: Queue up Android migration PRs and help where possible, coordinating merge order with Martin and Jason.
- Martin: In January, review the open browser events PRs and work on frustration signals for mobile and browser.

## Participants
Martin Kuba, Cleo Schneider, Jason Plumb
