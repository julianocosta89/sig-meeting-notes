## Meeting Notes

### Attendees
- [Felix Becker](mailto:felix@anthropic.com)
- Trask
- Aaron
- Christopher
- Neil
- Emil
- Surya
- Dylan

### Agenda
- [Tracking]()
- [aaron] How do we make these breaking changes?
  - OTEL_SEMCONV_STABILITY_OPT_IN=database,gen_ai?
    - Not very flexible
  - Declarative Configuration: [https://github.com/open-telemetry/opentelemetry-configuration/blob/main/snippets/ExperimentalGeneralInstrumentation_semconv_stability_opt_in.yaml](https://github.com/open-telemetry/opentelemetry-configuration/blob/main/snippets/ExperimentalGeneralInstrumentation_semconv_stability_opt_in.yaml)
  - Should we be prescriptive of natively instrumented libraries and applications?
  - [aaron] will file an issue with some context:
- [felix] `chat` operation vs inference span and server-side tool loops [https://github.com/open-telemetry/semantic-conventions-genai/issues/544](https://github.com/open-telemetry/semantic-conventions-genai/issues/544)
- [iwa] invoke_agent
  - Relationship to MCP spans
  - Subagents
  - Tool call approvals
