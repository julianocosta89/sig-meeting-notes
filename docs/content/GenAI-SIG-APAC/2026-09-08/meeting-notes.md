## Meeting Notes

### Attendees
- Victor
- Trask
- Liudmila
- Dylan
- Iwa Wong
- Ankit Singhal (Microsoft)
- Habiba Mohamed (Microsoft)
- Shuwen Pan (Cisco)
- Josh Bonczkowski (New Relic)
- Chris Cordi
- Josh Winerman (Cisco/Splunk)
- Zening Chen (Snowflake)
- Nikhil Chitlur Navakiran (Microsoft)
- Chris Larsen (Netflix)
- Neil Yashinsky (ContextCore)

### Agenda
- [Liudmila] Usage metrics naming - [https://github.com/open-telemetry/semantic-conventions-genai/pull/374](https://github.com/open-telemetry/semantic-conventions-genai/pull/374)
- 9:00 pt
- [Liudmila] Stabilization effort kick-off this week - first call on Wed ?
  - AI Trask to post schedule in slack
- [Liudmila] Looking for reviews on a trivial PR marking agent name sampling-relevant on tool span [https://github.com/open-telemetry/semantic-conventions-genai/pull/495](https://github.com/open-telemetry/semantic-conventions-genai/pull/495)
- [Habiba] GenAI security guardrail PR, ready for re-review
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/427](https://github.com/open-telemetry/semantic-conventions-genai/pull/427)
- [Ankit] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
- [Liudmila] Suppression for events [https://github.com/open-telemetry/semantic-conventions-genai/pull/475](https://github.com/open-telemetry/semantic-conventions-genai/pull/475)
- [Liudmila] Suggesting to move docs around
  - Operation focused
  - Inference
    - Span, metric, events in one page
    - Non-normative
      - Examples
  - Embeddings
  - Remote agents
    - Create
    - Invoke
  - Local Agents
    - Invoke
    - Memory
  - Evaluations
  - Harness
- [Nikhil] [Unified OpenTelemetry model for tracking agent-to-agent interactions by nikhilNava · Pull Request #447 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
