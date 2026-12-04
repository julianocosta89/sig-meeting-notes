## Meeting Notes

### Attendees
- Jay DeLuca (Grafana Labs)
- Lewis (Datadog)
- Liudmila Molkova (Google)
- [Daniel Dyla](mailto:dyladan@gmail.com)
- Shawn Alpay (Linux Foundation)

### Agenda
- OTEL_SEMCONV_EXCEPTION_SIGNAL_OPT_IN
  - Can we scope it down to one-time startup message
  - Spec language:
    - E.g. distro SHOULD emit warn at start time if ....
    - May do it declarative config part
- [Liudmila] Next round of v2 transition:
  - Add roles to entities that didn't have them
  - Remove [aws.log](https://github.com/open-telemetry/semantic-conventions/pull/4171) and split [aws.ecs](https://github.com/open-telemetry/semantic-conventions/pull/4170) entities
  - Can we not open can of worms and avoid contention
    - Mark all as descriptive and special-case somehow
- [Lewis] Azure App Service instance [semantics across multiple cloud services](https://github.com/open-telemetry/semantic-conventions/issues/4159)
  - Collector receiver receives metrics
  - How to match to metadata that's not on metrics
    - Two different sources about instance information
    - We need to pick one as service.instance.id
    - And record the other in some other way
      - azure.*instance.name (similar to gcp) | id (maybe too formal) | machine name (what azure calls it)
- [Jay] Conformance repo
  - Inform: [first report update automation ran](https://github.com/open-telemetry/semantic-conventions-conformance/pull/267)
    - Will simplify PR description
  - Next report updates
    - Artifact identification where possible
    - Context about the env variable?
- [Shawn] FOCUS partnership with OTel and schema creation process/guidance
  - https://focus.finops.org/
  - https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec
  - Cost and usage data
    - Not cpu / memory utilization
  - What is process
    - Which repo
      - Suggestion: do it in FOCUS organization
      - Similar to [https://github.com/open-telemetry/semantic-conventions-client-side](https://github.com/open-telemetry/semantic-conventions-client-side)
      - [https://github.com/open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai)
    - Next steps
      - Try federation out
        - Discoverability?
      - Continue the discussion next week
- [Liudmila] Release time
