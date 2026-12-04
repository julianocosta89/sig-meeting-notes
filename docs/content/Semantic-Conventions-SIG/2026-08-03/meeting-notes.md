## Meeting Notes

### Attendees
- Sven Cowart
- Trask Stalnaker (Microsoft)
- Armin Ruech (Dynatrace)
- Ruediger Schulze (IBM)
- Diana Todea (VictoriaMetrics)
- Josh Suereth
- Christophe Kamphaus
- Daniel Dyla (Dynatrace)
- Liudmila Molkova (Google)
- Joe Josue
- Rob Cowart (ElastiFlow)

### Agenda
- timebox 7 min) Project Status + Triage + Blockers
  - Stability Blockers
  - PR Triage Board: [https://github.com/orgs/open-telemetry/proje](https://github.com/orgs/open-telemetry/projects/67/views/1)
  - [cts/67/views/1](https://github.com/orgs/open-telemetry/projects/67/views/1)
  - Issue Triage Board: [https://github.com/orgs/open-telemetry/projects/131/views/1](https://github.com/orgs/open-telemetry/projects/131/views/1)
- Establish Valkey OSS Otel semconv
  - Slack link: [https://cloud-native.slack.com/archives/C041APFBYQP/p1785243640552579](https://cloud-native.slack.com/archives/C041APFBYQP/p1785243640552579)
  - Proposed by: Martin Black (AWS)
  - Prior discussions and work
    - [https://github.com/open-telemetry/community/issues/1678](https://github.com/open-telemetry/community/issues/1678)
    - Oracle may be interested: [https://github.com/open-telemetry/semantic-conventions/pull/3901](https://github.com/open-telemetry/semantic-conventions/pull/3901)
    - Collector has several receivers to capture server-side telemetry
      - #otel-collector-contrib Slack
    - How to handle resources and entities
    - Federated semantic conventions, e.g. semantic-conventions-gena
    - Ideally would establish base common layer in semantic-conventions repo, and vendors would have their own Federated semantic conventions for their vendor-specific extensions
- Liudmila: span type OTEP [https://github.com/open-telemetry/opentelemetry-specification/pull/5233](https://github.com/open-telemetry/opentelemetry-specification/pull/5233)
  - Single identity vs multiple
- Liudmila: server | client | source | destination groups to v2 - [https://github.com/open-telemetry/semantic-conventions/pull/3935](https://github.com/open-telemetry/semantic-conventions/pull/3935)
- Sven: Network SIG workflow and project management
- Ruediger: Update on Mainframe SemConv
  - Agreed to start virtualization namespace in semantic-virtualization-mainframe repo
- Diana: question on creating a subgroup of semantic conventions (Green Software Foundation + OTel), GitHub [repo](https://github.com/Green-Software-Foundation/sci-otel)
- [Liudmila] We're due for release
