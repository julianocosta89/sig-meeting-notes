## Meeting Notes

### Agenda
- [braydonk] Network Interface entity (System and Network semconv SIGs) - Related issue: [https://github.com/open-telemetry/semantic-conventions/issues/4367](https://github.com/open-telemetry/semantic-conventions/issues/4367)
  - We have `system.network.*` metrics that are against a `host` entity and have `network.interface.name` as a metric dimension. We want to capture more information about interfaces in more attributes, but these metrics don't make much sense against just a theoretical `network.interface` entity because we also need to know what `host` the interface is a part of. We may also sum across all interfaces to get totals for a `host`. So now we are lost about what to do with the entity and how to design these entities/metrics for a practical use case.
  - Prometheus cares if an identifying attribute moves from metric to resource
    - for now people will probably promote the moved attribute back to metric attribute for easy access
    - with entities support in Prometheus at least we'll still get unique metrics [https://github.com/prometheus/prometheus/pull/20082](https://github.com/prometheus/prometheus/pull/20082)
    - Prometheus today only looks at service.* attributes for resource uniqueness.
      - Prometheus considering adding an opt-in flag that enables considering all resource attributes as identifying -> generate a label with the hash of all attributes
  - Would make things awkward since we don't have aggregation support for entities in Resource
  - Network interface seems like a logical entity - just not uniquely identified.
- [jkorona] Entities configuration in mdatagen (postponed from last week)
  - [https://github.com/open-telemetry/opentelemetry-collector/issues/14284](https://github.com/open-telemetry/opentelemetry-collector/issues/14284)
  - What to do if entity is enabled, but identity attributes are disabled
    - Should we allow users?
    - From Entity Model - don't allow this
    - For collector - if you allow this - just remove the EntityRef
