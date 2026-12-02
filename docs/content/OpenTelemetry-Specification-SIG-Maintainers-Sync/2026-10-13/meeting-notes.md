## Meeting Notes

### Attendees
- Joshua MacDonald (Microsoft)
- Alex Boten (Grafana Labs)
- David Ashpole (Google)
- Reiley Yang (Microsoft)
- Tyler Helmuth (Grafana Labs)
- [Jade Guiton](mailto:jade.guiton@datadoghq.com) (Datadog)
- Trask Stalnaker (Microsoft)
- Jack Berg (Grafana Labs)
- Pablo Baeyens (Datadog)
- Josh Suereth (Google)
- [Daniel Dyla](mailto:dyladan@gmail.com)
- Liudmila Molkova (Google)
- Israel Blancas (Coralogix)
- Robert Pająk (Splunk)
- Armin Ruech (Dynatrace)
- Tyler Yahn (Splunk)
- Jason  (Splunk)
- Ted Young (Grafana Labs)

### Agenda
- [Pablo/Alex, 15 min] Collector v1
  - [https://docs.google.com/presentation/d/1Iqu7JUOk2Bme4T1ZgXisdI4RxYgDHRPx86CYcYiauNo/edit?usp=sharing](https://docs.google.com/presentation/d/1Iqu7JUOk2Bme4T1ZgXisdI4RxYgDHRPx86CYcYiauNo/edit?usp=sharing)
    - v1 RFC: [https://github.com/open-telemetry/opentelemetry-collector/pull/16037](https://github.com/open-telemetry/opentelemetry-collector/pull/16037)
- [Josh, 10 min] Batching in Collector v1
  - [Batching in the OpenTelemetry Collector: batchprocessor deprecation blog post by jmacd · Pull Request #12073 · open-telemetry/opentelemetry.io](https://github.com/open-telemetry/opentelemetry.io/pull/12073)
- [Jade, 10 min] Disabling default resource attributes in Collector declarative config
  - [https://github.com/open-telemetry/opentelemetry-collector/issues/16067](https://github.com/open-telemetry/opentelemetry-collector/issues/16067)
  - TODO: open an issue in the configuration repo to clarify this, thanks!
- [Ted, 5 min] SBOM format for package management
  - [https://github.com/open-telemetry/opentelemetry-specification/issues/5353](https://github.com/open-telemetry/opentelemetry-specification/issues/5353)
  - [Reiley] if this is about SBOM, OpenTelemetry .NET is doing this [https://github.com/open-telemetry/opentelemetry-dotnet/blob/807e526fa12f53214938d47fec56e2a3b7559766/.github/workflows/publish-packages-1.0.yml#L125-L126](https://github.com/open-telemetry/opentelemetry-dotnet/blob/807e526fa12f53214938d47fec56e2a3b7559766/.github/workflows/publish-packages-1.0.yml#L125-L126)
  - [Reiley] check these out [Issues · open-telemetry/sig-security](https://github.com/open-telemetry/sig-security/issues?q=is%3Aissue+state%3Aopen+SBOM) and [https://github.com/open-telemetry/sig-security/pull/324](https://github.com/open-telemetry/sig-security/pull/324)
  - Collector, Java, .NET, JS (likely others) are distributing SBOM already
- [jack, 2 min] ICYMI - New TC members - Alex Boten & Robert Pajak
- [jack, 5 min] SIG heartbeats
  - What
    - Periodic updates from ALL SIGs (60 total: 18 spec + 28 impl + 14 cross cutting)
    - Short, 5 minute “lightning talk” format by default, can go longer if needed
    - Prompt
      - What are the 3 most important things for your SIG?
      - What do you need from the community? GC? TC?
      - What’s a thing your SIG does that no other ones do? (Do you introduce everyone at the beginning of the call? Is there automation that’s been particularly helpful?)
    - And we’ll learn / adjust as we go along.
  - Why
    - Promote notion of the spec call as the OTel town square
    - Keep community in the loop of current activities of SIGs
    - Recognize recurring challenges
