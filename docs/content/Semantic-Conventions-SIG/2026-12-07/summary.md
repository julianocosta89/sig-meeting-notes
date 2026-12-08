## Key Topics
- Naming for the Azure App Service metric instance attribute: `appservice.instance.name` vs. `appserviceplan.instance.name`. Azure's API places the instance under the plan, while existing attributes place it under the app service.
- Hierarchy debate (stamp, plan, instance): Lewis prefers the current PR approach, with each attribute standing alone rather than a nested `stamp.plan.instance` hierarchy, since it stays consistent with SDKs and the unclear backend semantics of worker movement.
- Whether to add diagrams to the semantic convention markdown: Lewis made diagrams for PR discussion only; Trask and Christophe were unsure they're needed, and the group deferred the decision.
- Meeting was short due to low attendance (holiday period); no other agenda items were raised.

## Action Items
- Trask to review Lewis's diagrams and PR comment, and decide on the attribute naming (Lewis's preferred option is acceptable to Trask).
- Lewis to consider whether to add diagrams to the markdown, if requested (not a firm request).

## Participants
Lewis Lewis, Christophe Kamphaus, Trask Stalnaker, Joao G.
