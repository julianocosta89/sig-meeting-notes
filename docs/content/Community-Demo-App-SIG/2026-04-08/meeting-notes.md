## Meeting Notes

### Attendees
- Mudit Verma (IBM Research)
- Gerard Vanloo (IBM Research)
- Rohan Arora (IBM Research)
- [Juliano Costa](mailto:juliano.costa@datadoghq.com)(Datadog)
- Cyrille Le Clerc (Grafana Labs)
- Shenoy Pratik (OpenSearch)
- Antonin Bruneau (Tsuga)
- Pierre Tessier (Resolve AI)

### Agenda
- Move the SIG meeting to weekly
  - Done ✅
- Minimal viable version of Agentic Astronomy Shop
  - [https://github.com/open-telemetry/opentelemetry-demo/issues/3140](https://github.com/open-telemetry/opentelemetry-demo/issues/3140)
  - [https://github.com/open-telemetry/opentelemetry-demo/pull/3148](https://github.com/open-telemetry/opentelemetry-demo/pull/3148)
  - Changes requested in last meeting:
    - Split the agent into 3 containers (agent, UI, MCP) (WIP)
  - Limited conversation on the agentic demo on [https://cloud-native.slack.com/archives/C06KR7ARS3X/p1773313963671859](https://cloud-native.slack.com/archives/C06KR7ARS3X/p1773313963671859)
- Move on with the Weaver PR
  - [https://github.com/open-telemetry/opentelemetry-demo/pull/2794](https://github.com/open-telemetry/opentelemetry-demo/pull/2794)
- Check the docker compose profiles PR and move on with that
- Revisit integration tests to make sure we can merge things confidently
  - Play around with Jaeger to see if we can automate (create a simpler tracetest) that we can use to make sure the spans are connected.
