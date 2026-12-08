## Key Topics
- **Licensing question:** Dan is checking whether the GPL exception for kernel eBPF programs covers programs that compile C code into a binary under Apache license. He's raising it in a legal service ticket, and Severin is still waiting on legal for a separate item.
- **Issue triage pass:** They went through the triage list and marked several issues as already tracked (sampling, Prometheus), accepted, or community feedback. Tagging an issue with a sig-issue label removes it from the report.
- **Follow-up automation problem:** The follow-up workflow isn't flagging issues as expected. Its diagnostic returned false for all 82 open triage-deciding issues, and the script takes about 2 to 3 minutes. The team concluded the label is only added once someone comments, and they questioned whether that's the intended behavior.
- **Community feedback routing:** A question about SDK-level configuration to disable individual spans was moved to the spec meeting. A custom metric attributes question stays open for discussion.

## Action Items
- Dan to ping legal again on the eBPF licensing service ticket.
- Severin to report findings from the local diagnostic run in the channel.
- Consider making the follow-up workflow run in verbose mode, or setting verbose automatically on manual dispatch.
- Someone to open a PR replacing the replaceable occurrences across about 20 repositories.
- Severin to bring the SDK disable-spans feedback to the spec meeting.
- Remove the stale label from the recently closed issue.
- Revisit the follow-up logic later (explicitly deferred, not for today).

## Participants
Dan Gomez Blanco, Severin Neumann (Bronto)
