## Key Topics
- **Trace verbosity proposal (from Spec SIG):** Giuliano proposed filtering spans at span start based on a verbosity level, which differs from sampling. Robb and Matt flagged that instrumentation adding attributes to the current span would need updating, and that runtime toggling would require more dynamic configuration. Giuliano is expected to open an OTEP.
- **SDK metric reader uptime signal:** Trask's proposal would emit an "up" metric on each read so users can tell a quiet SDK from a dead one. The group was receptive. Robb asked whether multiple metric readers per provider would each need an uptime gauge, and Kayla suggested a general uptime signal for all signals.
- **Core PR failures:** A failing CI run is caused by a SimpleCov/JRuby issue (a method defined inside an `it` block) and a broken README link flagged by a newer MarkdownLint. Fixing both should turn CI green, after which PR 2483 can be updated. Hannah's PR also received reviews.
- **Contrib dependency pinning (PR 2537):** Robb questioned switching to exact (`=`) version pins, since it stops picking up patch releases and depends on Renovate to bump versions. Kayla agreed to hold approval until the Renovate configuration is confirmed.
- **Auto-instrumentation CI:** Xuan disabled the cache in CI, which had been causing failures, and hopes this resolves them.

## Action Items
- Robb: Comment on PR 2537 (or the thread with James) to confirm Renovate is set to bump patch versions.
- Kayla: Hold approval on PR 2537 until the Renovate question is resolved.
- Matt: Move the method out of the `it` block to fix the SimpleCov issue, and fix the README link.
- Kayla: Merge the CI fixes, then update PR 2483.
- Robb: Review Hannah's PR this week.
- Matt: Review Hannah's PR and get Xuan's metrics PRs merged.
- Kayla: Review open community PRs and catch up on backlog.
- Giuliano (mentioned, not present): Open the trace verbosity OTEP.

## Participants
Robb Kidd, Kayla Reopelle, Matt Wear, Hannah, Xuan Cao
