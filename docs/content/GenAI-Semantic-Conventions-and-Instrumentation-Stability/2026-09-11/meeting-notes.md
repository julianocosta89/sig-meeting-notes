## Meeting Notes

### Attendees
- Trask
- Liudmila
- Wolfgang
- Dylan
- Surya
- Siri
- Emil
- Christopher
- Aaron
- Neil

### Agenda
- Scope of the stabilization effort
- [https://github.com/open-telemetry/semantic-conventions-genai/issues/511](https://github.com/open-telemetry/semantic-conventions-genai/issues/511)
  - Other options
    - MCP
    - Embeddings
    - Retrieval
    - Evaluations
  - Inference event
    - Backends still prefer complex attributes on events
    - Capturing them separate from sampling rate without having to implement complex rules
    - Helps with storing sensitive data
      - Brings in ref discussion (needs clarity, may or may not need stability)
      - Hook semantics [https://github.com/open-telemetry/semantic-conventions-genai/blob/0c87594975195608dc91b3f702e250a7b240c151/docs/gen-ai/gen-ai-spans.md?plain=1#L1316-L1321](https://github.com/open-telemetry/semantic-conventions-genai/blob/0c87594975195608dc91b3f702e250a7b240c151/docs/gen-ai/gen-ai-spans.md?plain=1#L1316-L1321)
  - Add workflow span explicitly (with note it may be merged into invoke agent)
  - Which attributes?
    - Parts / schemas
      - Plan for how to evolve them
    - How to handle generic part
- For Monday
  - Usage: [https://github.com/open-telemetry/semantic-conventions-genai/pull/374](https://github.com/open-telemetry/semantic-conventions-genai/pull/374)
  - Metric renames: [https://github.com/open-telemetry/semantic-conventions-genai/issues/249](https://github.com/open-telemetry/semantic-conventions-genai/issues/249)
  - Look through stabilization board [https://github.com/orgs/open-telemetry/projects/204/views/2](https://github.com/orgs/open-telemetry/projects/204/views/2)
