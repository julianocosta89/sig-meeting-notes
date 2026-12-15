## Key Topics
- **Host ID and network interface entity:** The network interface entity PR is blocked by host ID questions. Braydon noted that host ID isn't part of the process entity definition either, so the team agreed to remove it from the network interface entity for now and revisit later. Documentation on host ID detection order may need separate work.
- **Network metrics and system.network overlap:** Braydon said system.network metrics are not yet in release candidate and will be deprecated. The team can proceed with the new network interface metrics without waiting.
- **Geo attributes in namespaces:** Braydon argued that ISO-based geo attributes (such as continent and country codes) don't need separate client and destination namespaces because their values don't change by context. The team agreed the geo attributes can be used on any namespace, and that the existing documentation suggestion is likely wrong.
- **Oracle Cloud test topology:** Josh proposed four options for router and switch test setups. Antonio and Matthieu preferred the multi-vendor option (C or D) and asked Josh to set it up.
- **Pending reviews and schedule:** A DNS-related PR opened in July needs review. Recent merges include the network transport work and a DNS ID change. The SIG is likely canceled for the last two weeks of December.

## Action Items
- Antonio Martinez: Create GitHub issue for the host ID representing a network device and hand it to Matthieu.
- Antonio Martinez: Update the network interface attribute PR to remove host ID.
- Braydon Kains: Start a thread in the semantic conventions space on host ID for process entities.
- Braydon Kains: Talk to the system semantic conventions maintainers about host ID and network metrics direction.
- Braydon Kains: Comment on the geo attributes issue explaining why the suggestion should not be implemented.
- Antonio Martinez: Follow up with Josh on setting up the multi-vendor test topology.
- Giuseppe Ognibene: Work on the assigned ticket and split it into smaller pieces.
- Team: Review the DNS-related PR opened in July.

## Participants
Antonio Martinez, Giuseppe Ognibene, Braydon Kains, Matthieu Noirbusson
