## Key Topics
- B3 release: Pre-release has run for several weeks with no bad feedback; the team agreed to officially release it and fix any issues that surface.
- Security fix in OTel Swift Core: A W3C trace context parser vulnerability (malformed traceparent header) is fixed in 3.0; a 2.6.1 backport to Core was proposed, though CocoaPods users won't receive it.
- Repo structure and stability policy: Josh Suereth (governance liaison) discussed the API/SDK stability requirements (3-year API, 1-year SDK) and whether the Swift SIG should mark itself stable or development; the SIG leaned toward staying in development and documenting its versioning/stability policy.
- Holiday schedule: Meetings canceled for the next two sessions (Dec 24 and Dec 31), with a possible absence around Jan 7.
- PR backlog: Several open PRs (session instrumentation, app lifecycle, Batuhan's contributions) were reviewed, and CI failures from a since-patched Apple library were resolved.

## Action Items
- Billy Zhou: Prepare the 2.6.1 backport PR for OTel Swift Core, using the fix already merged in main.
- Nacho Bonafonte: Share the security report details privately with Billy and follow up on access/approval rights for Core.
- Nacho Bonafonte: Draft a versioning and stability document describing the Swift SIG's compatibility policy.
- Nacho Bonafonte: Cancel the Dec 24 and Dec 31 SIG meetings.
- Vishwan aranha: Re-review PRs with addressed comments and cross-check open PRs against the CI fix.
- Billy Zhou: Raise pending fork contributions (session replay, jitter, lab tools) as PRs to the repo.
- Josh Suereth: Advocate with the GC/TC for the SIG's stability approach and help resolve the Core archiving question.

## Participants
Nacho Bonafonte, Josh Suereth, Billy Zhou, Vladimir Kukushkin, Ben Joseph, Vishwan aranha
