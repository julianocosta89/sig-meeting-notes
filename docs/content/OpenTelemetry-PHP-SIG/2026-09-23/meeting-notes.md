## Meeting Notes

### Attendees
- **Bob Strecansky**
- **Chris Lightfoot-Wild**
- **Pawel Filipczak**

### Agenda
- [CLW] Packagist account transferred into OpenTelemetry (opentelemetry-php)
- [CLW] Long running Laravel instrumentation PR finally ready
  - [https://github.com/open-telemetry/opentelemetry-php-contrib/pull/269](https://github.com/open-telemetry/opentelemetry-php-contrib/pull/269)
  - Affected by [https://github.com/vimeo/psalm/issues/11958](https://github.com/vimeo/psalm/issues/11958) on Laravel >=13.32 (psalm blows up in our pipeline)
- [CLW] Configuration global API
  - Java: [https://github.com/open-telemetry/opentelemetry-java/blob/v1.66.0/api/all/src/main/java/io/opentelemetry/api/GlobalOpenTelemetry.java#L147](https://github.com/open-telemetry/opentelemetry-java/blob/v1.66.0/api/all/src/main/java/io/opentelemetry/api/GlobalOpenTelemetry.java#L147) @intuibase will follow up
- [BS] - OSS Scorecard Workflows merged: [https://cloud-native.slack.com/archives/C01NFPCV44V/p1789576222238699](https://cloud-native.slack.com/archives/C01NFPCV44V/p1789576222238699)
- [BS] - Release for instrumentation based on [levi.morrison@datadoghq.com](mailto:levi.morrison@datadoghq.com)’s req
  - This has been merged, 🙌 [Brett McBride](mailto:brett.a.mcbride@gmail.com)
- [BS] - Backlog Grooming
- [BS] - Mago backlog ticket -> /dev/null?  [Bob Strecansky](mailto:bob_strecansky@intuit.com)will follow up.
