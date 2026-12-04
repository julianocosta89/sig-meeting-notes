## Meeting Notes

### Attendees
- Trask
- Liudmil
- Max
- Felix
- Mikolaj
- Dylan
- Christopher

### Agenda
- [felix] Anthropic just announced native support for OpenTemetry/GenAI:
  - [https://x.com/ClaudeDevs/status/2110421732029063352](https://x.com/ClaudeDevs/status/2110421732029063352)
  - Docs: [https://platform.claude.com/docs/en/manage-claude/opentelemetry](https://platform.claude.com/docs/en/manage-claude/opentelemetry)
  - Span reference might be especially interesting for this group: [https://platform.claude.com/docs/en/api/opentelemetry/spans](https://platform.claude.com/docs/en/api/opentelemetry/spans)
- [Tracking]()
- **For Friday, let’s review**
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/593](https://github.com/open-telemetry/semantic-conventions-genai/pull/593)
  - [https://github.com/open-telemetry/semantic-conventions-genai/issues/592](https://github.com/open-telemetry/semantic-conventions-genai/issues/592)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/548](https://github.com/open-telemetry/semantic-conventions-genai/pull/548)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/543](https://github.com/open-telemetry/semantic-conventions-genai/pull/543)
  - [https://github.com/open-telemetry/semantic-conventions-genai/issues/599](https://github.com/open-telemetry/semantic-conventions-genai/issues/599)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/584](https://github.com/open-telemetry/semantic-conventions-genai/pull/584/changes#r4254987578)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/562](https://github.com/open-telemetry/semantic-conventions-genai/pull/562)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/447](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/574](https://github.com/open-telemetry/semantic-conventions-genai/pull/574)
- [Tatsuhiko (not in call)] Token usage: [#536](https://github.com/open-telemetry/semantic-conventions-genai/pull/536) merged. Reviews: [#593](https://github.com/open-telemetry/semantic-conventions-genai/pull/593) (0 with `unknown` modality on the cache/reasoning counters, fixes [#592](https://github.com/open-telemetry/semantic-conventions-genai/issues/592); will follow [#591](https://github.com/open-telemetry/semantic-conventions-genai/issues/591) for reasoning), [#548](https://github.com/open-telemetry/semantic-conventions-genai/pull/548) ([#502](https://github.com/open-telemetry/semantic-conventions-genai/issues/502)), conformance [#259](https://github.com/open-telemetry/semantic-conventions-conformance/pull/259) (mock fixtures for the reference scenario).
- Max & Mikołaj: [https://github.com/open-telemetry/semantic-conventions-genai/pull/571](https://github.com/open-telemetry/semantic-conventions-genai/pull/571)
  - Changed turn operation from `handle_turn` to `handle_conversation_turn`	to remove ambiguity.
  - Added naming breakdown per-framework: [https://github.com/open-telemetry/semantic-conventions-genai/pull/571#issuecomment-6145786926](https://github.com/open-telemetry/semantic-conventions-genai/pull/571#issuecomment-6145786926)
  - Clarified semantics for different operation names: [https://github.com/open-telemetry/semantic-conventions-genai/pull/571/changes#diff-5183ed68de81fe666274b64e46e9c3f9fc6ea6c358abd6f9b3b3f9cb3f1c7a13R564-R587](https://github.com/open-telemetry/semantic-conventions-genai/pull/571/changes#diff-5183ed68de81fe666274b64e46e9c3f9fc6ea6c358abd6f9b3b3f9cb3f1c7a13R564-R587)
- [Different issue] Review pls #[574](https://github.com/open-telemetry/semantic-conventions-genai/pull/574) adds metrics for loading skill, and refinements to gen_ai.execute_tool.duration for skill operations
- [https://github.com/open-telemetry/semantic-conventions-genai/pull/447](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
- [liudmila] close on inference term [https://github.com/open-telemetry/semantic-conventions-genai/pull/562](https://github.com/open-telemetry/semantic-conventions-genai/pull/562)
- [aaron] updated to differentiate custom and generic(future) parts [https://github.com/open-telemetry/semantic-conventions-genai/pull/584/changes#r4254987578](https://github.com/open-telemetry/semantic-conventions-genai/pull/584/changes#r4254987578)
