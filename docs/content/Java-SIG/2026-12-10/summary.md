## Key Topics
- **Auto-configure major versioning:** Options included publishing a V2 under new Maven coordinates, using a non-"V2" name, or adding a new entry point and deprecating the old one. Support policy from the spec: API for 3 years, SDK for at least 1 year after the next major. Participants agreed maintenance should mean security fixes only.
- **Proxy configuration prototype (cleverchuk):** A spec PR adds proxy URL, username, and password settings for HTTP and gRPC. It needs two approvals. gRPC proxy support requires HTTP/2, which some proxies lack. Jack suggested adding it to the spec SIG agenda.
- **Release readiness and PR backlog:** Jack has 43 open PRs and asked members to flag ones that should be merged before the release. Declarative configuration was raised as a possible priority.
- **Changelog tooling:** Jay DeLuca asked about the status of the changelog management approach, since the PR was closed. Discussion also covered the new GitHub timeline UI, which hides events like closures and cross-links.
- **Meeting schedule and events:** The group will pause meetings from December 21 through January 1. OTel Unplugged is in Brussels at the end of January, held alongside FOSDEM.

## Action Items
- Jack Berg: Create the agenda for the next meeting from the template.
- Jack Berg: Share the OTel Unplugged dates and link.
- Jack Berg: Research proxy configuration conventions further.
- Jack Berg: Ask members to flag PRs that should be merged before release.
- Trask Stalnaker: Review Jack's PR on converting simple-type attribute values.
- cleverchuk: Add the proxy configuration PR to the spec SIG agenda and seek two approvals.
- Jay DeLuca and Trask Stalnaker: Decide whether changelog tooling is adopted.
- Cijo Thomas: Resolve ECLA paperwork before submitting PRs.

## Participants
Trask Stalnaker, Jason Plumb, John Watson, Jack Berg, cleverchuk, Cijo Thomas, Jay DeLuca
