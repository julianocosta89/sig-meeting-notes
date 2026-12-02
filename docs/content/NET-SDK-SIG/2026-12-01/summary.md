## Key Topics
- **.NET Standard 2.0 on .NET 9:** Andrew Locke's issue reported breakage. The .NET team won't fix it since .NET 9 is out of support. The group agreed to do nothing in code and document the limitation in the FAQ instead.
- **Release cadence:** Releases have been roughly monthly for six months, plus some patch releases. The plan is an RC for the async baggage change, possibly started by Piotr, with a stable release in mid-January. Releases pause over the holidays unless a security fix is needed.
- **Triage and security:** Several new findings came in from Anthropic. Most look like normal bugs, and none has been flagged as security yet. Three security advisories (Kafka, Collector, InfluxDB) need review. Martin also reviewed an unsafe-code removal PR for Geneva, and Claude's benchmark analysis showed differences within noise.
- **Maintainer benefits:** Maintainers can get six months of free Claude Code access through a CNCF Help Desk request, arranged via Severin. The offer was posted in the OTel Maintainers channel on Slack on November 11.
- **Scheduling:** Martin is out next week, and the SIG is in a meeting blackout. The next SIG meeting is December 15.

## Action Items
- Martin: Ask Piotr to create the RC for the async baggage change, ideally by tomorrow.
- Martin: Review the three security advisories (Kafka, Collector, InfluxDB) tomorrow.
- Martin: Share the Collector issue link with Raj on Slack.
- Raj: Contact Severin to request Claude Code access.
- Raj: Review the unsafe-code removal PR and its benchmark results.
- Raj: Review the OTLP-based PRs, including those waiting on merge conflicts.
- Martin and Raj: Add the .NET Standard 2.0 / .NET 9 limitation to the FAQ.

## Participants
Martin Costello, Rajkumar Rangaraj
