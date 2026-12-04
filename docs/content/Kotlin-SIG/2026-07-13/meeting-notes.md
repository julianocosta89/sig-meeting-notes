## Meeting Notes

### Attendees
- Jamie Lynch (Embrace)
- Jason Plumb (Splunk)
- Hanson Ho (Embrace)
- Francisco Prieto (Canary)
- Carlos Cortez (Dash0)

### Agenda
- [Jamie] Attributes API is ok, should Context/Logging get reviewed next or something else?
  - Create issues/milestones to track component stability matrix and what is required [https://github.com/open-telemetry/opentelemetry-kotlin/blob/main/api/README.md#component-stability-matrix](https://github.com/open-telemetry/opentelemetry-kotlin/blob/main/api/README.md#component-stability-matrix)
  - JS has similar context propagation issues (node vs browser)
  - Should ideally address coroutine context before other things
  - Add Resource to the matrix too? (part of SDK)
- [Hanson] Semantic conventions artifacts
  - Where to put generated Kotlin code? Within this repo or within another repo?
  - Hanson: simplicity of one repo reduces maintenance overhead
  - Kotlin repo should not grab superset of client semconv by default
- [Fran] Min kotlin version supported for klib platforms (iOS/JS)
  - Kotlin version used for compilation is the only supported one for klibs
  - [https://youtrack.jetbrains.com/issue/KT-76131](https://youtrack.jetbrains.com/issue/KT-76131)
  - Create an issue to document this and determine how to mitigate it
  - What does this mean for bumping Kotlin versions?
- [Hanson] JetBrains folks API/repo review
  - [Issue created](https://github.com/open-telemetry/opentelemetry-kotlin/issues/646)
  - Hanson reach out to Jetbrains folks with link to issue
  - Ask about klib/min version questions
