## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Serena Kei (Grafana)
- Matthieu Noirbusson (Sensor Factory)
- Braydon Kains (Google)
- Marc Netterfield (Grafana)

### Agenda
- [Antonio]
  - PR
    - MAC [https://github.com/open-telemetry/semantic-conventions/pull/4146](https://github.com/open-telemetry/semantic-conventions/pull/4146)
    - Ready to be merged
      - ASN attribute [https://github.com/open-telemetry/semantic-conventions/pull/4115](https://github.com/open-telemetry/semantic-conventions/pull/4115)
      - CIDR [https://github.com/open-telemetry/semantic-conventions/pull/4144](https://github.com/open-telemetry/semantic-conventions/pull/4144)
  - Collector contrib - snmp/receiver
    - Sven and Antonio are now code owners
    - We should start investigating current status and plan roadmap
    - Existing issues
      - [#32358](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/32358) Snmp log traps
        - PRs
          - [#51917: SNMP notification logs](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/51917).
          - [#51935: Polling and trap simulation guide](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/51935).
      - #[52047](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/52047) Enrich MIB files follow up ticket
      - [#52075](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/52075) Refactor poll config with “snmp_exporter”
  - Splunk is donating the `gnmi` network receiver too  [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50848](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50848)
    - It is interested to have it on our radar
    - 3 years ago low usage, more experimental nowadays
- [Stephen]
  - Support unsigned 64uint raw values - alternative is to mod 2^53 as in prometheus SNMP exporter (see [PR](https://github.com/prometheus/snmp_exporter/pull/351), [slack](https://cloud-native.slack.com/archives/C02AB15583A/p1791409275347489))
