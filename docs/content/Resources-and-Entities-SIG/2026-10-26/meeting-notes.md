## Meeting Notes

### Attendees
- Josh Suereth
- Arve Knudsen
- [krajo Krajcsovits](mailto:gyorgy.krajcsovits@grafana.com)
- Jake Dern
- Dmitrii Anoshin

### Agenda
- [krajo Krajcsovits](mailto:gyorgy.krajcsovits@grafana.com) FYI vertical aggregations such as [Grafana Adaptive Telemetry](https://grafana.com/products/cloud/adaptive-telemetry/) may drop some identifying attributes (like k8s.pod.uid) on ingest - implying that all attributes from the entity shall be dropped alongside it.
  - E.g. MAX(...) <- but dropping an entity.
- [krajo Krajcsovits](mailto:gyorgy.krajcsovits@grafana.com) FYI opened [https://github.com/open-telemetry/opentelemetry-specification/pull/5368](https://github.com/open-telemetry/opentelemetry-specification/pull/5368) based on discussion here and also at Prometheus WG to always have access to identifying attributes after OTLP to Prometheus conversion. We cannot easily make this a MUST for identifying attributes at the moment as that's a breaking change. We'll flip the default in Prometheus in the 4.0 release ([https://github.com/prometheus/prometheus/issues/20072](https://github.com/prometheus/prometheus/issues/20072)) .
- [krajo Krajcsovits](mailto:gyorgy.krajcsovits@grafana.com) FYI experimental basic entities support in Prometheus: [https://github.com/prometheus/prometheus/pull/20082](https://github.com/prometheus/prometheus/pull/20082) To use entities for deriving series identity, join key instead of service attributes.
  - How stable is the UUIDv5 algorithm ?
  - Arve: Should contained entity types, in addition to non-descriptive attributes, be part of resource identity? See [discussion](https://github.com/prometheus/prometheus/pull/20082#discussion_r4341725212) on the Prometheus PR.
    - Josh: It depends on whether you’re going to let people sort on entities.
    - I don’t think we need that (because the keys are going to be unique), but I’m going to check with Dmitrii.
    - Dmitrii: There is one edge case, but I don’t think we agreed on that.
    - [Arve] There is [one issue](https://github.com/orgs/open-telemetry/projects/85?pane=issue&itemId=57053320) opened by Tigran raising whether type should be part of entity identity. The answer was: Yes.
      - [Josh] Based on that we should probably include entity types. Yes, do it.
      - AI(josh):  Add this specifically to the specification so it's clear.
- [dmitry] Revamping identity scope [https://github.com/open-telemetry/opentelemetry-specification/pull/5361](https://github.com/open-telemetry/opentelemetry-specification/pull/5361)
  - AI(everyone): review
  - AI(dmitry): Add more examples (e.g. container -> VM -> Supervisor -> Cluster
- [jake dern] Identifying entities through scope attributes
  - [https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/entities/4665-multiple-resource-in-sdk.md](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/entities/4665-multiple-resource-in-sdk.md)
