## Meeting Notes

### Attendees
- Jared Freeze (Palo Alto Networks)
- David Luna (Elastic)
- Jackson Weber (Microsoft)
- Marylia (Grafana Labs)
- Hector Hernandez (Microsoft)
- Matt Wear (Dash0)
- Raphaël Thériault (SolarWinds)
- Pranav Sharma (Google)

### Agenda
- Feel free to add your topics below ↙️ 🙂
- [trent] The core repo jumped from typescript 5.2.2 -> 5.7.2 ([https://github.com/open-telemetry/opentelemetry-js/pull/7350](https://github.com/open-telemetry/opentelemetry-js/pull/7350)). The *contrib* repo is still on 5.0.4. What pain, if any, do we anticipate from bumping contrib to 5.7.2? (Updating the renovate config in the contrib repo to somewhat match the config from core would be nice.)
  - General agreement that updating contrib to typescript 5.7.2 should be fine.
- [trent] Thoughts on, if feasible, not considering a package-lock change as significant for running TAV tests? [Slack Q.](https://cloud-native.slack.com/archives/C08T7MZTV8W/p1796333577912709)
  - No objections to this.
- [marc] q: is changing output from json-schema-to-typescript likely to become a problem for public API stability in the future?
  - I was wondering if [https://github.com/open-telemetry/opentelemetry-js/pull/7360](https://github.com/open-telemetry/opentelemetry-js/pull/7360) is safe to merge.
  - [Trent] will open an issue to have lint check that the generated types don’t change.  Opened: [https://github.com/open-telemetry/opentelemetry-js/issues/7452](https://github.com/open-telemetry/opentelemetry-js/issues/7452)
- [marc] following up on [https://github.com/open-telemetry/opentelemetry-js/issues/7392](https://github.com/open-telemetry/opentelemetry-js/issues/7392)
  - This changes behavior, but I think it may be okay to do if we communicate it accordingly
  - [Trent] We generally agreed we should probably do this, but some trepidation.
    - Likely the default ALS context-manager should be enabled in this “disabled” mode. That has runtime overhead.
    - Marc mentioned perhaps documenting alternative ways a user could configure the old behaviour.  One issue there is there is no config envvar or declarative config schema for controlling the *context manager*. Perhaps the “equivalent” is to just not start the SDK at all, but that requires the user to make code/config changes beyond just an envvar.
- [marc] [https://github.com/open-telemetry/opentelemetry-js/pull/7425](https://github.com/open-telemetry/opentelemetry-js/pull/7425) will add support for `Symbol`s as exceptions.
  - Any objections to just stringifying it? (this may end up being behavior that end-users will rely on in queries etc.).
- [raph] LangChain instrumentation is not published to npm [https://github.com/open-telemetry/opentelemetry-js-contrib/issues/3861](https://github.com/open-telemetry/opentelemetry-js-contrib/issues/3861)
  - Jackson: one more PR coming, then we can start publishing it
- [raph] `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` is handled inconsistently, any opposition to standardising it ?
  - openai-agents expects a boolean
  - openai / langchain expect span_only / none
  - The spec defines a different variable entirely [https://github.com/open-telemetry/semantic-conventions-genai/pull/543](https://github.com/open-telemetry/semantic-conventions-genai/pull/543)
- [Pranav] Request for maintainer review: [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3928](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3928)
  - The PR touches files outside the instrumentation package as well - requiring a maintainer review before it can be merged.
- [mwear] Declarative config general tracking: [https://github.com/open-telemetry/opentelemetry-js/pull/7442](https://github.com/open-telemetry/opentelemetry-js/pull/7442)
- [marc] at the end of the meeting as this is likely only interesting to maintainers:
  - [https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3969](https://github.com/open-telemetry/opentelemetry-js-contrib/pull/3969)
  - A few thoughts:
    - The workflow name is part of the OIDC config - do we know if it would use the parent workflow name? (looking to avoid having to manually change all configs in npm :D)
- [Untriaged bugs](https://github.com/open-telemetry/opentelemetry-js/issues?q=is%3Aissue+is%3Aopen+label%3Atriage+label%3Abug+-label%3Apriority%3Ap1++-label%3Apriority%3Ap2++-label%3Apriority%3Ap3++-label%3Apriority%3Ap4+)
- [Untriaged contrib bugs](https://github.com/open-telemetry/opentelemetry-js-contrib/issues?q=is%3Aissue+is%3Aopen+label%3Atriage%2Cbug+-label%3Apriority%3Ap1++-label%3Apriority%3Ap2++-label%3Apriority%3Ap3++-label%3Apriority%3Ap4)
- [Old Contrib PR Triage](https://github.com/open-telemetry/opentelemetry-js-contrib/pulls?q=is%3Apr+is%3Aopen+sort%3Acreated-asc)
- [Old Core PR Triage](https://github.com/open-telemetry/opentelemetry-js/pulls?q=is%3Apr+is%3Aopen+sort%3Acreated-asc)
