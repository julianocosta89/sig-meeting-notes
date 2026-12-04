## Meeting Notes

### Attendees
- Jason (Splunk)
- Hanson Ho (Embrace)

### Agenda
- (Hanson) Using require()
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/462#discussion_r3169732449](https://github.com/open-telemetry/opentelemetry-kotlin/pull/462#discussion_r3169732449) comment
  - We should consider just defaulting/falling back to the invalid context/state
- [carlos] Attributes discussion: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/401](https://github.com/open-telemetry/opentelemetry-kotlin/issues/401)
  - No SIG today, upon calling SetAttributes() (plural), will clear all existing attributes.
  - Wondering whether the Spec may need a clarification to make it super clear the expected behavior.
  - So we do have consensus now about the implementation –
    - Api has optional setAttrributes() (plural) that allows for setting many
    - Does not have to replace/clear other attributes
    - We are consistent with java’s implementation already/now.
- AnyValue PR is looking good – but can we add the nullobject case? NullAnyValue or whatever.
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/453/changes](https://github.com/open-telemetry/opentelemetry-kotlin/pull/453/changes)
