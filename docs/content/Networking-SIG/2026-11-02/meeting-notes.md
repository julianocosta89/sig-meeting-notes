## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Sven Cowart (ElastiFlow)
- Rob Cowart (ElastiFlow)
- Braydon Kains (Google)
- Matthieu Noirbusson (Sensor Factory)

### Agenda
- [Antonio]
  - Kubecon
    - SIG Meeting in person[KubeCon NA 2026 OTel Pavilion + SIG Meeting Schedule](https://docs.google.com/document/d/1D0tGy0Ylw1m6eTGrmJviYiLIngJQ7ekxpAMXSX_urag/edit?tab=t.0#heading=h.ws0cs3bv3qj)
      - Goals
        - Snmp  receiver roadmap
        - Entities relationship (Rob proposal)
        - Interface semantic convention
        - BGP
        - Flows
      - ![][image1]
        - We decided 12:00-12:50
    - Cancel next monday meeting
  - PR
    - Resume
      - [https://github.com/open-telemetry/semantic-conventions/pull/3900](https://github.com/open-telemetry/semantic-conventions/pull/3900)
        - Opt-In
        - The metric dns.lookup.duration
          - Propose dns.answer.duration
          - Metric is Opt-In
        - DNS [https://opentelemetry.io/docs/specs/semconv/dns/dns-metrics/](https://opentelemetry.io/docs/specs/semconv/dns/dns-metrics/)
    - Snmp  receiver trap logs otel collector contrib
      - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/51917](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/51917)
      - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/51935](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/51935)
  - [https://github.com/elastiflow/otel-network/blob/interface/interface.md](https://github.com/elastiflow/otel-network/blob/interface/interface.md)
    - [network.interface.io](http://network.interface.io)
- Braydon
  - Naming practice [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/non-normative/groups/system/design-philosophy.md#two-class-design-strategy](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/non-normative/groups/system/design-philosophy.md#two-class-design-strategy)
    - Metrics by default/general/core/common by all the OS platform
    - Specialist metrics for only a OS platform
- Rob
  - Entity
    - Topology discovery. As part of the relationship in the entity SIG group
      - Examples
        - Interfaces connected each other
        - Switch with a link aggregation with several interfaces
    - Entity resolution
