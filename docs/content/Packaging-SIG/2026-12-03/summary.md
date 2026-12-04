## Key Topics
- **PR #225 (packaging blob storage sync):** Denys completed the final packaging piece, a tool that syncs built packages from Open Build Service to Cloudflare R2 blob storage. He tested it on his personal fork and storage, and Diego agreed to review it today.
- **Open Build Service pipeline:** Denys walked through the design. GitHub Actions builds source packages, OBS builds binary packages, signs them, and generates repository metadata. R2 is used as the download host to avoid overloading OBS infrastructure, and egress is free.
- **Python 3.9 on enterprise Linux:** RHEL 9 defaults to Python 3.9, which is end-of-life and unsupported by the Python distro's policy. Diego expects pushback on adding support, suggests users install Python 3.11 or 3.12 instead, and proposes raising it with the Python distro team and the proposed Python agent idea. Related issues: #206 and #217.
- **Python auto-instrumentation cleanup bug:** Found by Michele. The fix is expected to be simple and is not urgent.
- **Rollout and documentation:** The team plans to add install documentation to official OpenTelemetry docs and announce the new repositories, with Diego to raise it with Ted and the wider group next week.

## Action Items
- Diego: Review PR #225 today.
- Diego: Discuss the Python 3.9 support question with Michele, and post the support-matrix context in issue #217.
- Diego: Investigate the proposed Python agent idea as a possible home for legacy Python support.
- Denys and Diego: Look at issue #206 (the simple Python auto-instrumentation fix).
- Diego: Finish registering for the Open Build Service account to get access.
- Team: Add packaging documentation to official OpenTelemetry docs and announce the repositories (Diego to raise with Ted next week).

## Participants
Denys Sedchenko, Diego Hurtado (Dash0)
