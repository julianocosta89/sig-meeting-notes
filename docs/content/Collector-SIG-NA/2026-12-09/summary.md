## Key Topics
- **Stability adoption evidence:** Open issues collect user attestations for components (e.g., filter processor, file log receiver, resource detection processor, Prometheus receiver) needed for V1 graduation in the spring. Users can comment publicly or give private attestation through a code owner on Slack.
- **Contributor experience survey:** Core received 6 responses averaging 5/5. Contrib received 58 responses with a slightly lower score. Feedback praised fast reviews but flagged long waits, stale bot closing PRs awaiting review, inactive code owners, and flaky or hard-to-debug tests.
- **Inactive code owners:** Automation to move inactive code owners to Emeritus is planned but needs more testing. Alex noted help is available from people who have already automated this in the Collector Control Repo.
- **OSS Scanner findings:** The Anthropic OSS Scanner was enabled on the repositories and filed many security advisories and bugs, mostly in the large Collector Control Repo. Code owners are being notified.
- **OTel Unplugged event:** An OTel Unplugged event is scheduled for February 1 next year. Details are in the blog post.

## Action Items
- Users of listed stability components: comment on the adoption evidence issues or contact a code owner on Slack for private attestation.
- Code owners: review OSS Scanner advisories in GitHub notifications.
- Marylia Gutierrez: continue work on automating the move of inactive code owners to Emeritus.
- Interested attendees: review the blog post for OTel Unplugged details.

## Participants
Alex Boten, Tyler Helmuth, Marylia Gutierrez, Robb Kidd, Evan Bradley
