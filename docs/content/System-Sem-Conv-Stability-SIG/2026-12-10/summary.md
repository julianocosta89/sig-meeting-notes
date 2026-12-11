## Key Topics
- Igor Peschinskii proposed identifying container environments to skip host ID detection in the system resource detector, limited to Docker, Podman, CRI-O, and containerd, and documenting the approach in semantic conventions for host ID.
- Braydon Kains raised concerns about collector setups that mount the host's /proc and /etc, suggesting a standard OTel environment variable for pointing instrumentation at a host root path, or a config option on the system detector.
- Braydon Kains proposed pausing stabilization of system.network metrics, since the Network SemConv group wants to model network interfaces as entities, with a likely future deprecation of system.network.* in favor of network.* metrics.
- Roger Coll noted that some network metrics were already moved back from RC2 development and asked for the topic to be verified on the PR.

## Action Items
- Igor Peschinskii to mark the host ID semantic convention PR as ready for review.
- Braydon Kains to comment on the host ID GitHub issue with the mounted-host-path concerns.
- Braydon Kains to post the system.network pause and deprecation plan in Slack and check the RC PR for already-moved network metrics.

## Participants
Roger Coll, Igor Peschinskii, Braydon Kains (Google LLC)
