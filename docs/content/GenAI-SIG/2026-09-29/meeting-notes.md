## Meeting Notes

### Attendees
- Aaron
- Trask
- Tammy
- Christopher
- Emil
- Josh Bonczkowski
- Nikhil
- Leighton
- Dat Ngo (Arize AI)
- Zening Chen(Snowflake)

### Agenda
- Turn
  - Invoke agent and invoke workflow are both turns
  - Invoke subagent or tool is a step
  - Rename invoke_agent and invoke_workflow to turn
  - Outermost is the key
- gen_ai.client.inference.operation.output_tokens
  - If you get usage info, means operation is successful
  - Always record 0 with error.type
- gen_ai.client.inference.operation.input_tokens
  - Ever error.type?
  - If operation failed we don’t know
- —
- [Steve can’t attend the call] have reviewed the skill related PR：[https://github.com/open-telemetry/semantic-conventions-genai/pull/498](https://github.com/open-telemetry/semantic-conventions-genai/pull/498)
  - Has required approvals already
  - AI Trask to scan and merge by EOD
- [Ankit, not able to attend call today. Please review this PR, would like to move forward on it.] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
  - Related: [https://github.com/open-telemetry/semantic-conventions/issues/3773](https://github.com/open-telemetry/semantic-conventions/issues/3773)
  - Looking for further review/approval from Stephen Allen
- [aaron] [Main Agent #270](https://github.com/open-telemetry/semantic-conventions-genai/pull/270) last thoughts?
  - AI Trask to merge by EOD
- [Nikhil] PR review - [https://github.com/open-telemetry/semantic-conventions-genai/pull/447](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
- [Surya] how can we efficiently represent gen_ai.invoke_agent.duration in case of nested agents.
  - Related: [https://github.com/open-telemetry/semantic-conventions-genai/pull/385](https://github.com/open-telemetry/semantic-conventions-genai/pull/385)
  - Mark the outer/main agent
  - Turn issue: [https://github.com/open-telemetry/semantic-conventions-genai/issues/477](https://github.com/open-telemetry/semantic-conventions-genai/issues/477)
- [felix] Chat vs inference span, modeling server-side tool loops [https://github.com/open-telemetry/semantic-conventions-genai/issues/544](https://github.com/open-telemetry/semantic-conventions-genai/issues/544)
  - [aaron] [https://github.com/open-telemetry/semantic-conventions-genai/issues/231](https://github.com/open-telemetry/semantic-conventions-genai/issues/231) [https://github.com/open-telemetry/semantic-conventions-genai/issues/408](https://github.com/open-telemetry/semantic-conventions-genai/issues/408)
    - Some other related ones [https://github.com/open-telemetry/semantic-conventions-genai/issues?q=is%3Aissue%20state%3Aopen%20vllm](https://github.com/open-telemetry/semantic-conventions-genai/issues?q=is%3Aissue%20state%3Aopen%20vllm)
    - [LLM-D + OTLP GenAI SemConv](https://docs.google.com/document/d/1adtXR_UxQh9Y-Y-ePZSUQNuLdTZLJgAudbDRWdjZgys/edit?tab=t.0#heading=h.6b7ysuop596u) (discussion in 408 above)
  - Need 2 names
    - “Inference” could be
- [Nikhil] Tool type / category expansion - Multiple tools might expose similar named methods or perform similar functions. We might need metadata to say the read/write tool is from ADO vs Github. Suggestion on how this can be represented?
