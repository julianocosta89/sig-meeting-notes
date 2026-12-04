## Key Topics
- Year-end planning: the group agreed to set 2027 goals and run a year-in-review, likely at a meeting in early January, with metrics on PR/issue throughput and goal-related work to scope realistic targets. Tyler suggested combining the review and planning into one blog post.
- Release prep: Robert plans to cut a release tonight and move unready PRs to the next release, and noted the changelog is large.
- Year-end PR backlog: Tyler said PR activity drops over the holidays, with fewer complex PRs and more first-time contributions, and that asynchronous review is acceptable.
- Priorities for 2027: David proposed stabilizing HTTP and gRPC instrumentations now that semantic conventions are stable. The group discussed profiling, with correlated profiles seen as a completeness feature alongside eBPF profiling.
- Opt-in attributes issue: David found that the default-attributes configuration drops attributes added via labelers or dynamic sources. Options include a keys function, switching to default-off opt-in, or context-scoped attributes. Tyler suggested holding stabilization until the spec responds, and David will raise it with the spec group and gate opt-in attributes behind environment variables for now.

## Action Items
- Tyler and others to think about 2027 goals and surface personal or company goals before the next meeting.
- Set up year-in-review metrics (PR and issue counts, goal-related ratio) and plan the review for early January.
- Robert to create and tag the release tonight, removing unready PRs from the milestone.
- David to raise the default-attributes/labeler issue with the spec group and gate opt-in attributes behind environment variables.
- Tyler to consider consulting the Java maintainers (Trask) on how they handle this attribute problem.
- Puneet to review pending issues and pick up work.

## Participants
Tyler Yahn, Puneet Singh, Bryan Boreham, David Ashpole, Robert Pająk
