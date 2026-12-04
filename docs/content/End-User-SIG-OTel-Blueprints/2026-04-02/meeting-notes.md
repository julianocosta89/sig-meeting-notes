## Meeting Notes

### Attendees
- Tiffany
- Kevin Wagner (AWS)
- Lukasz
- Dan

### Agenda
- Review board [https://github.com/orgs/open-telemetry/projects/181/views/1](https://github.com/orgs/open-telemetry/projects/181/views/1)
- Time zones are hard - does this meeting time still work for everyone?
  - [Dan] Create a poll to ask for times in Slack
- Notes from KubeCon
  - **Scope**: We should put attention and effort in defining the scope of a blueprint. As contained in the template, the scope of a blueprint should be defined by the “Common Challenges” section, and any recommendation/guideline we include should directly address each of them. This will help readers understand if the template is solving their problems or not.
      - e.g. a template for “OTel Internal Platform” which covers SDK config, OTel Gateway, etc may be focused on solving issues like consistent SDK config across languages and teams, lower cognitive load, etc, and it may not cover aspects like audit logging, as that’s not a common challenge for those teams. As the challenge is not listed, we won’t add recommendations for it. If it’s clear that this is something that people may ask for, we should explicitly mention that’s out of scope.
  - **Links between blueprints:** We should encourage links between blueprints, with a single blueprint not trying to “boil the ocean”, which will also help in making them tighter scoped and more digestable. However, blueprints should go deep into the “why” a certain recommendation or guideline is made. The longest parts should be challenges and guidelines, with actions focused on linking to existing documentation as much as possible.
      - e.g. in the previous example, we could say “If you want to do audit logging and interested in 100% completeness, we have a blueprint for that <here>“.
  - **Handling multiple solutions/opinions to the same problem:** Blueprints are ultimately a set of recommendations to solve certain common challenges, but sometimes there are multiple solutions that are equally acceptable, and using one approach or another depends on the organisation type, team structure, etc.
      - e.g. if the common challenges (1st section) include disjointed SDK config, the guideline (2nd section) may propose using declarative config for consolidated config, but to implement it (3rd section) one could recommend OTel Operator, internal shared libs, or base Docker images (if in containerised envs). All can achieve the same goal, and there’s no right/wrong answer. We should list them all.
  - **Review**: As explained in the project proposal, one of the goals of the project is to put together a framework (via issue templates, etc) that will ultimately see blueprints and reference implementations be part of the BAU of the SIG End-User, with approvers being able to handle most aspects. For the initial blueprints, and as we build familiarity and promote approvers, we will aim to include a review from the TC or, in its absence, maintainers from the components that are proposed (e.g. Collector). As blueprints evolve, we should be able to handle this more autonomously.
  - **Vendor reference architectures**:  This is currently not in scope for the project, but we envision having a page under the new “Architecture & Guidance” section in the website (which will host Blueprints and Reference Implementations) where we can ultimately link to vendor websites where they adjust these blueprints to their own backends. This will follow a similar pattern to the docs for distros or demo forks.
  - **CNCF End-User Architectures**: We should encourage to double-share reference implementations between the general End-User TAB architectures, and OTel Reference Implementations.
  - **Framework & Process**: Mostly driven out of the sig-end-user repo via issue templates and blueprint + reference implementation template. End users should be able to propose it themselves. However, OTel maintainers may also help them if needed, doing the work of writing up their architectures after an interview (i.e. this is how DevEx SIG has been doing it to help end users that may not have the time to write it up). Having a strong template and existing examples can help, as we can get LLMs to process interview transcripts and summarise the interview in a common format and style guidelines.
  - **Taxonomy matrix**: As blueprints evolve, we’ll have blueprints that cover multiple layers of observability, from infra layer (K8s + non-K8s), to application, client-side, GenAI, IoT, etc. We should be able to build a matrix/graph that connects them. We foresee that blueprints may get too complex and have to be broken down, or the opposite, combined if the overlap is too much. Right now, let’s focus on the 3 ones we have in progress.
