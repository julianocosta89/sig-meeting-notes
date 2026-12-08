## Meeting Notes

### Attendees
- Sven Cowart (ElastiFlow / Sigi)
- Antonio Jimenez (Cisco ThousandEyes)
- Rob Cowart (ElastiFlow/Sigi)
- Matthieu Noirbusson (Sensor Factory)
- Giuseppe Ognibene (Coralogix)
- Colin Wood (Grafana)
  - Network topology exporter

### Agenda
- [Sven]
  - [https://cloud-native.slack.com/archives/C02AB15583A/p1796620575226219?thread_ts=1796063359.106919&cid=C02AB15583A](https://cloud-native.slack.com/archives/C02AB15583A/p1796620575226219?thread_ts=1796063359.106919&cid=C02AB15583A)
    - Conclusion:
      - Network device is also a Host. So we should use the [host.id](http://host.id) to define them
      - We will need to use the resource detection/ or something else  to build that [host.id](http://host.id) for the network devices.
        - It will be a combination of IP, sysName , SerialNum …
    - Braydon to follow up with Ludmula/Josh about how to represent the host in the network interface entity .
  - `system.network.*` should go in the direction of `process` metrics, so I believe `system.metrics.*` would be deprecated — Braydon needs to confirm that he left the entities SIG with the same understanding.
    - Entity relationships would allow us to understand how `network.*` metrics relate back to a host/system, just like it’s planned for process metrics.
- [Antonio]
  - Oracle cloud approved activated
  - IF-MIB github issue [https://github.com/open-telemetry/semantic-conventions/issues/4367](https://github.com/open-telemetry/semantic-conventions/issues/4367)
    - Network interface attributes [https://github.com/open-telemetry/semantic-conventions/pull/4369](https://github.com/open-telemetry/semantic-conventions/pull/4369)
    - Network metrics [https://github.com/open-telemetry/semantic-conventions/pull/4371](https://github.com/open-telemetry/semantic-conventions/pull/4371)
  - PR to review
    - Network.transport [https://github.com/open-telemetry/semantic-conventions/pull/4122](https://github.com/open-telemetry/semantic-conventions/pull/4122)
    - host.name [https://github.com/open-telemetry/semantic-conventions/pull/4335](https://github.com/open-telemetry/semantic-conventions/pull/4335)
  - Follow up conversation about network flows in Application traces
    - [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1659#issuecomment-7293236853](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1659#issuecomment-7293236853)
  - Network interface entity follow up conversation
- [Giuseppe]
  - PTAL [https://github.com/open-telemetry/semantic-conventions/issues/3682](https://github.com/open-telemetry/semantic-conventions/issues/3682)
- Sven
  - Follow up with [https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/issues/1092)
  - Entities definitions
