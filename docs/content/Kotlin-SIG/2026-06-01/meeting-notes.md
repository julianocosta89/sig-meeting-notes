## Meeting Notes

### Attendees
- Jason (Splunk)
- Hanson Ho (Embrace)
- Francisco Prieto (Canary)

### Agenda
- Jason P: Let’s talk about semconv:
  - Question: Why do we publish separate artifacts for each platform to maven: [https://repo1.maven.org/maven2/io/opentelemetry/kotlin/](https://repo1.maven.org/maven2/io/opentelemetry/kotlin/)
    - Is this really necessary? Is it just a necessity when doing KMP? I think the answer is yes.
      - Why separate platform artifacts?
      - Looks like other KMP projects have this as well ([https://repo1.maven.org/maven2/io/ktor/](https://repo1.maven.org/maven2/io/ktor/) )
    - Do we *NEED* to publish at all?
      - Android wants to consume these!
      - Yes we need to publish these, for dependency resolution.
    - I think we’re mostly ok with this, even if it was a bit of a surprise
  - Should we peel semconv out to a new repo, similar to java?
    - [https://github.com/open-telemetry/opentelemetry-kotlin/issues/24](https://github.com/open-telemetry/opentelemetry-kotlin/issues/24)
  - We have @IncubatingApi. Do we like that better than splitting/packaging/naming like java does?
    - Hanson likes the packaging split
    - Java makes it way clearer IMO and it’s effort to include the incubating artifacts
    - It does clutter the consumer’s gradle stuff.
    - With Java it’s very obvious when something stabilizes
    - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/569](https://github.com/open-telemetry/opentelemetry-kotlin/pull/569) example split
    - What about renaming to @IncubatingSemconv
    - Android merged this and now depends on it.
    - A separate module with “incubating” in the name might deter new users?
  - The lack of key->value type bindings (eg. Java’s AttributeKey<T> thing) makes it difficult to generate semconv attributes that are strongly typed. Is there anything clever we can do to improve this?
    - Maybe not?
    - We think that maybe we tried.
    - AI: Hanson to dig it up to refresh us for next time
      - [Answer posted in Slack](https://cloud-native.slack.com/archives/C08NRCD4R4G/p1780337211190679)
- Jason P: Are we ready to bump AGP to 8.13.2 and minSupportedGradle as well?
  - This PR requires those [https://github.com/open-telemetry/opentelemetry-kotlin/pull/565](https://github.com/open-telemetry/opentelemetry-kotlin/pull/565)
  - 8.13.2 is 6 months old
  - 8.0 is 3 years old
  - We need a policy around this stuff so that we don’t go stale
  - AI: Hanson thinks there is a reason to stay on 8.0.x and will track this down….
  - When we understand the chain, we can make a policy
    - We think it might be kotlin
    - Embrace used a 2 year gradle version sliding window
    - Android has this rationale: [https://github.com/open-telemetry/opentelemetry-android/blob/7caaac3796ade01144a16c3b1ddc1ec62c4b7c62/VERSIONING.md#android-ecosystem-compatibility](https://github.com/open-telemetry/opentelemetry-android/blob/7caaac3796ade01144a16c3b1ddc1ec62c4b7c62/VERSIONING.md#android-ecosystem-compatibility)
    - Embrace has this: [https://embrace.io/docs/android/versioning/](https://embrace.io/docs/android/versioning/)
    - Kotlin version is the primary driver (4 versions)
