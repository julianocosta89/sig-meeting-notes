## Key Topics
- Kotlin API migration: Jason raised concern about extension functions (`.opentelemetry` Kotlin accessor) exposing a Kotlin interface on top of the Java OTel API; group agreed the long-term goal is to stop using Java OTel APIs in Android code, with deprecations before the 2.0 removal rather than a hard pivot now.
- Services/instrumentation API redesign: PR reintroducing a services-aware instrumentation interface with `configureServices`; Cesar argued against exposing services publicly due to Android API version-check maintenance burden, while Jamie suggested a simpler lifecycle-listener approach. Only app lifecycle and visible screen tracker remain as services; Jamie will draft a PR.
- OTel Android 2.0 planning: targeting Q1 (Jan–Mar) for release; discussed milestone triage and a branching strategy, with Hanson proposing making main the 2.0 line and cutting a 1.x release branch for patch releases.

## Action Items
- Jamie Lynch: draft a PR illustrating a lifecycle-listener approach for instrumentation (foreground/background) as an alternative to the services PR.
- Jason Plumb: write up a short document capturing the direction for separating from Java OTel APIs.
- Group: review 2.0 milestone list next week to cut non-essential items before the two-week break.
- Group: decide on 2.0 branching strategy (main as 2.0, 1.x release branch) and discuss at next meeting.

## Participants
Vishwan Aranha, Jason Plumb, Cesar Munoz, Jamie Lynch, Hanson Ho, Jason Morris
