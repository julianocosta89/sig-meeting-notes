## Key Topics
- Celebrating the project's launch and early reach: LinkedIn posts drew strong impressions (roughly 3,666 and about 2,000 net from the OTel post), and conference CFPs (KubeCon, Observability Day) are closed, with a possible lightning talk in the maintainer track or a sponsored slot at Austin's event.
- Collector packaging scope: which OTel Collector distribution to ship first (core, contrib, or a custom build), default configuration, resource attributes, and whether to support OpAMP/supervisor packaging.
- Multiple collector packages in one repo: how package managers handle two packages implementing the same interface (conflict/replaces behavior), with a prototype to be built.
- Container images and registry: waiting on CNCF's planned image registry, with a possible image-pull forwarding approach in the meantime; PHP and Ruby packaging progress, with PHP using a two-stage injection.
- Contributing workflow: reviewing and pushing commits on each other's PRs, and an upstream CI issue caused by a deleted release that Denys will fix with a small PR.

## Action Items
- Denys Sedchenko: push a small PR to fix the CI failure caused by the deleted release.
- Denys Sedchenko: prototype two packages with the same interface in the repo (APT and YUM) to show how selection and conflicts look.
- Michele Mancioppi: ask Austin about Cloudflare/Honeycomb telemetry for package download stats.
- Michele Mancioppi: ask about a lightning talk slot in the maintainer track.
- Michele Mancioppi: contact the Dynatrace maintainer of collector releases about the collector package.
- Michele Mancioppi: check the status of the CNCF image registry and whether image-pull forwarding is viable.
- Diego Hurtado: review open packaging PRs and push fixes (for example, timeout changes).

## Participants
Denys Sedchenko, Diego Hurtado, Michele Mancioppi
