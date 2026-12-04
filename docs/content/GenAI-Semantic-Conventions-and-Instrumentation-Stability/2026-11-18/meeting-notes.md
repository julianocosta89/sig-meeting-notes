## Meeting Notes

### Agenda
- Nice to haves for upcoming release (in terms of most breaking)
  - [Replace gen_ai.prompt.variable with structured gen_ai.prompt.variables object attribute](https://github.com/open-telemetry/semantic-conventions-genai/pull/696)
    - Target this one only. Then make release!
  - [Make gen_ai.tool.call.result an object with value and parts](https://github.com/open-telemetry/semantic-conventions-genai/pull/676) (or one of the alt PRs)
  - [Span + metric definitions principles for agents, inference, control plane](https://github.com/open-telemetry/semantic-conventions-genai/issues/249)
  - [How to record model refusals?](https://github.com/open-telemetry/semantic-conventions-genai/issues/609)
- [Max Ind](mailto:dmmaster335@gmail.com) [https://github.com/open-telemetry/semantic-conventions-genai/pull/689](https://github.com/open-telemetry/semantic-conventions-genai/pull/689) (went with `gen_ai.agent.invocation.root` because: no `is_` and it seems slightly more reliable [https://rkest.github.io/hypertextmarkdownslop/genai_semconv/689-nesting-valence.html](https://rkest.github.io/hypertextmarkdownslop/genai_semconv/689-nesting-valence.html)).
- [dylanrussell] [Duplicate telemetry suppression](https://github.com/open-telemetry/semantic-conventions-genai/issues/682)
  - For now lets just have the outermost layer put a unique per-span key into the context for the duration of the operation ?
