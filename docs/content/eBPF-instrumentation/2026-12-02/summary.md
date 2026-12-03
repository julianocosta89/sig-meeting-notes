## Key Topics
- **2027 roadmap and end-of-year schedule:** Last two weeks of the year meetings are canceled; roadmap finalization moved to the first week of January 2027. Maintainers should tag relevant issues with "Goal 2027" and assign owners.
- **1.1 release status:** Remaining blockers include a cloud detector API change (dropping the `enabled` field in favor of unified `detectors` field) and an API-compatibility tooling PR (API diff) that is being pulled from the milestone. Release expected early next week.
- **Server address/port cardinality:** Stephen Lang raised that these attributes are effectively on by default despite being opt-in in semantic conventions. Consensus: treat as a bug fix, and fix it by turning them off by default, with Weaver exceptions updated.
- **Open-port scanning overhead:** Nikola is fixing the idle CPU cost (~half a core) by skipping the open-port scan when no selector uses it. Rafael will open an issue to explore using a BPF iterator instead.
- **Go Auto SDK and GPU device metrics:** The Go Auto SDK repo was archived and its code still needs to move (possibly to its own repo); Mike Dame volunteered to help. Roy Reshef raised concerns about the GPU device metrics PR (device vs. workload metrics distinction); Nikola suggested landing it as experimental, and Tyler asked Roy to review the public API surface.

## Action Items
- Tag existing issues with "Goal 2027" and assign owners before roadmap planning (all maintainers).
- Finalize the 2027 roadmap in the first week of January 2027 (Tyler Yahn).
- Open a PR for the cloud detector `enabled` field cleanup (Tyler Yahn).
- Remove API-compatibility PR from the 1.1 milestone (Tyler Yahn, done).
- Submit PR for skipping the open-port scan when no selector uses it (Nikola Grcevski).
- Create an issue to track BPF iterator exploration for open-port collection (Rafael Roquetto).
- Add the routes-harvesting parsing improvement to the 1.2 milestone (Rafael Roquetto).
- Move the Go Auto SDK out of the archived repo (Tyler Yahn to coordinate; Mike Dame to help).
- Review the GPU device metrics PR's public interface, focusing on irreversible decisions (Roy Reshef).

## Participants
Giuseppe Ognibene, Nikola Grcevski, Tyler Yahn, Mike Dame, Roy Reshef, Gregor Zeitlinger, Rafael Roquetto, Stephen Lang
