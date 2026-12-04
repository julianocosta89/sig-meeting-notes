## Meeting Notes

### Attendees
- Jamie (Embrace)
- Hanson Ho (Embrace)
- Jason (Splunk)
- Francisco Prieto (Canary Technologies)

### Agenda
- Jamie: When should we close milestones and what should criteria be? E.g. Logging API: [https://github.com/open-telemetry/opentelemetry-kotlin/milestone/1](https://github.com/open-telemetry/opentelemetry-kotlin/milestone/1)
  - Close when all issues complete, *but* add a placeholder issue that marks an API surface as stable
  - We have the power to declare APIs stable after our own due diligence
  - Consider another issue that checks against spec-compliance-matrix before marking stable
  - Ask TC for review after above done
  - Leave around a month or so for feedback to come in after doing our internal work
- Jamie: Continuing on with API spec compliance + Tracing API milestones
- Jamie: The last release was March 11th. Should we release again this week?
  - Ship next week
- Hanson: [Blog post](https://opentelemetry.io/blog/2026/kotlin-multiplatform-opentelemetry/)!
  - As the project matures/stabilizes there are other otel channels for continuing promotion/engagement:
    - Slides from EU Maintainer summit: [https://docs.google.com/presentation/d/1h_bQL3Tzoom7vMQnVV1_TXoJ7p4OEyrQQXUubaExIsY/edit?slide=id.ged3401ed36_1_0#slide=id.ged3401ed36_1_0](https://docs.google.com/presentation/d/1h_bQL3Tzoom7vMQnVV1_TXoJ7p4OEyrQQXUubaExIsY/edit?slide=id.ged3401ed36_1_0#slide=id.ged3401ed36_1_0)
    - Engage the end-user sig ([repo](https://github.com/open-telemetry/sig-end-user), [doc](https://docs.google.com/document/d/1e-UNZA3Tuno9b53RQbe--whUcO0VIXF3P81oXsrBK6g/edit?tab=t.0))
      - Possible [youtube video](https://www.youtube.com/@otel-official/videos) (humans of otel or…)
      - [OTel me…](https://www.youtube.com/playlist?list=PLVYDBkQ1TdywIl9xKEo5_u7zlwY38dW43)
      - [OTel in practice…](https://www.youtube.com/playlist?list=PLVYDBkQ1TdyxKgdGE4ThYLkNRCuLLYy9x)
      - Ask them about other ideas for promotion/engagement
    - Henrik (is it observable): [https://isitobservable.io/](https://isitobservable.io/) could do a video/interview
    - Consider adding a kotlin microservice to the [otel-demo](https://github.com/open-telemetry/opentelemetry-demo)
    - I wonder if anybody from JetBrains might be interested in helping contribute…
      - …or at least to help spread awareness (it’s validation for KMP that this project exists perhaps)
