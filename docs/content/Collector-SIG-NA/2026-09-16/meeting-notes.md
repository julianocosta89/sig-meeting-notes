## Meeting Notes

### Attendees
- [Andrzej Stencel](mailto:andrzej.stencel@elastic.co) (Elastic)
- Israel Blancas (Coralogix)
- [Yang Song](mailto:yang.song@datadoghq.com) (Datadog)
- Tyler Helmuth (Grafana Labs)
- Ansen Garvin (New Relic)
- Pablo Baeyens (Datadog)
- Blake Rouse (Elastic)
- Kristof Bauer (New Relic)
- Matt Wear (Dash0)
- Dakota Paasman (Bindplane)
- David Ashpole (Google)
- Alex Boten (Grafana Labs)
- Evan Bradley (Dynatrace)
- Isha Bhardwaj ( Devtron)
- Braydon Kains (Google)
- Kalaivani Patel (Google)

### Agenda
- [15 min] Go through high priority issues for [stability phase 1](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/44130) listed on the [**board**](https://github.com/orgs/open-telemetry/projects/178)
  - Inform - [Tyler] [OTTL graduation](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/51068) is looking for adoption evidence. If you’d like to share your use please comment on the issue, or ping me, one of the OTTL maintainers, or Dmitry
- Inform - [Dashpole] OpenTelemetry [Telemetry Policies](https://github.com/open-telemetry/opentelemetry-specification/blob/main/oteps/4738-telemetry-policy.md) are coming to the collector! TL;DR they are dynamic, implementation-agnostic pieces of intent/config. Starting with a **telemetry_policy** processor, and a **file_telemetry_policy** extension. All are welcome to help out.
  - [open-telemetry/opentelemetry-collector-contrib#50965](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/50965)
  - [https://github.com/orgs/open-telemetry/projects/206/views/1](https://github.com/orgs/open-telemetry/projects/206/views/1)
- [Dakota] Google PubSub receiver fix in need of review: [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50638](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/50638)
- [Blake] [[pkg/exporterhelper] Keep the in-flight requests in the persistent queue when they fail during the shutdown](https://github.com/open-telemetry/opentelemetry-collector/pull/15680)
- [alex] is migrating to use the available vanity url for collector contrib worth doing? [https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/21469](https://github.com/open-telemetry/opentelemetry-collector-contrib/issues/21469)
  - K8s feature request to support aliases [https://github.com/kubernetes/kubernetes/issues/127966#issuecomment-2404126185](https://github.com/kubernetes/kubernetes/issues/127966#issuecomment-2404126185)
  - [https://github.com/golang/go/issues/70443](https://github.com/golang/go/issues/70443)
