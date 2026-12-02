## Key Topics
- **Modeling network interfaces as entities:** Braydon Kains (Google) proposed making network interfaces entities instead of metric attributes so the host metrics receiver can report richer interface data. Josh Suereth noted that interfaces only have unique identity within a host, which local IDs (Dimitri's PR) are designed to support.
- **Resource identity and Prometheus:** Arve Knudsen (Grafana Labs) explained that Prometheus currently treats only three resource attributes as identifying, and raised an opt-in flag that would treat all resource attributes as identifying, matching the OTel data model. Concerns were raised about cardinality churn and the planned breaking change.
- **Entities configuration in mdatagen:** Jan Korona asked how to handle an enabled entity whose identifying attribute is disabled. Josh recommended not reporting it as an entity (sending raw attributes instead), with a warning for empty resources, and possibly discouraging the configuration.
- **Host metrics receiver V1 schema freeze:** Braydon confirmed the V1 plan to freeze the current metric schema, with support for at least a year after release, which addresses concerns about attribute changes for users.

## Action Items
- Sven Cowart: Find and share the issue or PR for follow-up on the network interface entity discussion.
- Josh Suereth: Review Dimitri's PR on global vs. local IDs and continue finishing the SDK prototypes.
- Jan Korona: Research collector user needs for handling disabled identifying attributes and raise the question in the Collector SIG.
- Braydon Kains: Consider the practical near-term reporting approach for network interfaces outside the meeting.

## Participants
Kalaivani Patel, krajo (Grafana Labs), Jan Korona, Josh Suereth, Arve Knudsen, Daniel Dyla, Braydon Kains, Nathan Smith, Sven Cowart
