## Key Topics
- **Non-maintainer PR policy:** Jared Freeze proposed closing PRs that lack a linked, agreed-upon issue, to reduce review overhead from low-context, AI-generated PRs. Jackson Weber and Maxime Quentin supported it, and Maxime suggested linking contributor docs when closing PRs. Joaquin Diaz suggested PR template changes requiring reproduction steps or evidence of testing in the demo app or real browsers.
- **Issue triage and project board:** Martin Kuba suggested reviewing new issues in the weekly meeting. The team agreed the project board is outdated and that issue labels (need discussion, need prototype, good first issue) need cleanup so contributors can see what's ready to pick up.
- **PR 587 and PRs 597/598 (base URL config):** Aditya Reddy and Jared asked for reviews. Jared proposed explicit URLs for Start Browser and domain-only for Quick Start. This is a breaking change because the option is renamed to base URL.
- **Soft navigation and navigation ID:** Martin raised support for Chromium soft navigation performance entries and the navigation ID attribute, which the W3C spec places on the base performance entry class. Joaquin and Maxime noted this ties into the open question of how to model pages and entities, and that navigation ID may belong on all signals rather than in a processor.
- **Agent-driven browsing:** Aditya reported that W3C is discussing agent interaction measurement. Jared noted it is hard to define what counts as a "person" when an agent is driven under human supervision.

## Action Items
- Jared Freeze: Add docs on the contribution process (issue-first workflow) and link them when closing PRs. Also update agent guidance to prompt contributors to link issues.
- Aditya Reddy: Review the issue list and add appropriate labels (need discussion, need prototype, good first issue).
- Martin Kuba: Review PR 587.
- Martin Kuba: Add soft navigation and navigation ID discussion to next week's agenda, and encourage comments on the linked issue beforehand.
- Group: Clean up the project board and move it to reflect current priorities.

## Participants
Maxime Quentin, Martin Kuba, Aditya Reddy, Jared Freeze, Jackson Weber, Joaquin Diaz
