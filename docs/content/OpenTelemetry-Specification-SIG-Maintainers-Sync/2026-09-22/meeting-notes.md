## Meeting Notes

### Attendees
- Reiley Yang (Microsoft)
- Florian Lehner
- Tigran Najaryan
- Jason Plumb (Splunk)
- Jack Berg (Grafana Labs)
- Nayef Ghattas (Datadog)
- Michele Mancioppi (Dash0)
- Severin Neumann (Bronto)
- Israel Blancas (Coralogix)
- Tyler Yahn (Splunk)
- Carlos Cortez (Dash0)
- Igor Peschinskii (Datadog)
- Josh Suereth (Google)
- Alex Boten (Grafana Labs)
- Martin Kuba (Grafana Labs)
- Robert Pająk (Splunk)
- Jay DeLuca (Grafana Labs)
- Cijo Thomas (Microsoft)
- Armin Ruech (Dynatrace)
- [Ivo Anjo](mailto:ivo.anjo@datadoghq.com)(Datadog)
- Trask Stalnaker (Microsoft)
- David Ashpole (Google)
- Josh MacDonald (Microsoft)
- Ted Young (Grafana Labs)

### Agenda
- [suereth, 20 min] carry over from last week - OTLP protocol negotiation (FYI - longer discussion could occur)  - [https://github.com/open-telemetry/opentelemetry-proto/pull/857](https://github.com/open-telemetry/opentelemetry-proto/pull/857)
  - The current proposal tried to reduce breaking changes by introducing a profiling specific version metadata
  - There is no negotiation part
- [pellared, 2 min] [https://github.com/open-telemetry/opentelemetry-proto/pull/870](https://github.com/open-telemetry/opentelemetry-proto/pull/870)
  - Will wait until end of week (Sep. 25, 2026)
  - This is a “bug fix” release to help the Go SIG - just need to bump the version (no “real” changes except for comments/docs)
  - Josh - should we do 1.12.0 (because it is not a real bug fix for 1.11.0)? - discussed and concluded - no
- [trask, 3 min] Automatic GitHub Copilot reviews / quota
  - If the user has Copilot, the bill would be on them; and if they run out of tokens, it would fail (Copilot would leave a comment saying that it runs out of quota).
  - If the user doesn’t have a Copilot license, CNCF would be billed.
- [Michele, 5min] Language around injectability of SDKs and instrumentation [https://github.com/open-telemetry/opentelemetry-specification/pull/5308](https://github.com/open-telemetry/opentelemetry-specification/pull/5308)
  - All the comments have been addressed (Sep. 22, 2026), PTAL.
- [Cijo, 3min] - Component Name for Sdk components - [https://github.com/open-telemetry/opentelemetry-specification/pull/5300](https://github.com/open-telemetry/opentelemetry-specification/pull/5300)
