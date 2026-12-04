## Meeting Notes

### Attendees
- Hanson Ho (Embrace)
- Juan Vega (New Relic)
- Francisco Prieto (Canary)

### Agenda
- [Hanson] Finalizes questions for JetBrains/Kotlin folks
  - Project structure compliant to current KMP library standard?
  - Is API Kotli-idiomatic enough?
    - AI: Hanson - gather explicit link to API files for them to review
      - [Issue created](https://github.com/open-telemetry/opentelemetry-kotlin/issues/646)
    - Especially Attributes API
    - Trade offs between Kotlin and OTel idioms OK?
    - Are we following old patterns that are no longer recommended?
      - Especially multiplatform APIs (iOS and JS)
    - Kotlin performance improvements (visual inspection, don’t need hardcore profiling)
- Review outstanding PRs
  - [B3 PR from Juan](https://github.com/open-telemetry/opentelemetry-kotlin/pull/605) (dependency update needs to be reviewed and merged first)
    - AI: Hanson to look at
  - [Attribute: remove experimental](https://github.com/open-telemetry/opentelemetry-kotlin/pull/609)
- [Fran] Min version requirements for iOS/JS
  - Don’t have min requirement tests for iOS and JS
  - Fran is working on making them
