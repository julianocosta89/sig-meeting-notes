## Key Topics
- **Browser attribute migration:** Martin's remaining browser attributes PR is waiting on core registry approval. Hanson is deprecating Android namespaces and moving them to Semantic Conventions, following the same process.
- **Frustration signal conventions:** Martin opened an issue to add conventions for rage clicks, dead clicks, and error clicks, which would apply to both web and mobile. Discussion covered heuristics and how to identify clicked elements across platforms.
- **Semantic Conventions repo cleanup:** Jason noted that Android click events were marked as deprecated and moved, but the destination doesn't exist yet. Hanson will review the PR that splits the migration into smaller steps.
- **Upcoming convention needs:** Jared raised e-commerce conversion flow and experiment (A/B test) conventions. Hanson said they belong in this registry, possibly in a new namespace. Jason mentioned internal session replay conventions as a future topic.
- **Sessions as entities:** Martin wants to define sessions as entities, using his prototype entity-aware tracer provider. The group agreed this needs a dedicated working group with a clear charter and timebox.

## Action Items
- Martin: Get the browser attributes PR merged in the core registry, then pin to that commit.
- Hanson: Review Jason's Semantic Conventions PR today, then continue moving Android namespaces; also submit the Weaver change and shared templates PR.
- Jared: Think through e-commerce conversion and experiment conventions and bring a proposal back.
- Martin: Possibly take a first pass at sessions-as-entities in the new year.
- Jason: Share the meeting schedule. No meetings on Dec 22 or Dec 29; meetings continue on Dec 8 and Dec 15.

## Participants
Jason Plumb, Jared Freeze, Martin Kuba, Hanson Ho
