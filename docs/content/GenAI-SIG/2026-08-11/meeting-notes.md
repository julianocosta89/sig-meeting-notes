## Meeting Notes

### Attendees
- Trask Stalnaker (Microsoft)
- Josh Bonczkowski (New Relic)
- Shuwen Pan (Cisco)
- Aaron Abbott (Google)
- Liudmila Molkova (Google)
- Pranav Sharma (Google)
- Dat Ngo (Arize AI)
- Ted Young (Grafana Labs)
- Ankit Singhal (Microsoft)
- Habiba Mohamed (Microsoft)
- Josh Winerman (Cisco/Splunk)
- Nida Hasan (Salesforce)
- Keith Decker (Cisco/Splunk)
- Nikhil Chitlur Navakiran (Microsoft)

### Agenda
- [Liudmila] Time to release python libs.
  - Align versions to each other
  - Currently slightly misaligned
  - Some are 1.0.0 and some are 1.1
  - Align at 1.1
  - Release this week
- [Liudmila] Usage attributes (breaking down usage metrics PR) - [https://github.com/open-telemetry/semantic-conventions-genai/pull/440](https://github.com/open-telemetry/semantic-conventions-genai/pull/440)
- [Ankit] [Realtime voice model Inference by singankit · Pull Request #394 · open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai/pull/394)
  - Research on Google Gemini Live vs OpenAI Realtime [Designing Voice Agents in OpenTelemetry](https://docs.google.com/document/d/1JNYPFEijPVhZfdBZLHEllpo7iRwr8ImsEYb-gSm5VWA/edit?tab=t.0#heading=h.g586yaqw8riz)
  - [Open Questions: Voice Agents](https://docs.google.com/document/d/1_Jq4-En18K2fx5QLULkjrx2pugxV9ldZ0laNaH_KVlw/edit?usp=sharing)
- [Pranav] JS/TS GenAI Instrumentation contributions
  - [Migrating OpenInference JS instrumentations into OpenTelemetry JS Contrib](https://docs.google.com/document/d/1943Kiu8yuzBDLYRbsZ-HWyIf80D2cxraouB3srH1wyc/edit?tab=t.0#heading=h.f85dyh0ln78)
  - Something similar to python’s genai utils
  - Conformance tests - from the get go
  - Follow along: [https://github.com/open-telemetry/semantic-conventions-conformance](https://github.com/open-telemetry/semantic-conventions-conformance)
- [Nikhilc] [Multi Agent Interaction Tracing Proposal](https://gist.github.com/nikhilNava/2d1ccebe81bed038b9bc5d32999f359e)
  - [https://github.com/open-telemetry/semantic-conventions-genai/pull/447](https://github.com/open-telemetry/semantic-conventions-genai/pull/447)
