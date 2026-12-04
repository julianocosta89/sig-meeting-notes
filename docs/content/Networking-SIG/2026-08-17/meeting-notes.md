## Meeting Notes

### Attendees
- Antonio Jimenez (Cisco ThousandEyes)
- Sven Cowart (ElastiFlow)
- Stephen Lang (Grafana)
- Giuseppe Ognibene (Coralogix)
- Braydon Kains (Google)
- [Marc Netterfield](mailto:marc.netterfield@grafana.com)(Grafana)

### Agenda
- Project board is up: [https://github.com/orgs/open-telemetry/projects/202/views/1](https://github.com/orgs/open-telemetry/projects/202/views/1)
- [Antonio] source/destination / network.source.* / network.destination.* attribute proposal [https://github.com/open-telemetry/semantic-conventions/issues/3947](https://github.com/open-telemetry/semantic-conventions/issues/3947)
  - We agree that the way to go is using source/destination  namespaces
    - So, now in order to not conflict with `network.local.*/network.remote.*` we need to investigate if there is any reason of why using them instead of `source.*/destination.*`. I will investigate in the different instrumentation library
