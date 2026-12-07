## Meeting Notes

### Attendees
- Liudmila
- Max
- Mikolaj
- Trask

### Agenda
- [trask] How does introducing invoke_agent server span affect things?
  - It feels very similar to gen_ai.invoke_agent.internal span
  - gen_ai.agent.invocation.root
  - gen_ai.invoke_agent.duration - is it included here, or as gen_ai.invoke_agent.server.duration
- [liudmila] Tool result, back to null representation [https://github.com/open-telemetry/semantic-conventions-genai/pull/676](https://github.com/open-telemetry/semantic-conventions-genai/pull/676)
- [[Max Ind](mailto:maxind@google.com)] [https://github.com/open-telemetry/semantic-conventions-genai/pull/775](https://github.com/open-telemetry/semantic-conventions-genai/pull/775)
