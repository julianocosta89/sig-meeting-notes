## Meeting Notes

### Attendees
- Ankit Singhal (Microsoft)
- Iwa Wong
- Surya
- Felix
- Trask
- Dylan
- Aaron
- Emil (LangChain)
- Tammy
- Nida
- Joshua
- Chip
- Leighton
- Siri
- Neil
- Sallyann
- Nikhil Chitlur Navakiran(Microsoft)

### Agenda
- [Steve] Skill Related PR：[https://github.com/open-telemetry/semantic-conventions-genai/pull/498](https://github.com/open-telemetry/semantic-conventions-genai/pull/498)
- [Felix] Tool result types: Object, any, or content parts? [https://github.com/open-telemetry/semantic-conventions-genai/issues/532](https://github.com/open-telemetry/semantic-conventions-genai/issues/532)
- [Ankit] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
  - Related: [https://github.com/open-telemetry/semantic-conventions/issues/3773](https://github.com/open-telemetry/semantic-conventions/issues/3773)
- [Felix] Finish_reasons: [https://github.com/open-telemetry/semantic-conventions-genai/issues/533](https://github.com/open-telemetry/semantic-conventions-genai/issues/533)
  - Lets do some spelunking
  - [aaron] [https://github.com/open-telemetry/semantic-conventions-genai/blob/c88d504ab3d9879f8e50d3cc87e69775e11db234/docs/gen-ai/openai.md](https://github.com/open-telemetry/semantic-conventions-genai/blob/c88d504ab3d9879f8e50d3cc87e69775e11db234/docs/gen-ai/openai.md)
  - [aaron] json schema evolution is problematic +1 [https://github.com/open-telemetry/semantic-conventions-genai/issues/534](https://github.com/open-telemetry/semantic-conventions-genai/issues/534)
  - Types allowAdditional and it means that new keys can conflict
  - [Trask] I think prefixing makes the most sense
  - [aaron] can we just let vendors add stuff into the existing schema?
  - [Iwa] concerned about having too much vendor sprawl vs normalizing. It’s incredibly useful to have the same shape across vendors.
- [Felix] How to represent server-side tool loops
- [Nikhil] [Unified OpenTelemetry model for tracking agent-to-agent interactions by nikhilNava · Pull Request #447 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
- [Nikhil] Tool type / category expansion
- ContextCore Summer 2026 Benchmark as reference “instanation”?
  - Real world example of the conventions in action across heterogeneous traffic of Google OpenAI, Anthropic across the same tasks
  - Measures using the vendor specific metrics
  - As per 527,488,59:
    - It seems that due to  OpenAI's tool `arguments` being a JSON string while the others are dicts, the normalization layer need to parse OpenAI's arguments to a dict — otherwise the emitted `tool_call` part carries an opaque string instead of a structure.
  - Benchmark Harness being considered for CNCF donation
