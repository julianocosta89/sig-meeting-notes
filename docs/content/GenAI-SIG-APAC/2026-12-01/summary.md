## Key Topics
- **Cost/billing attributes for GenAI:** Several related issues exist with no clear owner. Liudmila asked for them to be consolidated into one end-to-end proposal covering where cost data originates, how to get actual (not hard-coded) costs, and what the instrumentation and collector would need.
- **Context window and compaction telemetry (Tom Yu):** Proposes recording context window size, utilization, and compaction spans, since the current GenAI conventions only flag whether a request was compacted. Compaction may be a child span of the chat span, and the target is agent harnesses such as Claude Code, Codex, and OpenClaw. A prototype exists in an OTel Collector pilot. Liudmila suggested a small PR introducing the compaction span and attributes, linked to the prototype.
- **Python GenAI PR status:** A PR was closed while waiting on the author. Liudmila reopened it and explained that the review dashboard shows items waiting on maintainers. Outstanding Copilot comments need to be resolved or addressed.
- **User ID PR feedback:** Liudmila's review comments are mostly cosmetic. Steve will check and reply to them.

## Action Items
- Huxing Zhang: Draft a general problem-space summary of the cost-related GitHub issues, and tell Steve about the outcome.
- Tom Yu: Open a PR introducing the compaction span and context-window attributes, with a link to the collector prototype.
- Huxing Zhang: Ask Ziming to address or resolve the Copilot comments on the Python GenAI PR and update its status on the dashboard.
- Steve Rao: Review Liudmila's comments on the user ID PR and reply.

## Participants
Liudmila Molkova, Huxing Zhang, Steve Rao, Tom Yu
