## Meeting Notes

### Attendees
- Aaron Abbott (Google)
- John McBride (Paper Compute Co.)
- Habiba Mohamed (Microsoft)
- Liudmila Molkova (Google)
- Trask Stalnaker (Microsoft)
- Dat Ngo (Arize AI)
- Ankit Singhal (Microsoft)
- Mohnish (Reins AI)
- Shuwen Pan (Cisco)
- Josh Winerman (Cisco/Splunk)
- Avani Chheda (Microsoft)

### Agenda
- [Ziming] Semantic conventions for LLM inference engine observability  [https://github.com/open-telemetry/semantic-conventions-genai/issues/408](https://github.com/open-telemetry/semantic-conventions-genai/issues/408)
- [Steve] [https://github.com/open-telemetry/semantic-conventions-genai/pull/410](https://github.com/open-telemetry/semantic-conventions-genai/pull/410)
- [John] Did this series move to the LFX platform? Curious why - some serious limits to “accessibility” of the community
- —-----------------
- [Trask] Mark `gen_ai.tool.description` (Recommended) and `gen_ai.tool.definition` (Opt-In) as sensitive
  - E.g. for dynamically created tools, similar to dynamically created agents, where it can be better to put specifics (e.g. a specific user’s info) into the tool description and/or definition
- [Habiba] Guardrail PR successor to Nagkumar’s [#262](https://github.com/open-telemetry/semantic-conventions-genai/pull/262) [https://github.com/open-telemetry/semantic-conventions-genai/pull/427](https://github.com/open-telemetry/semantic-conventions-genai/pull/427)
  - wave 1 feedback applied
  - Open: security namespace vs gen_ai.guardrail.*
- [Ankit] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
- [Aaron] Checking on [main-agent entity PR](https://github.com/open-telemetry/semantic-conventions-genai/pull/270)
- [Mohnish] [https://github.com/open-telemetry/semantic-conventions-genai/pull/359](https://github.com/open-telemetry/semantic-conventions-genai/pull/359)
