## Meeting Notes

### Attendees
- Rob Cowart (ElastiFlow)
- Josh Suereth
- Daniel Dyla (Dynatrace)

### Agenda
- Spec PRs
  - [https://github.com/open-telemetry/opentelemetry-specification/pull/5057](https://github.com/open-telemetry/opentelemetry-specification/pull/5057)
  - [https://github.com/open-telemetry/opentelemetry-specification/pull/5147](https://github.com/open-telemetry/opentelemetry-specification/pull/5147)
    - SchemaURL 'broken'
      - Allow implementations to keep existing schema URL behavior.
      - Use entities Schema URL for new validation features
    - Could think about special case schema-url for "schemaless" attributes, a.l.a. go impl.  If new resource has "schemaless" schema, it would not change schema-url from old resource.
- Network Entities - Rob
