## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Stephen Lang (Grafana)
- Mario Macias (Grafana)
- Giuseppe Ognibene (Coralogix)
- Matthieu Noirbusson (Sensor Factory)
- [Marc Netterfield](mailto:marc.netterfield@grafana.com)(Grafana)

### Agenda
- [Antonio]
  - [https://github.com/orgs/open-telemetry/teams](https://github.com/orgs/open-telemetry/teams) how can we add ourself into?
    - [network-approvers](https://github.com/orgs/open-telemetry/teams/network-approvers)
    - [network-maintainers](https://github.com/orgs/open-telemetry/teams/network-maintainers)
    - [Network-triagers](https://github.com/orgs/open-telemetry/teams/network-triagers)
  - Review [https://github.com/open-telemetry/semantic-conventions/pull/4045](https://github.com/open-telemetry/semantic-conventions/pull/4045/changes)
    - [Open questions (draft — for SIG discussion)](#open-questions-draft--for-sig-discussion)
  - I will be off next meeting ([Splunk .Conf](https://conf.splunk.com/))
  - Sven any update on the IP address type. Group of attributes in the semantic convention group?
  - Reviewed interface proposal
    - [https://github.com/elastiflow/otel-network/blob/interface/interface.md](https://github.com/elastiflow/otel-network/blob/interface/interface.md)
      - Attributes
        - Why using “;” in the majority of the examples?
        - “network.interface.bandwidth” cannot be an attribute, it has to be a metric.
        - “network.interface.promiscuous_mode”  boolean true/false?
          - Giuseppe proposed “off”, “on”
        - “network.interface.connector_present” can we instead list the connector used?
          - “network.interface.connector.type” with values like `rj45`, `lc`, `sc`, or `mpo`
          - May not be possible to access the connector type. So, we can keep it as it is proposed
      - Metrics
        - “Network.interface.bytes” can we use “network.io”
        - “network.interface.broadcast” , “network.interface.unicast” , “network.interface.multicast” “network.interface.discards” -> can we use “**network.packages”**
          - And have an attribute for unicast, multicast and broadcast?
          - For error, discarded and “protocol_unknown” we can use the “error.type`
        - “Network.interface.output_queue” -> “**network.queue.packages**”
  - From the last meeting “network.peer.bgp.*” / “network.bgp_peer.*”
- []
