## Key Topics
- **Cross-namespace injection authorization (Pavol's PR):** Proposal to add an opt-in authorization mode using SubjectAccessReview (SAR) in the pod mutation webhook so tenants can't inject another namespace's OTel Collector or Instrumentation CR (which may contain secrets or untrusted images). Mikołaj argued for documenting that secrets in sidecars are a bad practice and favored label selectors, citing SAR performance concerns on the webhook hot path. Jacob agreed to keep the selector approach but supported an opt-in SAR mode, pending performance measurement and documentation in SECURITY.md. Pavol will update the PR with docs and hard enforcement of the value rather than a default.
- **Declarative config PR (Pavol):** Discussion of generating Go structs from the OTel declarative configuration JSON schema and the purpose of the "extensions" field for unstable fields. Consensus leaned toward a structured stable part plus an unstructured escape hatch, with schema-based validation; Mikołaj cautioned against tracking per-language feature support.
- **Auto-RBAC security gap (Ishwar's issue):** Auto-RBAC checks happen only at admission, so enabling it later or upgrading the operator can grant collectors more permissions than their creators had. Ishwar proposed HMAC-signed approaches; Mikołaj noted the core problem is reconciling what the operator should generate after upgrades. Jacob will comment on the issue.
- **Feature gates and housekeeping:** Network policy feature gates aren't ready; a default telemetry shape feature gate should be removed. Ishwar was welcomed as a new approver.

## Action Items
- Pavol: Update the cross-namespace authorization PR with SECURITY.md documentation (including Kubernetes RBAC primitives) and hard enforcement of the authorization value; run performance tests of the SAR path (e.g., burst pod creation in a kind cluster).
- Pavol: Investigate automating struct generation from the declarative config schema and check whether the extensions field is needed.
- Jacob: Review the declarative config PR and comment on the auto-RBAC issue.
- Ishwar: Continue work on the auto-RBAC issue and evaluate HMAC vs. annotation-based approaches, addressing how to reconstruct expected RBAC after upgrades.
- Mikołaj: Post further thoughts on the auto-RBAC issue; consider prototyping a cluster-scoped Instrumentation resource.
- Group: Document the recommendation against putting secrets in sidecar collectors/instrumentations.

## Participants
Mikołaj Świątek, Pavol Loffay, Jacob Aronoff, Ishwar Kanse, Israel Blancas, Ervin Wallin, Andy Keller
