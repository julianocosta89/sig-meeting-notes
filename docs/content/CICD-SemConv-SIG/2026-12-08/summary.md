## Key Topics
- **Deterministic Intent ID attribute:** Christophe presented a proposal for a deterministic intent ID attribute. Robert and Christophe agreed it is a valid use case and can be accepted, with the understanding that the design may still evolve through PR review.
- **Lifecycle events for long-running spans (CICD):** Christophe prototyped lifecycle events (start, heartbeat, end) and a collector connector that rebuilds spans, with persistent storage. Discussion covered opt-in behavior, severity levels, and whether the events should be generalized beyond CICD. Alan described his controller-restart use case and plans to review the prototype and possibly implement it.
- **Parent vs. link for incoming context and propagation:** Robert shared a proposal to disable incoming span creation by default, make parent-or-link opt-in, and always propagate outgoing context. Carlos pointed to the related Trace Continuation Strategy proposal. Robert plans to review it and may block stabilization until it is resolved.
- **GitHub Actions observability infrastructure:** Adriel described a secure setup for the GitHub receiver using Cloudflare Zero Trust, IP allow-listing, and HMAC validation. Christophe plans an end-to-end demo of long-running events as a side project.

## Action Items
- Robert: Review the Trace Continuation Strategy proposal and check for conflicts with the propagation PR; notify the group when the PR is ready for another review round.
- Robert: Complete an internal first iteration of the WorkVyPR before making it public.
- Alan: Review Christophe's lifecycle events prototype and attempt an implementation against his own system if time allows.
- Christophe: Send GitHub account details to Adriel on Slack so he can be added to the private infrastructure repository.
- Adriel: Add Christophe to the private repository and share the collector configuration.
- Group: Confirm the Christmas break schedule, since the calendar has not been updated yet.

## Participants
Robert Pająk, Alan Clucas, Christophe Kamphaus, Carlos Alberto Cortez, Adriel Quinn Perkins
