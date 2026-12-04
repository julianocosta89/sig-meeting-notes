## Meeting Notes

### Attendees
- Jason (Splunk)
- Juan Vega (New Relic)
- Francisco Prieto (Canary technologies)
- Hanson Ho (Embrace)

### Agenda
- [jason] Should we disable the github discussions?
  - I think issues work just fine
  - It’s also mentioned/linked from the community page
  - AI: Jason to remove the discussions link from the community page and link to the repo
    - Leaving it enabled for now and we can decide after Jamie comes back?
- [juan] What’s the best way to help you right now?
  - I will start by reviewing PRs
  - Then I will jump to small issues available to implement
  - Anything with “* API” in the milestone name
    - Resources, Context, Attributes, Propagator, Baggage all probably come before metrics, traces, logs.
    - …but Logs will probably happen sooner
- [jason] renovate
  - [https://github.com/open-telemetry/opentelemetry-kotlin/pull/594](https://github.com/open-telemetry/opentelemetry-kotlin/pull/594) these kinds of PRs will keep coming up
  - What deps should we block for now?
    - AI: Hanson is creating issue [https://github.com/open-telemetry/opentelemetry-kotlin/issues/597](https://github.com/open-telemetry/opentelemetry-kotlin/issues/597)
