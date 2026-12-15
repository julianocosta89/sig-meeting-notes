## Meeting Notes

### Attendees
- Joao Grassi (Dynatrace)
- Josh Suereth
- Trask Stalnaker (Microsoft)
- Armin Ruech (Dynatrace)
- Christophe Kamphaus
- Ethan Gracer (Datadog)

### Agenda
- [Trask] [Stabilize](https://github.com/open-telemetry/semantic-conventions/pull/4464) [jvm.gc](http://jvm.gc)[.cause](https://github.com/open-telemetry/semantic-conventions/pull/4464)
  - Can’t make it recommended on already stable metric, so see proposed workaround [https://github.com/open-telemetry/semantic-conventions/pull/4464](https://github.com/open-telemetry/semantic-conventions/pull/4464)
  - AI Trask: add this carve out to general stability guidelines
- [Liudmila] Move registry generation to schema v2 - [#4445](https://github.com/open-telemetry/semantic-conventions/pull/4445)
- [Liudmila] Signal requirement levels
  - Expand opt-in requirement level to cover SDK metric advisory - [#4465](https://github.com/open-telemetry/semantic-conventions/pull/4465)
  - Render entity notes and clean up entity opt-in notes - [#4466](https://github.com/open-telemetry/semantic-conventions/pull/4466)
  - Document annotations used in semconv models - [#4468](https://github.com/open-telemetry/semantic-conventions/pull/4468)
- .[Lewis/Ethan] [Updates to https://github.com/open-telemetry/semantic-conventions/pull/4223](https://github.com/open-telemetry/semantic-conventions/pull/4223)
  - Diagram at [https://github.com/open-telemetry/semantic-conventions/pull/4223#discussion_r4741445312](https://github.com/open-telemetry/semantic-conventions/pull/4223#discussion_r4741445312)
- Release prep PR (1.46.0)
- [Christophe] Otel maintainers 1-minute Graduated Project video for KubeCon - semconv-conformance?
- [suereth] Cloud Conventions - Proposed Priorities
  - **Stabilize core cloud semantic conventions**: Resolve open semantic ambiguities on cloud.provider, cloud.account.id, cloud.region, cloud.availability_zone, and cloud.platform, and promote widely deployed attributes and entities to stable.
  - **Centralize and formalize cloud resource IDs**: Define cloud resource identifier semantics once in a single normative specification (covering AWS ARNs, GCP AIP-122 full resource names, Azure ARM resource IDs, OCI OCIDs, and other providers), reference that definition across Cloud, FaaS, K8s, and client spans without duplication, and resolve composite-resource precedence (#4303) and the cloud.resource_id vs. cloud.resource.id naming question (#1256).
  - **Define the entity model for availability zones, regions, and cloud components**: Determine whether availability zone (and region/account) is modeled as its own entity or as component-scoped attributes, ensuring regional constructs (such as GCP Regional MIGs, AWS Auto Scaling Groups, and regional K8s clusters) compose cleanly with zonal compute instances and zone-scoped identities (#2535, #2619, #2711).
  - **Establish sustainable triage and provider onboarding rules**: Unblock valid provider additions in AREAS.md and establish clear guidelines for when attributes belong in generic cloud.* conventions versus provider-specific namespaces (aws., azure., gcp., oracle_cloud.) or federated Weaver registries.
