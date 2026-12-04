## Meeting Notes

### Attendees
- Antoine Toulme (Splunk)
- Pablo Baeyens (Datadog)
- Evan Bradley (Dynatrace)
- Alex Boten (Grafana Labs)
- Sam DeHaan (Grafana Labs)
- Neil Fajardo (New Relic)
- Ansen Garvin (New Relic)
- Dylan Strohschein (Bindplane)
- [Yang Song](mailto:yang.song@datadoghq.com) (Datadog)
- Blake Rouse (Elastic)
- Matt Wear (Dash0)
- Dakota Paasman (Bindplane)
- Tiffany Hrabusa (Grafana Labs)
- Thomas Baldwin (Bloomberg)
- Mikiyas Bokan (Bloomberg)
- Rita Lopes (Gigapipe)
- Isha Bhardwaj ( Devtron)
- Emilia Ferreyra (New Relic)
- Vibhanshu Singh
- Curtis Robert (Splunk)
- [Stuart Buckingham](mailto:stuart.buckingham@astronomer.io) (Astronomer)

### Agenda
- [15 min] Go through high priority issues for [stability phase 1](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/44130) listed on the [**board**](https://github.com/orgs/open-telemetry/projects/178)
  - Inform  [Pablo]  New RFC for getting core distro to v1 by KubeCon Europe 2027: [https://github.com/open-telemetry/opentelemetry-collector/pull/16037](https://github.com/open-telemetry/opentelemetry-collector/pull/16037)
  - [Tyler] How component config handle Stable and Development signals at the same time? The API could be tagged 1.0 but expose config for Development signals. Does that public config have the same 1.0 guarantees as Stable signals?
    - Answer: [https://github.com/open-telemetry/opentelemetry-collector/blob/main/docs/component-stability.md#versioning](https://github.com/open-telemetry/opentelemetry-collector/blob/main/docs/component-stability.md#versioning)
    - “>once a component is marked as 1.x, signal-specific configuration options MUST NOT be removed or changed in a way that breaks our Go API compatibility promise, even if the signal is not stable.”
  - Inform  - PSA the [batching-migration](https://github.com/open-telemetry/opentelemetry-collector/blob/main/docs/rfcs/batching-migration.md) is moving ahead, we are near the end of Phase 1.
    - Pending [[exporterhelper,service/internal/graph] Warn about double batching by jmacd · Pull Request #15966 · open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector/pull/15966)
    - Pending [[exporterhelper] metrics name-prefix configurable (internal to core) by jmacd · Pull Request #15962 · open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector/pull/15962)
    - Merged mdatagen support [[mdatagen] opt-out exporter sending_queue defaults by jmacd · Pull Request #15964 · open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector/pull/15964)
    - Upcoming: blog post describing this
  - Decide  [Antoine] adding additional extension behaviors to confighttp and other stable config libraries
    - Offering an inversion of control where extensions decide which exporters they attach to.
- Discuss [alex] [https://github.com/open-telemetry/opentelemetry-collector/issues/16075](https://github.com/open-telemetry/opentelemetry-collector/issues/16075)
- Discuss [Rita] Component donation: gigapipe exporter — looking for one more code owner. [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/51557](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/51557)
- Inform [Emilia] Feature Request: Processor Config Validation and Dry-Run CLI (LLM- and CI-Friendly) [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/51681](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/51681)
- Action [Thomas / Mike] What are the next steps now that we have code owner approval and have addressed feedback? [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49025](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49025)
- Inform [Sam] - Support bundles in the collector (adding to zpages). Looking for any feedback or requirements folks might have, hoping to start implementing soon. There’s a wide variety of different implementations of similar tools from different vendors, hoping to make something useful to all.
  - [https://github.com/open-telemetry/opentelemetry-collector/issues/16017](https://github.com/open-telemetry/opentelemetry-collector/issues/16017)
