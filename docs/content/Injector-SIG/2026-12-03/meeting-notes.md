## Meeting Notes

### Attendees
- Jacob Aronoff (Cribl)
- Bastian Krol (Dash0)
- Jack Berg (Grafana Labs)

### Agenda
- **Runtime detection and minimum version detection:** [https://cloud-native.slack.com/archives/C09025GKPAL/p1795690693292219](https://cloud-native.slack.com/archives/C09025GKPAL/p1795690693292219)
  - Should we add runtime detection for all runtimes (e.g. Ruby, Python, later PHP) as well?
    - Agreement: Yes, and we should also try to go to some lengths to detect edge cases, because silently not instrumenting something is also a problematic failure mode. However, it’s fine to draw the line at some point, and then the default should be “we don’t know which runtime this is, hence we don’t inject.”
  - Should runtime detection be opt-in or opt-out. What is the default mode: “Always Inject” or “Only inject when runtime has been detected”?
    - Not discussed
  - Should runtime detection be coupled to the minimum version detection, and how?
    - Not discussed
  - What is the configuration surface for this? Global on/off switch for runtime detection? One switch per runtime?
  - task: create GH issues for remaining runtimes once we have a consensus
  - [jack] Aspire to detect runtimes, and regroup if we encounter a real technical challenge to detection
  - [jack] Should aspire to detect all the flavors of applications which are proper candidates for injection, but recognize that there are edge cases (unknown unknowns) which we can incrementally add support for as we encounter them and get issue reports. In the interim, edge cases can be addressed via injector escape hatch configuration.
- Injectable distribution entries in spec compliance matrix ([https://github.com/open-telemetry/opentelemetry-specification/pull/5437](https://github.com/open-telemetry/opentelemetry-specification/pull/5437))
  - Q: all SDKs are listed with status - ? (Bastian)
- Node.js runtime detection leaves niche edge cases uninstrumented, is that a reasonable tradeoff (Bastian) - see [here](https://github.com/basti1302/opentelemetry-injector/blob/detect-nodejs/.chloggen/nodejs-runtime-detection.yaml#L16-L20)
