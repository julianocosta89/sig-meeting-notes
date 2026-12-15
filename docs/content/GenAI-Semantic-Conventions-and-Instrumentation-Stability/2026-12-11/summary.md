## Key Topics
- **Finish reason normalization:** Provider finish reasons are inconsistent. Proposal is to keep the raw value and add a normalized, low-cardinality status, since the raw values vary widely and are sometimes arrays with multiple choices.
- **Renaming to GenAI response status:** Finish reasons would move to a raw response status attribute covering both completion and lifecycle, with a normalized operation status alongside it. Agents mostly need lifecycle states rather than completion reasons.
- **Normalized enum values:** Candidate values include success, incomplete (e.g., max tokens), requires action, cancellation, refusal, and error. Open questions remain on whether to include "completed" and how to classify tools-vs-approval states.
- **HTTP status analogy:** The group compared the design to HTTP status codes, with a code plus subcode, and kept error type separate so applications can override whether a refusal counts as an error.
- **Scope decision:** Start with inference only before extending the design to agents.

## Action Items
- Liudmila Molkova: Draft the PRs for the normalized status and raw response status design, covering inference only, and send them for review.
- Trask Stalnaker: Review the inference-focused PRs once they are posted.

## Participants
Trask Stalnaker, Liudmila Molkova, Emil (LangChain)
