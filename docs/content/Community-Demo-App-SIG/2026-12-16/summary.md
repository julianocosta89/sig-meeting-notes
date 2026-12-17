## Key Topics
- **Release process:** Som proposed cutting releases on a separate branch with numbered tags so `main` stays on latest. Juliano suggested bumping the version before each release. Som noted a drawback: a broken window while images build. The group agreed to discuss it with a broader audience.
- **Nightly build:** Juliano suggested dropping the nightly build since few people use it. Som opposed removing working automated tests.
- **Demo as a reproduction platform:** Juliano uses the demo to reproduce upstream bugs, such as the .NET service not reconnecting to OpAMP, and to file issues in other repos. Som is interested in the FlagD/OFREP port problems.
- **GenAI semantic convention audit:** Som wants to triage the Weaver-reported SemConv violations from Shanoi's audit, deciding which fixes belong in the demo and which belong upstream. This is on hold until Shanoi returns.
- **Dependencies and security:** Renovate PRs are in progress, and the FOSSA compliance check is now passing for the first time.

## Action Items
- Som: Triage the GenAI SemConv audit findings with Shanoi once he is back, deciding what to fix in the demo and what to raise upstream.
- Som: Work on the FlagD/OFREP port issues and related services.
- Juliano: Raise the release-process and nightly-build questions with the broader group, and plan a release that includes the frontend change and chatbot removal.

## Participants
Juliano Costa (Dash0), Som Banerjee
