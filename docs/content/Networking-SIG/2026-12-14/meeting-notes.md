## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Giuseppe Ognibene (Coralogix)
- Matthieu Noirbusson (Sensor Factory)

### Agenda
- Any update on follow up
  - Braydon
    - Braydon to follow up with Ludmula/Josh about how to represent the host in the network interface entity .
    - `system.network.*` should go in the direction of `process` metrics, so I believe `system.metrics.*` would be deprecated — Braydon needs to confirm that he left the entities SIG with the same understanding.
      - Decision by now, not into release candidate.
  - Sven
    - Follow up with [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092)
    - Entities definitions
- Braydon - Matthieue conversation about host.id [https://cloud-native.slack.com/archives/C02AB15583A/p1796715232126219](https://cloud-native.slack.com/archives/C02AB15583A/p1796715232126219)
  - TODO Braydon start a thread
    - Process entity does ont have it neither.
    - In a follow up we can add the host ID to both process/Net Interface
    - Proposal for the short term
    - Separate topic adding the [host.id](http://host.id) representation for network devices
      - Doc issue
        - It should be represented separate in the network page.
- [Antonio]
  - IF-MIB github issue [https://github.com/open-telemetry/semantic-conventions/issues/4367](https://github.com/open-telemetry/semantic-conventions/issues/4367)
    - Network interface attributes [https://github.com/open-telemetry/semantic-conventions/pull/4369](https://github.com/open-telemetry/semantic-conventions/pull/4369)
    - Network metrics [https://github.com/open-telemetry/semantic-conventions/pull/4371](https://github.com/open-telemetry/semantic-conventions/pull/4371)
  - PR to review
    - host.name [https://github.com/open-telemetry/semantic-conventions/pull/4335](https://github.com/open-telemetry/semantic-conventions/pull/4335)
    - DNS [https://github.com/open-telemetry/semantic-conventions/pull/3900](https://github.com/open-telemetry/semantic-conventions/pull/3900)
  - Follow up conversation about network flows in Application traces
    - [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1659#issuecomment-7293236853](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1659#issuecomment-7293236853)
  - Oracle cloud
    - Josh Halley is proposing some topologies
      - routers/switches
      - SNMP/gNMI
      - Multi-vendor
- Braydon
  - [https://github.com/open-telemetry/semantic-conventions/issues/4385](https://github.com/open-telemetry/semantic-conventions/issues/4385)
    - Agree about that but we dont need to create a new namespace for client.geo.* / server.geo.*...
- Done
  - Network.transport [https://github.com/open-telemetry/semantic-conventions/pull/4122](https://github.com/open-telemetry/semantic-conventions/pull/4122)
  - Geoname ID [https://github.com/open-telemetry/semantic-conventions/pull/4325](https://github.com/open-telemetry/semantic-conventions/pull/4325)
