## Key Topics
- **Browser demo update:** Maxime Quentin updated the official OTel demo to replace deprecated Node.js front-end instrumentation with the Browser SDK, and it now runs locally. A remaining bug is that the collector overrides the Browser SDK session ID, making it unstable.
- **Resource detectors PR:** Hector Hernandez's breaking-change PR has multiple approvals. Discussion focused on whether distro or SDK resource attributes should take precedence (option 1 vs. option 2), and the distro namespace was proposed to be removed for now.
- **Identifying the Browser SDK in telemetry:** Martin Kuba raised that telemetry currently reports the JavaScript SDK version rather than the browser distribution. Joaquin Diaz and Wolfgang Therrien favored reporting the browser SDK version, but no decision was made. Discussion moves to a GitHub issue.
- **Meeting schedule:** OTel meetings are canceled for the last two weeks of the year.

## Action Items
- Maxime Quentin: File an issue in the demo repo for the session ID override bug and update the demo so the collector doesn't override the Browser SDK session ID.
- Jared Freeze: Add the local demo testing pattern for big changes to the agent file.
- Hector Hernandez: Update the resource detectors PR to remove the distro namespace and link it to the follow-up issue.
- All: Propose ideas for SDK/distro identification in the GitHub issue.

## Participants
Martin Kuba, Michal Mocny, Jared Freeze, Maxime Quentin, Hector Hernandez, David Luna Bistuer, Joaquin Diaz, Wolfgang Therrien, Mike Kozicki
