## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Sven Cowart (ElastiFlow / Sigi)
- Giuseppe Ognibene (Coralogix)
- Ewan Smart (Cisco IT)
- Josh Halley (Cisco)

### Agenda
- [Antonio]
  - IF-MIB github issue [https://github.com/open-telemetry/semantic-conventions/issues/4367](https://github.com/open-telemetry/semantic-conventions/issues/4367)
    - Network interface attributes [https://github.com/open-telemetry/semantic-conventions/pull/4369](https://github.com/open-telemetry/semantic-conventions/pull/4369)
      - Network metrics [https://github.com/open-telemetry/semantic-conventions/pull/4371](https://github.com/open-telemetry/semantic-conventions/pull/4371)
    - What do we do with [`hw.network.*`](https://opentelemetry.io/docs/specs/semconv/hardware/network/) or [`system.network.*`](https://opentelemetry.io/docs/specs/semconv/system/system-metrics/#network-metrics) should we deprecated and have a new one namespace `network.*`
  - PR to review
    - Network.transport [https://github.com/open-telemetry/semantic-conventions/pull/4122](https://github.com/open-telemetry/semantic-conventions/pull/4122)
    - Geoname ID [https://github.com/open-telemetry/semantic-conventions/pull/4325](https://github.com/open-telemetry/semantic-conventions/pull/4325)
    - Hostname [https://github.com/open-telemetry/semantic-conventions/pull/4335](https://github.com/open-telemetry/semantic-conventions/pull/4335)
  - [Snmp receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/snmpreceiver)
    - Logs signal - Trap notification is supported now
      - Inform
      - MIBs names traps logs
  - Follow up [https://github.com/open-telemetry/semantic-conventions/issues/4385](https://github.com/open-telemetry/semantic-conventions/issues/4385)  TAS TAR kubernetes
- [Josh]
  - Asking for Oracle Cloud units
    - Build 7 routing topology
    - Traffic simulations
    - Emit telemetry with SNMP/gNMI
- Sven
  - Snmpo receiver
    - Profiles to map OID to standard telemetry data
    - Auto discovery of devices
- Braydon
  - System wants to move all the hostreceiver metric /attributes to rc.
- Create a draft of the entity model (to see how things correlate)
- snmp receiver board
- Follow up entities sig meeting
