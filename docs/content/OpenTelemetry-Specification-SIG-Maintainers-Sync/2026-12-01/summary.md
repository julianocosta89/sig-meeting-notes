## Key Topics
- **Producer/consumer span usage:** Robert proposed a PR to settle whether producer and consumer spans apply to in-memory queues or only external systems like Kafka. Six prior PRs had asked the same question.
- **Trace verbosity proposal:** Juliano presented a proposal for OTel trace verbosity levels (disabled, minimal, default, detailed). The group agreed that disabling spans should use the existing no-op tracer behavior so the trace tree stays intact. Open questions include distinguishing instrumentation-internal spans from manual internal spans, and how verbosity relates to instrumentation stability. David and Jack favored a similar API shape for both.
- **SDK health and uptime metrics:** Serkan proposed an uptime or "canary" metric to show whether the telemetry pipeline is healthy. Java reports self-metrics through each meter provider's own reader, while Go reports through the global provider. Participants agreed the behavior should be consistent across SDKs, and Joshua suggested treating the uptime metric as a special observation tied to the reader.

## Action Items
- Ludmila (Ludomua) to review the producer/consumer spans PR and weigh in on the in-memory queue question.
- Juliano to draft a verbosity OTEP based on the discussion; David to review it.
- Serkan to update the SDK uptime metric proposal and open a PR with a design.
- Spec language on self-metrics and meter provider association to be pursued (Jack suggested specifying this).

## Participants
Robert Pająk, Juliano Costa, David Ashpole, Jack Berg, Trask Stalnaker, Serkan Kenar, Joshua MacDonald, Liudmila Molkova
