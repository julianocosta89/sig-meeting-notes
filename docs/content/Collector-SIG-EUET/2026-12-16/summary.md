## Key Topics
- **Stability Phase 1:** No updates on the board items.
- **Status state machine resource leak:** Components removed during partial configuration reloads keep their state machines, since they are only cleaned up on full reloads. A PR to fix this has grown into a broader design discussion.
- **Proposed "removed" status:** Only the component graph knows whether a component exists, so the proposal adds a status that only the graph can emit to mark a component as definitively gone. Status aggregators in Contrib (used by the HealthCheck extension and OpAMP) need this to drop component information safely.
- **Design tradeoff:** Tying component existence to "stopped" status would break if future per-component config reloads stop and restart the same component under the same ID, so existence is kept separate from stopped state.

## Action Items
- Move the design discussion from the PR to a GitHub issue, since it is becoming a general design question (raised by Mikołaj Świątek).
- Interested members to review the PR/issue and share opinions on the proposed "removed" status (no decision needed at this meeting).

## Participants
Jade Guiton, Mikołaj Świątek, krajo, Jan Korona
