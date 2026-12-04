## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Giuseppe Ognibene (Coralogix)
- Sven Cowart (ElastiFlow)
- Marc Netterfield (Grafana)

### Agenda
- [Antonio]
  - Any update
    - [https://github.com/open-telemetry/semantic-conventions/pull/4045](https://github.com/open-telemetry/semantic-conventions/pull/4045/changes)
    - DSN [question.name](http://question.name) [https://github.com/open-telemetry/semantic-conventions/issues/3899](https://github.com/open-telemetry/semantic-conventions/issues/3899)
      - [https://github.com/open-telemetry/semantic-conventions/pull/3900](https://github.com/open-telemetry/semantic-conventions/pull/3900)
  - PR
    - ASN [https://github.com/open-telemetry/semantic-conventions/pull/4115](https://github.com/open-telemetry/semantic-conventions/pull/4115)
    - CIDR [https://github.com/open-telemetry/semantic-conventions/pull/4144](https://github.com/open-telemetry/semantic-conventions/pull/4144)
    - MAC [https://github.com/open-telemetry/semantic-conventions/pull/4146](https://github.com/open-telemetry/semantic-conventions/pull/4146)
  - Merge process
    - Main owners first approve
    - Maintainer review, approve and merge
  - We may want to re-take the conversation about bgp/snmp
- [Sven]
  - Common address struct/attributes
    - Use case
      - Client/server
      - source/destination
      - network.peer/network.local
    - Problem
      - We need to keep in sync common attributes
- Kubecon
  - ElasticFlow will be there
  - Braydon/Sven/Antonio will be there.
  - Maintainer summit Sunday
  - Try to schedule network group SIG meeting in person
- After [https://github.com/open-telemetry/semantic-conventions/pull/4045/](https://github.com/open-telemetry/semantic-conventions/pull/4045/) get merged, we will need to documentation common attribute should be keep in sync for
  - Client/server
  - source/destination
  - network.peer/network.local
- Create a Github issue and assign to Rob for the network interface link it to [https://github.com/elastiflow/otel-network/blob/interface/interface.md](https://github.com/elastiflow/otel-network/blob/interface/interface.md)
