## Key Topics
- **Semantic convention constants generation:** Martin proposed generating attribute constants from the client semantic conventions registry using Weaver, via a draft PR. Maintainers are asked to comment on the issue before he opens the PR for review in January. David asked whether a separate package is needed, and they agreed to wait until conventions are stable.
- **Fetch span end time:** Abinet asked why the fetch span ends when the promise resolves rather than at Resource Timing response end. Michal explained that response end marks network receipt, not when the page can use the response. The group agreed to keep the current behavior, since the spans and the resource timing events are intentionally separate instrumentations.
- **Resource Timing and fetch observation:** Michal described a TPAC proposal to expose resource timings earlier. Martin said it would be useful but would not change how the fetch instrumentation is designed.
- **Self-navigations and navigation ID:** Martin raised how to report self-navigations and the navigation ID attribute now that Chromium reports them. Michal explained that interaction ID groups why things happened, while navigation ID shows when they happened. They discussed whether interaction IDs can map to trace context.

## Action Items
- Martin: Gather maintainer feedback on the semantic convention registry issue, then open the PR for review in January.
- David: Review the semantic convention constants PR.
- Michal: Read the self-navigation issue and follow up on the interaction ID to trace context modeling issue he opened.
- Martin and Michal: Hold a detailed discussion on self-navigation and navigation ID modeling in OTel in the new year.

## Participants
Maxime Quentin, Martin Kuba, David Luna Bistuer, Michal Mocny, Abinet
