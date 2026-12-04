## Meeting Notes

### Attendees
- [Juliano Costa](mailto:juliano.costa@datadoghq.com)(Datadog)
- Pierre Tessier (Resolve AI)
- Gerard Vanloo (IBM Research)
- Dónal O’Sullivan (Elastic)
- Jonathan Munz (Embrace)
- Shenoy Pratik (OpenSearch)
- ￼Anirudha Jadhav

### Agenda
- [https://github.com/open-telemetry/opentelemetry-demo/issues/3290](https://github.com/open-telemetry/opentelemetry-demo/issues/3290)
- [Dónal] Support podman: [https://github.com/open-telemetry/opentelemetry-demo/issues/3274](https://github.com/open-telemetry/opentelemetry-demo/issues/3274)
- [Jonathan Munz] PR up for RN app bump, verification still in progress: [https://github.com/open-telemetry/opentelemetry-demo/pull/3296](https://github.com/open-telemetry/opentelemetry-demo/pull/3296)
- [Jonathan Munz] had issues getting start-minimal up:
  - small typo: [https://github.com/open-telemetry/opentelemetry-demo/pull/3296#discussion_r3124393125](https://github.com/open-telemetry/opentelemetry-demo/pull/3296#discussion_r3124393125)
  - after fixing ^ the containers for opensearch + shipping were coming up unhealthy, had to comment them out
- Pierre will create a draft PR for CI testing framework and work with Shenoy to develop it for traces, logs, and metrics
- Need to work on finding a solid OSS solution for profiling  backend, as that support is growing in Otel
- Raised the issue for OpenSearch errors on the Collector
  - [https://github.com/open-telemetry/opentelemetry-demo/issues/3297](https://github.com/open-telemetry/opentelemetry-demo/issues/3297)
