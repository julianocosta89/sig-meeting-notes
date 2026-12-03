## Meeting Notes

### Attendees
- David Luna (Elastic)
- Trent Mick (Elastic)
- Jackson Weber (Microsoft)
- Marylia (Grafana Labs)
- Jamie Danielson (Ollygarden)
- Matt Wear (Dash0)
- Pranav Sharma (Google)
- Jared Freeze (Palo Alto Networks)
- Raphaël Thériault (SolarWinds)
- Kushagar garg (Nirmata)

### Agenda
- **Feel free to add your topics below ↙️ 🙂**
- [marylia] Feedback from merged PRs for first contributors
  - Replies: 8
  - Avg Score: 4.5/5
  - Feedback: Good experience in general, but recurrent comments about reviewing time taking too long, saying that external contributors are not being valued.
  - Suggestions: automate the changelog generation; add documentation on running the browser and web worker test suites locally, so contributors can catch cross-environment test issues before pushing to CI
- Ideas:
  - Update quick-start to include “npm run test:browser”
  - Add AGENTS.md that links to relevant docs/sections (jamie)
  - Updates test command to include browser(et al) tests
- [david] export MultiSpanProcessor from sdk-trace?
  - Useful for creating customized trace processing pipelines
  - Consensus: should be fine. Yes. Maybe just not the class itself. Like createCompositeSpanProcessor (similar to createCompositeSampler)
  - Looks like spec supplementary guidance describes for logs “IsolatedProcessor composes multiple processors so that they are isolated.” [https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/logs/supplementary-guidelines.md#isolating](https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/logs/supplementary-guidelines.md#isolating)
- [pranav] [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3950](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3950)
- [Untriaged bugs](https://github.com/open-telemetry/opentelemetry-js/issues?q=is%3Aissue+is%3Aopen+label%3Atriage+label%3Abug+-label%3Apriority%3Ap1++-label%3Apriority%3Ap2++-label%3Apriority%3Ap3++-label%3Apriority%3Ap4+)
- [Untriaged contrib bugs](https://github.com/open-telemetry/opentelemetry-js-contrib/issues?q=is%3Aissue+is%3Aopen+label%3Atriage%2Cbug+-label%3Apriority%3Ap1++-label%3Apriority%3Ap2++-label%3Apriority%3Ap3++-label%3Apriority%3Ap4)
- [Old Contrib PR Triage](https://github.com/open-telemetry/opentelemetry-js-contrib/pulls?q=is%3Apr+is%3Aopen+sort%3Acreated-asc)
- [Old Core PR Triage](https://github.com/open-telemetry/opentelemetry-js/pulls?q=is%3Apr+is%3Aopen+sort%3Acreated-asc)
