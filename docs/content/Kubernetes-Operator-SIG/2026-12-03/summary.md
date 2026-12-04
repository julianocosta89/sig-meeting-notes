## Key Topics
- **Test cleanup and kind setup:** Jacob merged a PR removing a test related to exposed ports, which OpenShift would not allow anyway. Mikołaj noted that the kind setup has no guide, and an AI-generated guide contained inaccurate advice.
- **PR dashboard and notifications:** Jacob supports adopting the PR dashboard already used in Contrib. Mikołaj wants to wait for Pavel's and Benet's input before changing notification settings.
- **Auto-instrumentation version tags:** An issue asks for per-language image tag overrides. The team agrees in principle, but the field names are still undecided. Jacob is taking over the injector work from Pavel.
- **Go instrumentation deprecation and OBI:** The upstream Go auto-instrumentation project is archived, so the operator should deprecate its Go support and point users to OBI (eBPF). Jacob is hesitant to own OBI's security surface and wants another SIG to own its security advisories.
- **Security and documentation:** Mikołaj is preparing a FRET threat model for the operator to reduce unnecessary security advisories. Jacob is updating proxy documentation and is also reviewing an image volumes PR behind a feature flag.

## Action Items
- Jacob Aronoff: Publish the proxy documentation update PR (planned for today).
- Jacob Aronoff: Take over the injector work from Pavel.
- Jacob Aronoff: Review the image volumes feature-flag PR.
- Mikołaj Świątek: Open the .NET injector PR.
- Mikołaj Świątek: Post in the team channel to gather Pavel's and Benet's opinions on the PR dashboard and notifications.
- Mikołaj Świątek: Finish the FRET threat model document for the operator.
- Mikołaj Świątek: Look into deprecating the Go instrumentation support and recommending OBI.
- Mikołaj Świątek: Review the image volumes PR when able.

## Participants
Jacob Aronoff (Tero), Mikołaj Świątek, Ervin Wallin
