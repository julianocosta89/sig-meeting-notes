## Meeting Notes

### Attendees
- Jamie Lynch (Embrace)
- Jason (Splunk)
- Francisco Prieto (Canary Technologies)
- Alolita Sharma (OTEL GC)
- Carlos (OTEL TC)
- Hanson Ho (Embrace)

### Agenda
- Kotlin SIG PR: [https://github.com/open-telemetry/community/pull/3262](https://github.com/open-telemetry/community/pull/3262)
  - Update google doc link - [Alolita Sharma](mailto:alolita.sharma@gmail.com)will add
  - Where does the zoom meeting go? Just in the readme? - Yes to avoid Zoom bombing incidents
- Project board
  - Create from milestones on Github (see other OpenTelemetry repos for example)
  - Example: [https://github.com/orgs/open-telemetry/projects/186](https://github.com/orgs/open-telemetry/projects/186) - Go SIG Roadmap updated by maintainers and could be reviewed for the first 5 minutes in each SIG meeting
- Meeting cadence: weekly or bi-weekly?
  - Weekly at 45 min consensus
  - Revisit in around a month
- What should explicit minCompileSdk be? [https://github.com/open-telemetry/opentelemetry-kotlin/pull/214](https://github.com/open-telemetry/opentelemetry-kotlin/pull/214)
  - Consensus: 34 ok
  - AarMetadata contains minimum AGP version, investigate further? [https://developer.android.com/reference/tools/gradle-api/8.13/com/android/build/api/variant/AarMetadata](https://developer.android.com/reference/tools/gradle-api/8.13/com/android/build/api/variant/AarMetadata)
- Discuss read-only API approach for capturing telemetry, versus read-write API. The Attributes API is a good conversation starter for this: [https://github.com/open-telemetry/opentelemetry-kotlin/pull/160](https://github.com/open-telemetry/opentelemetry-kotlin/pull/160)
  - Embrace present use-cases for further discussion
  - Renames can be split off into another PR, keep same relationships for now
- Spec SIG meeting notes should be read by maintainers
