## Meeting Notes

### Attendees
- Christos Markou (Elastic)
- Dónal O’Sullivan (Elastic)
- [Igor Peschinskii](mailto:igor.peschinskii@datadoghq.com) (Datadog)
- Pablo Baeyens (Datadog) (joined late)

### Agenda
- [Dónal] Promoting system attr to RC, some semconv maintainer feedback, see [here](https://github.com/open-telemetry/semantic-conventions/pull/4055#discussion_r3942809602)
  - System.device, should this be a namespace like [system.device.id](http://system.device.id) or [system.device.name](http://system.device.name) or merged with [hw.id](http://hw.id)
    - Do not merge with hw, maybe we can namespace.
  - System.filesystem.state attr, can we rename or add a metric for availability like k8s?
  - Cpu.logical_number, add core to the description?
    - Make this more explicit
  - Clarification between CPU related namespaces?
    - [https://github.com/open-telemetry/semantic-conventions/issues/3659](https://github.com/open-telemetry/semantic-conventions/issues/3659)
  - Align hw.cpu.* metrics with system.cpu.* metrics?
    - [https://github.com/open-telemetry/semantic-conventions/issues/2991](https://github.com/open-telemetry/semantic-conventions/issues/2991)
- [Roger] cpu ticks in host_metrics: [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/47972](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/47972)
