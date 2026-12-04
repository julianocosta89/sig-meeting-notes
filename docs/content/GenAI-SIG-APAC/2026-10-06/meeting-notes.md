## Meeting Notes

### Attendees
- Victor
- Trask
- Liudmila
- Emil
- Nida
- Tyler
- Iwa
- Josh Bonczkowski
- Endre Sara
- Neil Fajardo
- Shuwen Pan
- Nikhil
- Christopher
- Ankit Singhal (Microsoft)
- Pranav Sharma
- Chris Larsen (Netflix)
- Yuan Gao (Google)
- Zening Chen (Snowflake)

### Agenda
- [Steve is OOO and won’t be able to join the call] Could you please review [PR #552](https://github.com/open-telemetry/semantic-conventions-genai/pull/552) so we can move it forward?
- PRs to review
  - [dylan] [https://github.com/open-telemetry/opentelemetry-python-genai/pull/836/](https://github.com/open-telemetry/opentelemetry-python-genai/pull/836/) – OK to get rid of emit_event env var too?
  - Handoffs - [https://github.com/open-telemetry/semantic-conventions-genai/pull/447](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
    - AI Liudmila: review replies
- What's conformant for 3rd party project?
- Gen_ai.client.inference.duration [https://github.com/open-telemetry/semantic-conventions-genai/pull/521](https://github.com/open-telemetry/semantic-conventions-genai/pull/521) and inference operation [https://github.com/open-telemetry/semantic-conventions-genai/pull/562](https://github.com/open-telemetry/semantic-conventions-genai/pull/562)
- 9am PT
- [Liudmila] Agent vs workflow [https://github.com/open-telemetry/semantic-conventions-genai/issues/477](https://github.com/open-telemetry/semantic-conventions-genai/issues/477) and PR [https://github.com/open-telemetry/semantic-conventions-genai/pull/571](https://github.com/open-telemetry/semantic-conventions-genai/pull/571)
  - Consolidate agent/workflow/turn into single span type / metric
  - Span name can be specific to agent/workflow
  - “Workflow” terminology
    - Limit it to Graph based workflow?
    - Set of deterministic steps
  - As long as within a framework, inside one turn
- [Ankit, not able to attend call today. Please review this PR, would like to move forward on it.] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
  - Related: [https://github.com/open-telemetry/semantic-conventions/issues/3773](https://github.com/open-telemetry/semantic-conventions/issues/3773)
- [Nikhil] [Unified OpenTelemetry model for tracking agent-to-agent interactions by nikhilNava · Pull Request #447 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
  - Check if the updated scenario satisfies the client scenario
- [Nikhil] Guidance request
  - [https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/aws-bedrock.md](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/aws-bedrock.md)
    - What is the requirement here to add company specific refinement where some attributes like id are expected to be hardcoded values
  - Tool type / category expansion - Multiple tools might expose similar named methods or perform similar functions. We might need metadata to say the read/write tool is from ADO vs Github. Suggestion on how this can be represented?
- [Yuan Gao]  Telemetry Unification of Inference Serving Infra - Motivated from llm-d [OpenTelemetry Semantic Conventions for LLM Inference Serving Infrastructure ](https://docs.google.com/document/d/1YuaGm7m4wOkROT9dMZuxnbLiVWclqZNXE3vV0QKZbYY/edit?usp=sharing)
