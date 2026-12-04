## Meeting Notes

### Attendees
- Jason (Splunk)
- Jared Freeze (Palo Alto Networks)
- …

### Agenda
- [martin] enduser migration
  - need second approval on [https://github.com/open-telemetry/semantic-conventions-client-side/pull/33](https://github.com/open-telemetry/semantic-conventions-client-side/pull/33)
- [martin] device namespace modeling
  - v2 schema requires entities to have identifying attributes. The device entity has none, since device.id is opt-in and sensitive
  - core was going to remove the entity [https://github.com/open-telemetry/semantic-conventions/pull/4166](https://github.com/open-telemetry/semantic-conventions/pull/4166)
  - options
    - keep it as attribute group (no entity)
    - split into two entities, e.g. device.model and device (opted in)
      - proposed in [https://github.com/open-telemetry/semantic-conventions/issues/4189](https://github.com/open-telemetry/semantic-conventions/issues/4189)
      - Is a device model really an entity?
      - Is a device entity worth defining if most consumer apps can’t emit [device.id](http://device.id)?
  - makes sense to model as two entities
  - move over as an attribute group first
  - [https://opentelemetry.io/docs/specs/otel/entities/data-model/#identifying-attributes](https://opentelemetry.io/docs/specs/otel/entities/data-model/#identifying-attributes)
- [martin] Browser entity identity
  - identifying attributes
  - action item: create an issue
