## Key Topics
- **Disabling auto-injection with combined lists:** The injector should disable all runtimes when a `*` value is combined with other runtime entries (e.g., from operator config plus user pod spec). Attendees agreed this is an implementation fix, not a new feature.
- **OTel Operator PR revival:** Jacob is reviving the operator PR for the injector. Jack will review the draft, which will live in the operator repo.
- **Language SIG progress (PHP, Ruby, Python):** PHP injection works, but ZTS (multi-threaded) support is still blocking. Ruby version-conditional injection is in progress in a fork. Python and PHP use two-stage loading, so version checks belong in the loader extension rather than the injector. Safety of injection isn't yet owned by language SIGs, and the injection contract is still pending.
- **Runtime and version detection design:** The group agreed that runtime detection should be opt-in by default, which is a breaking change but acceptable before 1.0. Version detection can't be uniform across runtimes. Node.js, Python, and PHP may handle it in their own agents or loaders, while Java already has a minimum version. The configuration surface still needs design: a global opt-in switch plus per-runtime version settings.
- **Versioning philosophy:** Jack suggested the project be more willing to make major-version changes for safety. Michele and Diego debated this, and the discussion was left open.

## Action Items
- Bastian Krol: Implement the fix so a `*` combined with other runtime entries still disables all injection.
- Jacob: Push the operator PR draft for the injector.
- Jack Berg: Review the operator PR draft once it's ready.
- Bastian Krol: Review Michele's Ruby conditional-injection PRs in the fork, and document the opt-in runtime detection agreement.
- Diego Hurtado: Upstream the safety details from the fork's PHP `site_customize.py` equivalent into the system packages.
- Michele Mancioppi: Follow up with Pavel (Elastic) on PHP ZTS support, then draft the injection contract with language SIGs.

## Participants
Diego Hurtado, Bastian Krol, Jacob, Michele Mancioppi, Jack Berg
