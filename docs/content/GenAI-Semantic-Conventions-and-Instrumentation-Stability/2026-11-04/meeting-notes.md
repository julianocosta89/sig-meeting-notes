## Meeting Notes

### Attendees
- Liudmila
- Trask
- Aaron

### Agenda
- Renamings
  - Need approval from Non-MSFT
    - [Move execute tool signals to `execute-tool.md`, rename span type to `gen_ai.execute_tool`, #636](https://github.com/open-telemetry/semantic-conventions-genai/pull/636)
      - [Use `gen_ai.client.invoke_agent.duration` metric for remote agent invocations, move invoke agent client signals to one file, #635](https://github.com/open-telemetry/semantic-conventions-genai/pull/635)
    - Need approval from non-googler
      - [Add internal invoke-agent exception event, #670](https://github.com/open-telemetry/semantic-conventions-genai/pull/670)
      - [Add client fetch-response exception event, #669](https://github.com/open-telemetry/semantic-conventions-genai/pull/669)
      - [Add execute-tool exception event, #668](https://github.com/open-telemetry/semantic-conventions-genai/pull/668)
      - [Add client invoke-agent exception event, #667](https://github.com/open-telemetry/semantic-conventions-genai/pull/667)
      - [Add client embeddings exception event, #659](https://github.com/open-telemetry/semantic-conventions-genai/pull/659)
      - [Add client inference exception event, #658](https://github.com/open-telemetry/semantic-conventions-genai/pull/658)
      - [Require structured GenAI content attributes, #634](https://github.com/open-telemetry/semantic-conventions-genai/pull/634)
  - Parts / schemas
    - **Structured-content contract**
      - [Require structured GenAI content attributes, #634](https://github.com/open-telemetry/semantic-conventions-genai/pull/634)
      - [fix(gen-ai): use standard base64 for BlobPart JSON content, #540](https://github.com/open-telemetry/semantic-conventions-genai/pull/540)
        - Document around, JSON schema is not good fit
        - Liudmila to send PR to polish wording
      - [Disallow null optional GenAI JSON fields, #454](https://github.com/open-telemetry/semantic-conventions-genai/pull/454)
        - TODO
        - Aaron to send to PR to make non-discriminators not required [https://github.com/open-telemetry/semantic-conventions-genai/issues/619](https://github.com/open-telemetry/semantic-conventions-genai/issues/619)
    - **Tool-result representation** (competing alternatives)
      - [Make gen_ai.tool.call.result an object with value and parts, #676](https://github.com/open-telemetry/semantic-conventions-genai/pull/676)
        - Variations
          - Top level props flattened into individual attributes: [Allow any JSON value in gen_ai.tool.call.result and add gen_ai.tool.call.result_parts, #653](https://github.com/open-telemetry/semantic-conventions-genai/pull/653)
          - List of Union[object | list] discriminated by type: [Accept any tool return value in `gen_ai.tool.call.result`, #604](https://github.com/open-telemetry/semantic-conventions-genai/pull/604)
      - object | array [Allow any JSON value in gen_ai.tool.call.result, #654](https://github.com/open-telemetry/semantic-conventions-genai/pull/654)
