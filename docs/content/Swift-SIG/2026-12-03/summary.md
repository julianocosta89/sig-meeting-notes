## Key Topics
- **Pre-release testing:** The 3.0.0 pre-release (driven by the traits feature) will wait one more week for feedback before becoming public.
- **Holiday schedule:** Late-December meetings (around Dec 21 and 24) are likely to be canceled due to low attendance.
- **New event types and attributes:** Ben confirmed the new events align with the Android implementation, and Robert has already reviewed most of them.
- **Open issues:** Topics included attribute processors not overriding pre-existing attributes, log limits being bypassed, offline-first export for crash reports, hang/jitter/ANR detection, and retry/backoff jitter. Swift Async Algorithms was suggested as a reference.
- **PR review status:** Metric data public API has approval pending Ben's sign-off. Several PRs have merge conflicts or need reviews. Copilot reviews were described as helpful. Marius asked for sponsors for OpenTelemetry membership.

## Action Items
- Nacho: Hold the public 3.0.0 release for one more week to gather pre-release feedback.
- Billy: Resolve merge conflicts and a regression in the open PRs, and file an issue for offline-first export.
- Billy: Share memory-pressure and hang-detection details with Nacho on Slack.
- Billy: Offer Rebel simulator access to Nacho, Marius, and Vishwan on his fork.
- Nacho: Review his past Datadog crash-recovery code for reuse in the crash-report caching work.
- Nacho: Merge approved PRs once reviews are complete, and ask for reviews on stalled PRs.
- Nacho and Billy: Sponsor Marius's OpenTelemetry membership application.
- Ben: Give explicit approval on the metric data public API PR.

## Participants
Vishwan Aranha, Billy, Ben Joseph, Nacho Bonafonte, Marius Ciocanel, Vladimir Kukuhkin
