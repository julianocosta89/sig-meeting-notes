## Key Topics
- **Weaver registry/template restructuring:** Jared's PR moves generated output into a `registry` folder and uses shared templates; Hanson and Martin want to confirm whether the structure change is intentional, and it aligns with the GenAI repo's existing layout. A TypeScript template sibling is also in progress.
- **Browser release readiness:** Browser conventions and session/app namespaces are migrated, so a release is ready. A pending Web Vitals PR adding two attributes was discussed, but the group agreed not to block on it.
- **Navigation ID namespacing and stability:** Jared raised whether `browser.webvital.*` attributes like navigation ID should be namespaced for future-proofing. Martin noted navigation ID is a base performance entry attribute added by Chrome. The group leaned toward accepting it as stable, since the name is settled and the value is an opaque integer.
- **Soft vs. hard navigation modeling:** Martin asked whether soft navigations (heuristic, user-action-driven URL/paint changes) need a separate event from hard navigations. Hanson argued navigation should reflect user-perceived page changes, with technical details as lower-level signals. Jason suggested keeping the technical signals separate and defining a higher-level abstraction on top.
- **Repo scope clarification:** Jason proposed clarifying in the README that this repo produces semantic conventions only and no source generation, so users don't expect linkable artifacts.

## Action Items
- Hanson to review Jared's registry-structure PR and decide whether to keep the existing layout or adopt the shared template structure.
- Martin to proceed with the browser convention release, or wait for the Web Vitals attributes PR if preferred.
- Jared to locate and share the TypeScript template branch/PR.
- Jared to hold a separate discussion on Web Vitals namespacing and breaking-change implications.
- Group to clarify the repo scope statement in the README regarding source generation (deferred to next meeting).
- Next meeting is the final session of 2026.

## Participants
Jared Freeze, Martin Kuba, Hanson Ho, Jason Plumb
