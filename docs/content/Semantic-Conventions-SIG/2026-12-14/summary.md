## Key Topics
- **JVM GC duration stability:** `jvm.gc.duration` is being stabilized for Java Instrumentation 3.0, but the new attribute stays opt-in. The spec will note that instrumentations may emit it by default after a major version bump. Josh suggested generalizing this as a stability exception for metrics.
- **Weaver V2 registry generation:** Liudmila's large PR switches the registry to Weaver package templates and per-signal generated pages. GenAI's per-signal layout is the model, though the core repo's many namespaces make the same layout harder to navigate.
- **Signal requirement levels:** The `requirement_level` field is being dropped from the V2 schema because its semantics are ambiguous and the spec is still in flux. The plan is to express it as annotations instead, with metric opt-in tied to the advisory parameter.
- **OTel federation and schema hosting:** An "Uber registry" would merge federated convention registries and publish to OTel.io. Schema URLs should become properly hosted once the next release publishes schemas. Work here is secondary to finishing the V2 switch.
- **Cloud SemConv priorities:** Josh's proposed priorities are stabilizing commonly used cloud attributes, formalizing cloud resource IDs, modeling availability zones and regions, and establishing sustainable triage and ownership across providers. Phase 1 scope centers on collector cloud resource detectors.

## Action Items
- Trask: update the JVM GC duration note with the major-version-bump exception.
- Trask: review the entity-notes and model README PRs; Liudmila to merge the approved opt-in PR.
- Liudmila: proceed with V2 registry and requirement-level annotation changes; share the schema-hosting issue with Josh.
- Liudmila: write a plan for splitting the OTel.io/Uber registry work into smaller pieces.
- Josh: check OTel.io redirect configuration offline; pick up a piece of the schema-hosting work; post the cloud SemConv priorities after the holiday break.
- Christophe: record a one-minute video presenting the Semantic Conventions Conformance project for the graduation effort.
- Joao/Christophe: finish the release prep PR review and approval.
- Ethan/Lewis (Datadog): ping Trask on Slack to get the Azure-related PR reviewed.

## Participants
Trask Stalnaker, Josh Suereth, Liudmila Molkova, Christophe Kamphaus, Ethan Gracer, Joao G. (Dynatrace), Armin (Dynatrace)
