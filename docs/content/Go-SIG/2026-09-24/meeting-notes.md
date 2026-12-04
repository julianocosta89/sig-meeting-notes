## Meeting Notes

### Attendees
- Tyler Yahn (Splunk)
- Robert Pająk (Splunk)
- Puneet Singh
- Bryan Boreham (Grafana Labs)
- David Ashpole (Google)

### Agenda
- [Robert] I started preparing a new release with stable Logs API and SDK.
  - Please review the milestones:
    - [https://github.com/open-telemetry/opentelemetry-go/milestone/83](https://github.com/open-telemetry/opentelemetry-go/milestone/83)
    - [https://github.com/open-telemetry/opentelemetry-go-contrib/milestone/41](https://github.com/open-telemetry/opentelemetry-go-contrib/milestone/41)
  - Please review the PRs:
    - [https://github.com/open-telemetry/opentelemetry-go-contrib/pull/9736](https://github.com/open-telemetry/opentelemetry-go-contrib/pull/9736)
    - [https://github.com/open-telemetry/opentelemetry-go/pull/9024](https://github.com/open-telemetry/opentelemetry-go/pull/9024)
- [Puneet]
  - MeterConfigurator [https://github.com/open-telemetry/opentelemetry-go/pull/8743](https://github.com/open-telemetry/opentelemetry-go/pull/8743)
    - Impact on non-user (Config Driven ?)
    - No-op Vs disabled
  - Conclusion: Config based inclusion for Experimental features affecting hot path.
