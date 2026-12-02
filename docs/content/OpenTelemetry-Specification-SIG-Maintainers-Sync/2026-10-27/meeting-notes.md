## Meeting Notes

### Attendees
- Israel Blancas (Coralogix)
- Robert Pająk (Splunk)
- David Ashpole (Google)
- Alex Boten (Grafana Labs)
- Reiley Yang (Microsoft)
- Jack Berg (Grafana Labs)
- Armin Ruech (Dynatrace)
- Tyler Helmuth (Grafana Labs)
- Diego Hurtado (Dash0)
- Jason (Splunk)
- Ted Young (Grafana Labs)
- Josh Suereth (Google)
- Evan Bradley (Dynatrace)
- David Ashpole (Google)
- Carlos Cortez (Dash0)
- Tyler Yahn (Splunk)
- Matt Wear (Dash0)
- Joshua MacDonald (Microsoft)

### Agenda
- [pellared, 2 min] [[DO NOT MERGE] Mark environment variable context propagation carriers as Stable #5389](https://github.com/open-telemetry/opentelemetry-specification/pull/5389)
- [pellared, 3 min] [SDK: allow no timeout for export to synchronous output #5355](https://github.com/open-telemetry/opentelemetry-specification/pull/5355)
  - Feedback is addressed. I plan to merge tomorrow if there are no more comments that need being addressed. Still, I would appreciate approvals.
- [pellared, 15 min] [Expand the security model for vulnerability triage #339](https://github.com/open-telemetry/sig-security/pull/339)
- [trask, 10 min] [https://github.com/open-telemetry/sig-security/pull/324](https://github.com/open-telemetry/sig-security/pull/324)
  - Undeclared / Baseline / Standard / Elevated
  - Acknowledging and updating security reports (Security advisories and security issues)
    - Standard - 7 calendar days
    - Elevanted - 5 calendar days
    - Includes replying to subsequent comments from author
  - Assessing known vulnerabilities and their impact (includes dependency CVEs)
    - Standard / Elevated - 7 calendar days
  - Remediation deadlines
    - Standard - 30 / 45 / 60 calendar days (Critical / High / Lower severity)
    - Elevated - 7 / 15 / 30 calendar days
  - Stable vs experimental components?
  - Open questions
    - Maintainer permission model
      - No permission to close
      - TC member who was on call when the advisory was reported
      - Does adding as collaborator allow access to close?
    - Can we link from repos?
      - SECURITY.md
- [jack, 5 min] [Specify criteria for automatic injection in SDKs and instrumentation](https://github.com/open-telemetry/opentelemetry-specification/pull/5308)
  - Revised, time for another review pass
- [josh, 0min] FYI only no discussion - GC elections - [https://cloud-native.slack.com/archives/CJFCJHG4Q/p1793016085698299](https://cloud-native.slack.com/archives/CJFCJHG4Q/p1793016085698299) - thread has how to workaround voting issues.
- [trask, 1min] [Mark RPC semantic conventions as stable](https://github.com/open-telemetry/semantic-conventions/pull/4246)
