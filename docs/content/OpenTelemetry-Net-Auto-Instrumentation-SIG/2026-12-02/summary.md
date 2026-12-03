## Key Topics
- **Release 1.22 planning:** Piotr released the RC of the Core SDK and wants the open items in one milestone before the 15 December target. Zach agreed to take on several, including porting a duck-typing null-ref fix from Datadog.
- **Serilog bridge PR:** Serilog's native trace context propagation is missing in some versions. The PR adds that support, extends CI to Linux and macOS, and is ready to merge after Zach's review.
- **.NET Framework support lifecycle:** Microsoft is dropping .NET Framework 4.6.2 in January, and the team must decide on 4.7.x. Rajkumar will ask Microsoft for official guidance, and Igor shared related findings.
- **Pending PRs and review backlog:** Several PRs need review, including the startup hook change (waiting about 3 weeks), an EF6-related PR, the Kafka tracing PR (to be deferred until messaging conventions stabilize), and a bytecode instrumentation argument-limit comment.
- **Contributor onboarding and project hygiene:** Miqueas joined and plans a plugin API PR, noting that plugin APIs are not stable across releases. eftiquar was told how to open a contributor-membership issue, which requires two sponsors. The project board does not yet reflect milestone and status changes.

## Action Items
- Zach Montoya: review the Serilog bridge PR and the startup hook PR, and comment on the 9-argument bytecode instrumentation limit.
- Zach Montoya: port the duck-typing null-ref fix from Datadog to release 1.22.
- Piotr Kiełkowicz: merge the Serilog PR if no review comes in by his next morning, and add the Log4Net/ILogger exception attribute issue to the milestone.
- Rajkumar Rangaraj: check with Microsoft on .NET Framework 4.7.x end-of-life and update the group on Slack.
- Igor Kiselev: share his .NET Framework / Windows support research link with Piotr.
- Miqueas Herrera: open the plugin API PR and discuss it at the next meeting.
- eftiquar: open a membership issue and assess the NuGet versioning upgrade work. Piotr will send the link.
- Piotr Kiełkowicz: fix the project board so milestones and statuses are reflected.

## Participants
Piotr Kiełkowicz, Zach Montoya, Miqueas Herrera, Alexey Pukhov, Igor Kiselev, Rajkumar Rangaraj, Chris Ventura, eftiquar
