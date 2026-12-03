## Key Topics
- **Experimental exporter request framework:** A feature-gated change lets exporters build request objects before batching and queuing, so the sending queue handles bytes. Early benchmarks show exports about 4x faster for logs, 3x for traces and metrics, and 2x for profiles, with higher memory use still under investigation.
- **Telemetry and profiles workaround:** Client build and version headers are reflected in Splunk telemetry. Profiles are still sent over HEC as a temporary workaround that adds complexity until OTel profiles are stable.
- **Community contributions:** Many incoming PRs and issues are AI-generated and low-quality, though some reviews come from real users, especially around Windows.
- **Path to OTel Collector 1.0:** The component stability board (contrib issue #44130) tracks items like transform and filter processors, host metrics, resource detection, and file log receiver. Stanza's API and YAML config stability is under debate, with a push to stop delaying and stamp it stable.
- **Windows monitoring:** There is demand for a first-class Hyper-V receiver, and a generic Windows application receiver (performance counters, event logs, files) is proposed for the 1.1 timeframe.

## Action Items
- Paulo: Catch up on pending OTel PR reviews.
- Paulo: Join the component stability working group next year and plan time-boxed effort for 1.0 items.
- Antoine: Share the 1.0 stability board context (file log receiver, stanza) with Paulo as an FYI.
- Unassigned: Evaluate whether Hyper-V support should be its own receiver, and scope the generic Windows application receiver.

## Participants
Antoine Toulme, Paulo Janotti
