## Meeting Notes

### Attendees
- Josh Suereth
- [krajo Krajcsovits](mailto:gyorgy.krajcsovits@grafana.com)
- [Arve Knudsen](mailto:arve.knudsen@gmail.com)
- Dmitrii Anoshin

### Agenda
- [krajo] There is a long discussion about translation of OTLP to Prometheus and vice versa (PR [opentelemetry-specification/pull/4956](https://github.com/open-telemetry/opentelemetry-specification/pull/4956) and [design doc](https://docs.google.com/document/d/1jHfIOriXvBAFQ9PwRRuEqnmDH8nQ3U1cistdfE7XOIE/edit?tab=t.bnx0d8mtm00h#heading=h.tbeg4d307k67) ). The question that came up in my mind is the relationship between the identifying labels of Prometheus called job and instance and entities. In case when the OTel collector is used as a drop in replacement of Prometheus it seems reasonable to keep the existing job/instance labels as identifying. Conversely when OTel is converted to Prometheus we'd use job/instance as the identifying key to join metrics with target_info metric to access resource attributes. This is what we refer to as Prometheus->OTLP->Prometheus round trip.
  - We are likely going to store job/instance label in prometheus.job and prometheus.instance resource attributes. For the drop in replacement use case these are identifying.
  - Should we define the Prometheus entity to reflect this?
  - What happens when somebody uses a resource detector (that can actually figure out resource attributes for a scraped target) and defines entities from that ? I would think that something like a k8s.pod.uid would basically be as identifying as prometheus.job + prometheus.instance. Are we ok with the redundancy ? (Feels like this is the same kind of question as the physical vs logical identity we mentioned last time when talking about [service.name](http://service.name), [service.instance.id](http://service.instance.id) vs entity detectors resulting in a physical id.)
  - Can the OTLP to Prometheus converter ignore other identifying attributes as defined by entities when prometheus.job and prometheus.instance are present (and possibly some option is enabled) ?
  - [Dmitrii] Ideally Prometheus should always propagate identifying resource attributes as defined by entities (typically `service` / `service.instance`) - so we can join between push/pull instrumentation. We can have several entities in one resource. The different entities can represent logical, infrastructure identities as an example.
  - Example Entity Relationships:
    - Logical
      - Service Namespace -> Service -> Service Instance
    - K8s
      - k8s.namespace -> k8s.pod -> k8s.container
    - Host
      - host -> process
    - Prometheus
      - job -> instance (krajo: people use relabel rules to add namespace/clusters/etc into these to make them globally unique as the default doesn't work all the time)
  - [Arve] As to Dmitrii’s point about whether e.g. entity metadata can be sufficiently represented in target_info time series or something else - Krajo and I are envisioning to losslessly represent OTel metadata in the new Prometheus native metadata model.
- [Josh] I don’t care what you use as identifying attributes, so long as I can easily correlate with other signals. We are learning that more than one identity is typically reasonable. I’m starting to think that resources have more than one viable identity. We should provide a scheme for unambiguous identity per resource. We are improving the situation with entities, where less attributes are needed for resource identity; however, the next SIG decision should be a way to figure out different subsets of uniquely identifying attributes per resource, and pick one of them (e.g. local ID or k8s).
- [suereth] SDK Prototype and next steps.
