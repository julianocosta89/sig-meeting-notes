## Meeting Notes

### Agenda
- [Tracking]()
- Inference operation name - [https://github.com/open-telemetry/semantic-conventions-genai/issues/544](https://github.com/open-telemetry/semantic-conventions-genai/issues/544)
  - Check aaif taxonomy
  - Let's send a PR clarifying inference is logical operation
    - AI: Liudmila
- Aggregated tokens
  - Main agent
    - aggregate.usage: 2
    - Agent 1 client
      - aggregate.usage: 1  or usage: 1
    - Agent 2 internal
      - aggregate.usage: 1
      - Inference
        - Usage: 1
        - Inference
          - Usage: 1  # We can't solve this problem
  - 2 options
    - Try to come up with aggregate.usage draft to see how it works
      - AI: Liudmila
    - Document (everywhere!!!! Spec, blogs) that it's invalid to sum up attributes without filtering to span type and service name
- Agent-vs-workflow
