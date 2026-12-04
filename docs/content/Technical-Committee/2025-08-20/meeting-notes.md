## Meeting Notes

### Attendees
- Reiley Yang
- Liudmila
- Armin
- Tigran
- Carlos

### Agenda
- [Liudmila] Security rotation
  - access to audit log is granted manually every week and relies on Armin being proactive
  - Access relies on making TC member an admin
  - Liudmila will check with GC (Trask) if we could have a dedicated role for audit log access and make all TC member permanent	 - first check Reiley's PR below
  - Current process is not necessarily broken - we rely on maintainers to patch vulnerabilities
  - The TC role here is a messenger and a safe-belt
  - [Reiley] Please review [https://github.com/open-telemetry/sig-security/pull/156](https://github.com/open-telemetry/sig-security/pull/156)
- TC inbox
  - There is a batch processor in the collector that limits the size, look at that as a prior art
  - impossible to calculate accurate over-the-wire size in the batch processor on the SDK
  - We'd like to see a better explanation on why it's needed
  - We'd like to see more community feedback supporting the need
  - Tigran will respond
- [Reiley] [https://github.com/open-telemetry/admin/pull/189](https://github.com/open-telemetry/admin/pull/189)
  - Do we want to do the same for specifications?
  - Have maintainer/approver/triager for proto, TC is a sub-group in maintainers
  - No change to existing permissions
