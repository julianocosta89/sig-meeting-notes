## Key Topics
- **Redis instrumentation consolidation:** Chris proposed one package combining PHP Redis, Relay, and Predis using SPI for runtime detection. Tobias preferred keeping only the instrumentation interface, without an extra hook layer. The group agreed to proceed this way.
- **Versioning policy:** Brett and Chris agreed to avoid maintaining multiple back branches, supporting only critical fixes on the previous major version. Larger changes can ship as major versions.
- **Async SDK via Fibers and event loop:** Tobias proposed using Revolt's event loop, which could fit within SDK 1.x. It would benefit React/Amp users and enable async shutdown/flush. Brett wanted input from Powell on distro compatibility. Tobias will prototype with a small example.
- **Release and security advisory:** The group plans to release pending contrib changes and merge a security fix. The merge is blocked by CLA and permission issues on the private security advisory branch, so Brett will escalate to the security liaison.
- **Changelog process:** Brett proposed per-PR changelog fragment files, rolled up at release time, to fix recurring merge conflicts.

## Action Items
- Chris: test the Redis package with Laravel locally (investigate Composer local path setup) and strip Redis-specific code from the Laravel package.
- Chris: look at SPI for PDO instrumentation as a follow-up.
- Brett: message the security liaison to merge the advisory fix, then release contrib packages with Chris.
- Brett: implement the per-PR changelog fragment approach.
- Brett: check with Powell on async SDK distro concerns.
- Tobias: prototype async export with a small example processor.

## Participants
Chris Lightfoot-Wild, Tobias Bachert, Brett McBride
