## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Marc Netterfield (Grafana)
- Stephen Lang (Grafana)
- Giuseppe Ognibene (Coralogix)
- Mario Macias (Grafana)
- Matthieu Noirbusson (Sensor Factory)
- Rob Cowart (ElastiFlow)
- Sven Cowart (ElastiFlow)

### Agenda
- [Antonio]
  - Network SIG team [https://github.com/open-telemetry/community/issues/3689](https://github.com/open-telemetry/community/issues/3689)
    - [https://github.com/orgs/open-telemetry/teams/semconv-network-approvers](https://github.com/orgs/open-telemetry/teams/semconv-network-approvers)
  - Review [https://github.com/open-telemetry/semantic-conventions/pull/4045](https://github.com/open-telemetry/semantic-conventions/pull/4045/changes)
    - [Open questions (draft — for SIG discussion)](#open-questions-draft--for-sig-discussion)
  - Sven any update on the IP address type. Group of attributes in the semantic convention group?
    - Related issues/PRs:
      - [https://github.com/open-telemetry/semantic-conventions/issues/1264](https://github.com/open-telemetry/semantic-conventions/issues/1264)
      - [https://github.com/open-telemetry/weaver/issues/892](https://github.com/open-telemetry/weaver/issues/892)
  - Reviewed interface proposal
    - [https://github.com/elastiflow/otel-network/blob/interface/interface.md](https://github.com/elastiflow/otel-network/blob/interface/interface.md)
      - Attributes
        - Why using “;” in the majority of the examples?
        - “network.interface.bandwidth” cannot be an attribute, it has to be a metric.
        - “network.interface.promiscuous_mode”  boolean true/false?
          - Giuseppe proposed “off”, “on”
      - Metrics
        - “network.interface.bytes” can we use “network.io”
        - “network.interface.broadcast” , “network.interface.unicast” , “network.interface.multicast” “network.interface.discards”, “network.interface.errors”,... -> can we use “**network.packets”**
          - And have an attribute for unicast, multicast and broadcast?
          - For error, discarded and “protocol_unknown” we can use the “error.type`
        - “Network.interface.output_queue” -> “**network.interface.queue.packages**”
  - From the last meeting “network.peer.bgp.*” / “network.bgp_peer.*”
    - I consider we should use “bgp_peer” bgp peer is a specific concept not something separated.
- []
- ROB - issue to explain need for 64-bit counters
- ROB - examples of attributes of units bytes
- ROB - move issues from ElastiFlow repo to semconv
