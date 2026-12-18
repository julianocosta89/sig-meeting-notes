## Key Topics
- **Instrumentation metadata generation (Cesar):** The YAML generation stack already has approvals. Metadata is generated during release preparation, and the tests drive what gets captured. Follow-up PRs will onboard the remaining instrumentation modules.
- **CPU and memory vitals (Grafana/Robert):** The group is open to an opt-in feature limited to lifecycle spans, but the initial PR is too large (about 3x the 500-line guideline). Reviewers suggested splitting memory and CPU into separate PRs. GC signals could come later as a separate PR. Metrics remain a challenge because of cardinality, and attribute names should match existing semantic conventions.
- **TTID experimental module (Marius):** Marius plans an experimental module for Time to Initial Display, with cold and warm start attributes, sent as a vital event following the browser SDK's pattern. Attribute-based payloads are preferred over event bodies. Conventions should be platform-specific first, since "cold" and "warm" mean different things on Android and iOS.
- **Repo housekeeping:** Stacked PRs don't work across forks, which is why contributors can't create them. The team discussed auto-deleting merged branches, with protected release branches and Terraform-managed settings needing care.
- **2.0 release planning:** The team will cut a `release1.x` branch in January–March 2027 and develop breaking changes on `main` for 2.0.

## Action Items
- Jason: Leave review feedback on the CPU/memory PRs and suggest how to split them.
- Grafana team (Vishwan, Ben): Split the CPU/memory PR, possibly as a stack on Robert's behalf.
- Marius: Open an issue for the TTID payload format, tag Vishwan, and link the existing first-draw issues. Stacked PRs to follow after New Year's.
- Jason: Link the Swift first-draw work in the meeting doc and review the branch auto-delete and protected branch settings, accounting for Terraform.
- Cesar: Create follow-up PRs to onboard the remaining instrumentation modules.
- Maintainers: Decide in January–March 2027 when to cut the `release1.x` branch.

## Participants
Jason Plumb, Vishwan Aranha, Marius Constantin, Cesar Munoz, Ben Joseph, Jamie Lynch, Yash Raghubanshi
