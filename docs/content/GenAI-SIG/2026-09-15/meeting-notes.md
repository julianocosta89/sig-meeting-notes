## Meeting Notes

### Attendees
- Steve
- Dylan Russell
- Emil
- Liudmila
- Trask
- John McBride (Paper compute co)
- Leighton
- Wolfgang Therrien (Honeycomb)
- Ankit Singhal (Microsoft)
- Aaron Abbott (Google)
- Christopher Cordi
- Zening Chen(Snowflake)
- Nikhil Chiltur Navakiran (Microsoft)
- Josh Winerman (Cisco/Splunk)
- Dat Ngo (Arize AI)

### Agenda
- [Steve] A2A Protocol related questions:
  - What are the community's future plans regarding the design of a2a-related semantics? Will priority be given to directly incorporating the a2a protocol specifications into OTel GenAI?
  - In multi-agent scenarios, task-related fields—such as `task.id`([Related issue](https://github.com/open-telemetry/semantic-conventions-genai/issues/37))—are crucial, and the a2a protocol includes corresponding definitions. If the a2a protocol becomes part of the OTel GenAI semantics, will the relevant fields from a2a be used directly?
  - Related PR: [https://github.com/open-telemetry/semantic-conventions-genai/pull/195](https://github.com/open-telemetry/semantic-conventions-genai/pull/195)
- [Ankit] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
  - Related: [https://github.com/open-telemetry/semantic-conventions/issues/3773](https://github.com/open-telemetry/semantic-conventions/issues/3773)
- [Surya] A2A semantic conventions
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/195](https://github.com/open-telemetry/semantic-conventions-genai/pull/195)
- [Nikhil] agent-to-agent tracing with invoke agent and execute tool
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/447](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
  - Execute tool -> refinement
- [dylan] Can we [change the event enabled logic](https://github.com/open-telemetry/opentelemetry-python-genai/blob/main/util/opentelemetry-util-genai/src/opentelemetry/util/genai/utils.py#L96-L126) (don’t use the content capture flag to determine if event is enabled. Default to event enabled = True). Maybe get rid of the flag entirely. [Related issue](https://github.com/open-telemetry/opentelemetry-python-genai/issues/619)
  - Let’s rely on newly implement Logger [Enabled flags](https://github.com/open-telemetry/opentelemetry-python/pull/5380)
  - Update genai-semconv to make the event severity lower
- [Zening] adding gen_ai.conversation.id on tool call span
- [https://github.com/open-telemetry/semantic-conventions-genai/issues/507](https://github.com/open-telemetry/semantic-conventions-genai/issues/507)
- [https://github.com/open-telemetry/semantic-conventions-genai/pull/518](https://github.com/open-telemetry/semantic-conventions-genai/pull/518)
- [trask] we should be intentional about the denormalization. Initially said we wouldn’t do it in semconv but it is super useful at query time
- [aaron] we already do for inference [https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md#inference](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md#inference)
- [Liudmila] Skills [https://github.com/open-telemetry/semantic-conventions-genai/pull/498](https://github.com/open-telemetry/semantic-conventions-genai/pull/498)
