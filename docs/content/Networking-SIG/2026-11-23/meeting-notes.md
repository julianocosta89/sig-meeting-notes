## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Giuseppe Ognibene (Coralogix)
- Rob Cowart (ElastiFlow/Sigi)
- Matthieu Noirbusson (Sensor Factory)

### Agenda
- [Giuseppe] [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092) and [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1091](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1091) can be added to the 2026 obi goals?
  - Answer:
    - [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092) can be done in 2026
    - [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1091](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1091)
      - Moving to 2027 for the flow semantic convention
- [Sven]
  - Working Entity
    - Entity relationship
      - [https://github.com/open-telemetry/opentelemetry-specification/blob/616bb3a89de6f860269655edb758e1f329067c8e/specification/entities/entity-events.md#standard-relationship-types](https://github.com/open-telemetry/opentelemetry-specification/blob/616bb3a89de6f860269655edb758e1f329067c8e/specification/entities/entity-events.md#standard-relationship-types)
  - Working  flow semantic convention
- [Antonio]
  - IF-MIB github issue [https://github.com/open-telemetry/semantic-conventions/issues/4367](https://github.com/open-telemetry/semantic-conventions/issues/4367)
    - Network interface attributes [https://github.com/open-telemetry/semantic-conventions/pull/4369](https://github.com/open-telemetry/semantic-conventions/pull/4369)
    - Network metrics
      - [https://github.com/open-telemetry/semantic-conventions/pull/4371](https://github.com/open-telemetry/semantic-conventions/pull/4371)
    - What do we do with [`hw.network.*`](https://opentelemetry.io/docs/specs/semconv/hardware/network/) or [`system.network.*`](https://opentelemetry.io/docs/specs/semconv/system/system-metrics/#network-metrics) should we deprecated and have a new one namespace `network.*`
  - PR to review
    - Network.transport [https://github.com/open-telemetry/semantic-conventions/pull/4122](https://github.com/open-telemetry/semantic-conventions/pull/4122)
    - Geoname ID [https://github.com/open-telemetry/semantic-conventions/pull/4325](https://github.com/open-telemetry/semantic-conventions/pull/4325)
    - Hostname [https://github.com/open-telemetry/semantic-conventions/pull/4335](https://github.com/open-telemetry/semantic-conventions/pull/4335)
  - snmp receiver
    - Logs signal - Trap notification is supported now
  - Josh Halley working on getting Oracle credits sorted, that way we can stand up a static network reference environment for metric generation.
    - [https://www.cncf.io/blog/2024/02/02/oracle-oci-credits-are-now-available-to-cncf-projects-here-is-what-you-need-to-know/](https://www.cncf.io/blog/2024/02/02/oracle-oci-credits-are-now-available-to-cncf-projects-here-is-what-you-need-to-know/)
    - We need "List of users by email that need OCI access”
      - [antonjim@cisco.com](mailto:antonjim@cisco.com)
      - [sven@sigi.io](mailto:sven@sigi.io)
      - [rob@sigi.io](mailto:rob@sigi.io)
      - [matthieu.noirbusson@sensorfactory.fr](mailto:matthieu.noirbusson@sensorfactory.fr)
      - [giuseppe.ognibene@coralogix.com](mailto:giuseppe.ognibene@coralogix.com)
      - [aleccham@cisco.com](mailto:aleccham@cisco.com)
      - [marc.netterfield@grafana.com](mailto:marc.netterfield@grafana.com)
      - braydonk@google.com
