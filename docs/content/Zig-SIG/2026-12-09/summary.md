## Key Topics
- Alpha release readiness: Francesco's PR addresses issue #186; the main remaining blocker is issue #14 (SDK declarative configuration), which Giovanni had volunteered for. Conformance tasks are in progress, with Giovanni planning an error-map/attribute-value fix this week.
- Declarative configuration (#14): Francesco built a YAML library in Zig (yaml.zig, v1) that passes the YAML test suite, with Claude assisting. Discussion covered whether adding it as a new dependency is sustainable given supply-chain and maintainability concerns. The group leaned toward proceeding to alpha and revisiting later.
- Zig protobuf dependency: The library is core to the SDK, but its sole maintainer (Laurent) is working alone. The group agreed on best-effort contributions rather than a formal commitment, with concern about bus factor. A gRPC alternative exists but appears weak.
- Task handoff: Yash Raghubanshi was assigned issue #14 (config structures and parsing, extracting config options from OTLP exporter). Francesco will write a high-level design in the issue and review.

## Action Items
- Giovanni: Work on the attribute-value/error-map conformance fix this week and aim for a solution by end of week.
- Francesco: Write a high-level design for issue #14 and post it in the issue; reread the YAML/declarative config code.
- Francesco: Share the YAML library and context in the issue; post the decision on new-dependency sustainability for discussion.
- Giovanni: Join the Zig protobuf Discord and contribute issue-by-issue as needed.
- Yash: Begin work on issue #14 (declarative config structures and parsing), reaching out via Slack or issue comments if blocked.

## Participants
Francesco Gualazzi, Giovanni Panice, Yash Raghubanshi
