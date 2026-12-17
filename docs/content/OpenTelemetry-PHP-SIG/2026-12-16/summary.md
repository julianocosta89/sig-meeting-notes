## Key Topics
- Holiday break: the SIG agreed to skip the next two meetings and resume in the new year.
- Declarative config 1.0: Brett plans to open a final PR and release it as an RC for about a week or two before the final release.
- PHP ZTS/TrueSync support: Pawel has a working draft PR adding Apache MPM configurability, with web server tests (FPM, NGINX) to follow, possibly in a separate PR.
- Contrib maintenance: Brett proposed deprecating and removing unused packages (e.g., the OpenTracing shim, with near-zero downloads), and a process is needed for it. Discussion also covered scheduled CI runs, a health dashboard gap, and per-package code coverage.
- Redis instrumentation and SPI/agent instructions: Chris is iterating on Redis instrumentation (missing execute-row support, acceptable for a first 0.1 release), and the group agreed to codify SPI patterns and a preference for declarative config over new environment variables in agent instructions. Copilot code review may be pointed at the agents.md file. Brett will review two sanitization-related draft PRs.

## Action Items
- Brett McBride: Finalize and open the declarative config 1.0 PR, then release as RC for review.
- Brett McBride: Review the two sanitization-related draft PRs (around 2172/2197) within about 24 hours.
- Brett McBride: Look into making Copilot code review aware of agents.md; consider per-package code coverage reporting.
- Chris Lightfoot-Wild: Run another agent round on the Redis instrumentation PR to add execute-row support; document SPI pattern in agent instructions.
- Pawel Filipczak: Finish the ZTS/Apache MPM PR, add comments, and decide whether web server tests go in a separate PR; aim to open PRs before Christmas.
- All: Review the contrib backlog and decide on deprecating unused packages; define a process for abandoning packages.

## Participants
Brett McBride, Tobias Bachert, Pawel Filipczak, Chris Lightfoot-Wild
