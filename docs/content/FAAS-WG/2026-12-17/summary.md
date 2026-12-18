## Key Topics
- **Node 24 warning logs in Lambda instrumentation:** The callback wrapper handler triggers warning logs for some customers. Raphael has a PR open in the JavaScript contrib repo that uses non-callback wrapping when the customer provides no callback.
- **Duplicate resource attributes:** The Telemetry API receiver and the resource detection processor both add resource attributes. The group agreed to keep resource detection in the processor, since it serves both entry points.
- **Telemetry API response codes:** James proposed returning 400 only when the request body can't be read, and 200 when the body is read but deserialization fails. The group questioned whether retries would ever succeed and discussed rate-limiting 400s per Lambda instance. No decision was reached, and Tyler asked for a deeper look.
- **Lambda web functions and re:Invent:** Raphael reported that the Lambda team plans OTel support for web functions, expected in January, which may require resource detector changes.

## Action Items
- Tyler Benson to review Raphael's JavaScript contrib PR for the Node 24 callback wrapper issue.
- Raphael to post the PR link in the meeting notes.
- James Thompson to investigate the Telemetry API 400/200 retry behavior further, including the AWS retry semantics, before deciding on the proposed change.
- Tyler Benson to review the pending dashboard PRs that James needs approved.

## Participants
Tyler Benson, James Thompson, Raphael RM Manke
