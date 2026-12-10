## Meeting Notes

### Attendees
- Trask
- Aaron
- Dylan
- Max
- Mikolaj
- Emil

### Agenda
- [[Max Ind](mailto:maxind@google.com)] on gen_ai.main_agent.name ([809](https://github.com/open-telemetry/semantic-conventions-genai/pull/809))
  - After [571](https://github.com/open-telemetry/semantic-conventions-genai/pull/571) ADK's main agent doesn’t have a name
    - [aaron] WDYM?
    - [max] Because we 571 makes the runner the entrypoint, which doesn’t have any name
    - [aaron] is this a stopgap until we have entities?
      - [https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/entities/4665-multiple-resource-in-sdk.md](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/entities/4665-multiple-resource-in-sdk.md)
      - Allows creating a provider [bound to an entity](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/entities/4665-multiple-resource-in-sdk.md#sdk-details)
      - Open question is if it can/will be context scoped rather than isolated providers.
      - See [future possibilities](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/entities/4665-multiple-resource-in-sdk.md#future-possibilities)
  - This is a possible ADK trace:
    - invoke_runner (no name)
      - invoke_agent agent1
      - invoke_agent agent2
  - We **could** name the invoke_runner for example: “invoke_runner {agent}_runner” (in the above trace, it’d be “invoke_runner agent1_runner”
  - If this ever starts being propagated cross-process though, it’d break the process local use-case. We’d force users to either be able to answer cross-process, or process-local questions. Never both.
  - If we keep the process local, should we remove `gen_ai.agent.invocation.root`? After adding `gen_ai.main_agent.name`, the root=true case is equivalent to `main_agent.name=agent.name`.
  - What’s the benefit of main_agent over [https://github.com/open-telemetry/semantic-conventions-genai/pull/775](https://github.com/open-telemetry/semantic-conventions-genai/pull/775) (see: [https://rkest.github.io/hypertextmarkdownslop/genai_semconv/agent-token-attribution.html](https://rkest.github.io/hypertextmarkdownslop/genai_semconv/agent-token-attribution.html))?
- [dylan] [https://github.com/open-telemetry/semantic-conventions-genai/issues/610#issuecomment-7562834666](https://github.com/open-telemetry/semantic-conventions-genai/issues/610#issuecomment-7562834666) – apply completion hook to individual parts
