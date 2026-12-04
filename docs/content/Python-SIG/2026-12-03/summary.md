## Key Topics
- **Declarative config for exporters and auto-instrumentation:** Riccardo proposed a way to pass extra options to exporters, since only schema-defined settings are currently supported. Separately, auto-instrumentation loads all instrumentation even when declarative config selects a subset, so users must disable it via environment variable. Lukas will follow up offline, and a config provider PR is in review.
- **Logs stabilization:** Lukas merged the stabilization PRs and moved remaining issues to a non-blocking column. Aaron will open a PR to thread timeouts through logger provider and processor shutdown, and to make some arguments keyword-only. The team agreed to skip an RC release.
- **GenAI instrumentation migration (OTel V2 deprecation cleanup):** Liudmila's PR removes the experimental branch and adds a dependency on the new instrumentation so the final old release forwards users to it. Riccardo raised install-conflict concerns, and the docs PR is ready for a second review.
- **Release workflow security:** Dylan's PR adds GitHub attestation to the release workflow and was tested on a personal repo. Dylan will take over Diego's related UV-based PR, and the team plans to merge attestation before the next release.
- **Triage:** Discussion covered a contributor opening 5–6 PRs in a row, which Riccardo wants slowed down, plus a request for Kafka expertise, a performance issue around caching calculations, and an exponential bucket issue.

## Action Items
- Aaron: open the logs timeout and keyword-only args PR, ideally today.
- Lukas and Leighton: review the logs stabilization PRs.
- Lukas: follow up offline on declarative config and auto-instrumentation loading; review the config provider PR.
- Riccardo: ask the contributor with multiple PRs to wait for feedback on one before opening more; review the common metrics proposals.
- Riccardo: gather feedback on the exporter-options proposal.
- Leighton: review Liudmila's docs PR.
- Liudmila: fix failing checks and address comments on the GenAI migration PR.
- Dylan: take over Diego's UV PR and resolve review comments.
- Riccardo and Lukas: test and merge the attestation PR before the next release.
- Lukas: evaluate the tool suggested by Sajid for locking transitive GitHub Actions dependencies.

## Participants
Riccardo Magliocchetti, Lukas Hering, Pablo Collins, Leighton Chen, Dylan Russell, Liudmila Molkova, Aaron Abbott, Diego Hurtado, Sajid Ali Syed, Hector Hernandez
