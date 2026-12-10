## Key Topics
- **Auto SDK repo/module layout:** Mike Dame's options (keep as a package in the root module, revive the old repo, create a new repo, or keep a separate module) are open for async feedback. Tyler says silence means option one proceeds.
- **1.1 release blocker:** A PR moving resource detector config into the declarative `resource detectors` section (about 1,000 lines, not 6,000) needs review. Mario has already commented.
- **eBPF license alignment:** EBPF files importing GPL-licensed headers may need relicensing from Apache 2.0. Giuseppe's draft PR raised how to handle code adapted from Tetragon. The Profiler team is also consulting CNCF lawyers.
- **Config V1/V2 YAML library mismatch:** Different YAML libraries cause silent behavior differences, such as case-sensitive header matching for obfuscation and port list unmarshalling. Fixing it may be a breaking change, so an audit is planned.
- **Semantic conventions 1.45 update:** Weaver and semconv updates change HTTPS/TLS defaults. The group agreed to classify this as a security fix allowed in a minor release, and to document that in the versioning policy.

## Action Items
- Mario Macías to lead next week's (final 2026) meeting.
- Tyler Yahn to address review comments on the resource detector PR; others to review it, with Mario re-reviewing.
- All maintainers to comment on the Auto SDK layout options in the GitHub thread.
- Giuseppe Ognibene to check license headers for the adapted Tetragon code and find out how to add the weekly meeting bot to the OTel Maintainers channel.
- Mattia to open an issue on the YAML library discrepancy and tag Mario; Mario to audit affected fields and review the issue.
- Stephen Lang to update the versioning policy and release notes to cover security fixes in minor releases.
- Tyler Yahn to flag binary files in PRs for stricter review.

## Participants
Gregor Zeitlinger, Tyler Yahn (Splunk), Mario Macías, Rafael Roquetto, Mike Dame (Odigos), Giuseppe Ognibene (Coralogix), Marc Tudurí, Mattia, Stephen Lang (Raintank, Inc. – Grafana Labs), Roy Reshef (Kubex)
