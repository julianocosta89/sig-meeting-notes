## Key Topics
- **Null attribute handling:** Agreed to leave the spec ambiguous and let instrumentations decide whether to record null, scoped to properties inside complex attributes. A strict break-in-change policy can't prevent null from appearing where a value was previously missing.
- **Main agent handling:** Dropped the special case for passing control between agents. ADK plans to name the runner (suffixed `_runner`), and OpenAI Agent SDK can use a workflow name. A single setter is preferred over two.
- **Status reason vs. status code (inference PR):** Proposed recording the raw `status_reason` as a single string, plus a normalized `status_code` similar to HTTP status codes. Naming is still open, and the group agreed to pursue a normalized version. It may extend to agents, and the change doesn't affect metric cardinality.
- **GenAI context package:** Debated whether to ship a small separate artifact for context keys or fold it into GenAI Utils. The group leaned toward keeping it simple and inside existing packages, and possibly proposing non-opaque context keys in the spec. Dylan will rework the proposal.

## Action Items
- Liudmila to resolve conflicts and merge the null-handling PR (ping Felix first if available).
- Max to finish addressing feedback and publish the main agent PR with a single setter.
- Reviewers (including Serge and Aaron) to review the status reason/code PR and suggest naming.
- Liudmila to open a spec issue on non-opaque context keys and prepare a list of problems and a proposal.
- Dylan to write a better context-package proposal and bring it back for discussion.
- Liudmila to organize remaining small issues and prepare agenda items.

## Participants
Max Ind, Trask Stalnaker, Liudmila Molkova, Dylan Russell, Serge Panarin, Aaron Abbott, Neil Yashinsky
