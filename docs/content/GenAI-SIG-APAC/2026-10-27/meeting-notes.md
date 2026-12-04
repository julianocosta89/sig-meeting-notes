## Meeting Notes

### Attendees
- Daniel Rolles (BearingNode)
- Liudmila
- Pranav Sharma (Google)
- Shuwen Pan (Cisco)
- Habiba Mohamed (Microsoft)

### Agenda
- [Steve] clarify what 'chunk' means in time-to-chunk [https://github.com/open-telemetry/semantic-conventions-genai/pull/617](https://github.com/open-telemetry/semantic-conventions-genai/pull/617)
- [Steve]Add Agent Skill identity attributes [https://github.com/open-telemetry/semantic-conventions-genai/pull/551](https://github.com/open-telemetry/semantic-conventions-genai/pull/551)
- ---
- [holdover from Oct 13th meeting - agenda item not spoken about] Introduction to the BearingNode Lab: [https://github.com/BearingNode/bearingnode-lab/](https://github.com/BearingNode/bearingnode-lab/) - Focused on the MCP-Lineage workstream within the Lab: [https://github.com/BearingNode/bearingnode-lab/tree/main/mcp-lineage](https://github.com/BearingNode/bearingnode-lab/tree/main/mcp-lineage) - we have raised: [https://github.com/open-telemetry/semantic-conventions-genai/issues/589](https://github.com/open-telemetry/semantic-conventions-genai/issues/589) - Focused on boundary between MCP / OpenTelementry / OpenLineage; for additional context please see blogs here (overview CIO focused: [https://www.bearingnode.com/post/agentic-lineage-mcp-dio11y](https://www.bearingnode.com/post/agentic-lineage-mcp-dio11y)) or Data Engineering / Technical: [https://www.bearingnode.com/post/mcp-agent-data-dio11y](https://www.bearingnode.com/post/mcp-agent-data-dio11y))
- [Ankit]. Please review this PR, would like to move forward on it.] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
  - Related: [https://github.com/open-telemetry/semantic-conventions/issues/3773](https://github.com/open-telemetry/semantic-conventions/issues/3773)
- [Max & Mikołaj (absent)]. Please review the newest iteration of [https://github.com/open-telemetry/semantic-conventions-genai/pull/571](https://github.com/open-telemetry/semantic-conventions-genai/pull/571)
- [Dylan]: Consider applying upload hook to individual content parts inside input / output messages and/or any large span attribute across all span types [https://github.com/open-telemetry/semantic-conventions-genai/issues/610](https://github.com/open-telemetry/semantic-conventions-genai/issues/610)
- {Surya] Need help with merging this
- [Habiba] GenAI security guardrail PR, ready for re-review
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/427](https://github.com/open-telemetry/semantic-conventions-genai/pull/427)
