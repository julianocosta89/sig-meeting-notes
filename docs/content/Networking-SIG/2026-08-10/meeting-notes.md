## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Giuseppe Ognibene (Coralogix)
- Stephen Lang (Grafana)
- Matthieu Noirbusson (Sensor Factory)
- [Marc Netterfield](mailto:marc.netterfield@grafana.com)(Grafana)

### Agenda
- [Antonio]
  - Project PR merged [https://github.com/open-telemetry/community/pull/3560](https://github.com/open-telemetry/community/pull/3560), congrats
    - [https://github.com/open-telemetry/opentelemetry-network](https://github.com/open-telemetry/opentelemetry-network)
      - Dead project. It may be replaced by OBI
    - Proposal
      - Adding semantic convention to both
        - [https://github.com/open-telemetry/semantic-conventions/blob/main/model/network](https://github.com/open-telemetry/semantic-conventions/blob/main/model/network) (keep core here)
        - New repo (similar to [https://github.com/open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai)) for more detailed network technologies (SNMP, …)
  - network.source.* / network.destination.* attribute proposal [https://github.com/open-telemetry/semantic-conventions/issues/3947](https://github.com/open-telemetry/semantic-conventions/issues/3947)
    - TODO
      - Needs to clarify if we want to use the network namespaces here or the source/destination namespaces [https://github.com/open-telemetry/semantic-conventions/issues/1721](https://github.com/open-telemetry/semantic-conventions/issues/1721)
        - And if the network group should own the source/destination group.
- [Stephen] Feedback on uint64 from: spec/OTLP/OTAP/SDKs/Prometheus
  - Can we use float64?
    - [Matthieu] float64 is exact only to 2^53, Counter64 goes to 2^64. Interface byte counters pass 2^53 within weeks, and rounded readings make deltas and rates wrong.
- [Matthieu] Where would network entities live in the repo split — core, or the detailed repo?
  - If an entity describes something universal usable will go  [https://github.com/open-telemetry/semantic-conventions/blob/main/model/network](https://github.com/open-telemetry/semantic-conventions/blob/main/model/network)  otherwise new repo.
    - Example
      - Network interface entity -> core.
      - New repo
        - Vendor specific
        - Physical network world
- Sven
  - OTel group member
  - Create project board
  - Sync with Rob on uint64 — open issue in spec that describes the need and use cases for this
- Giuseppe
  - [https://github.com/open-telemetry/opentelemetry-network](https://github.com/open-telemetry/opentelemetry-network) will investigate if needs to be replaced by OBI
    - [https://cloud-native.slack.com/archives/C08P9L4FPKJ/p1773912225948929?thread_ts=1773892896.999059&cid=C08P9L4FPKJ](https://cloud-native.slack.com/archives/C08P9L4FPKJ/p1773912225948929?thread_ts=1773892896.999059&cid=C08P9L4FPKJ)
- Create a new repo  similar to [https://github.com/open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai)
