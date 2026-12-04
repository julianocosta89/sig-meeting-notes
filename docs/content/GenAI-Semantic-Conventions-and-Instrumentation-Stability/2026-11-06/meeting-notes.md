## Meeting Notes

### Attendees
- Trask
- Max
- Matt
- Liudmila
- Aaron
- Dylan

### Agenda
- Is_nested [https://github.com/open-telemetry/semantic-conventions-genai/pull/689](https://github.com/open-telemetry/semantic-conventions-genai/pull/689)
  - Gen_ai.agent_invocation.is_nested
    - Gen_ai.agent
      - Invocation.is_nested
      - name
    - Span type:
      - gen_ai.invoke_agent
      - Gen_ai.agent_invocation
    - Drop `is_`
    - Default / requirement level
      - Query ergonomics: top level == true
      - Gen_ai.agent?invocation.root = True
  - Parts / schemas
  - [Disallow null optional GenAI JSON fields, #454](https://github.com/open-telemetry/semantic-conventions-genai/pull/454)
    - TODO
      - Aaron to send to PR to make non-discriminators not required [https://github.com/open-telemetry/semantic-conventions-genai/issues/619](https://github.com/open-telemetry/semantic-conventions-genai/issues/619)
      - #540
  - **Tool-result representation** (competing alternatives)
    - [Make gen_ai.tool.call.result an object with value and parts, #676](https://github.com/open-telemetry/semantic-conventions-genai/pull/676)
  - prompt https://github.com/open-telemetry/semantic-conventions-genai/pull/696
- [https://github.com/open-telemetry/semantic-conventions-genai/pull/565](https://github.com/open-telemetry/semantic-conventions-genai/pull/565)
- [https://github.com/open-telemetry/semantic-conventions-genai/issues/695](https://github.com/open-telemetry/semantic-conventions-genai/issues/695)
- [https://github.com/open-telemetry/semantic-conventions-genai/pull/696](https://github.com/open-telemetry/semantic-conventions-genai/pull/696)
