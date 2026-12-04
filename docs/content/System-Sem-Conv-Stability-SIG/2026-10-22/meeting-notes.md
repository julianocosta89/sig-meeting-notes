## Meeting Notes

### Attendees
- Christos Markou (Elastic)
- Dónal O’Sullivan (Elastic)
- Pablo Baeyens (Datadog)
- Alex Boten (Grafana Labs)
- Serena Kei (Grafana)
- Igor Peschnskii (Datadog)
- Braydon Kains (Google) (late)

### Agenda
- [Dónal] hostmetrics v1 by KubeCon Europe 2027
  - We can probably start on: [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/44552](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/44552)
    - Hostmetrics uses the filter package via mdatagen, this needs to be stable.
      - It was meant to be used in more places but it is not.
      - Related issues:
        - [https://github.com/open-telemetry/opentelemetry-collector/issues/11153](https://github.com/open-telemetry/opentelemetry-collector/issues/11153)
        - [https://github.com/open-telemetry/opentelemetry-collector/issues/10349](https://github.com/open-telemetry/opentelemetry-collector/issues/10349)
        - [https://github.com/open-telemetry/opentelemetry-collector/issues/15652](https://github.com/open-telemetry/opentelemetry-collector/issues/15652)
    - Not blocked by deprecating processes scraper
