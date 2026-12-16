## Key Topics
- **Intent ID for agentic tests:** Vivek Krishna Choppa proposed an immutable `intent.id` field on the test construct to track a test's original purpose across self-healing changes. The group debated whether a hash, embedding, or UUID fits the need, and agreed the computation method must be specified for portability across tools.
- **Semantic conventions gaps:** Test attributes have no defined signal (trace, event, or metric) yet, and SemConv additions should be backed by implementations or prototypes.
- **CI/CD dev room talk:** Christophe Kamphaus and Dotan Horovits's talk on the SIG's updated state was accepted. The demo will show a GitHub release workflow with environment variable context propagation and CLI trace instrumentation, with a call to action for first-party tool integrations.
- **OpenSearchCon Europe proposal:** Dotan proposed submitting the same content to OpenSearchCon Europe in Berlin (April). The CFP closes in early January, and the talk could be tailored to a community-focused audience.
- **Holiday schedule:** OTel meetings are paused for the next two weeks, with the group resuming in the new year.

## Action Items
- Christophe Kamphaus: Review Vivek's intent ID pull request (intended for the same day).
- Vivek Krishna Choppa: Update the PR with how intent IDs are computed, share relevant semantic hashing papers, and consider seeking feedback from the GenAI SIG.
- Christophe Kamphaus: Prepare the CI/CD demo, including a release workflow with in-progress spans if feasible.
- Dotan Horovits: Check OpenSearchCon Europe CFP requirements and submit the talk before the early-January deadline.
- Alan Clucas and Adriel Quinn Perkins: Review the talk outline and contribute feedback.
- All: Share feedback on the talk outline, and any existing tools or practices for generating similar identifiers.

## Participants
Christophe Kamphaus, Dotan Horovits, Vivek Krishna Choppa, Alan Clucas, Adriel Quinn Perkins
