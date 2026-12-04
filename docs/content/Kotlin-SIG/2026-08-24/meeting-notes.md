## Meeting Notes

### Attendees
- Jamie (Embrace)
- Viorel (Kobudei)
- Jason (Splunk)
- Ilia Liferov

### Agenda
- [Jamie] Release this week
  - Aim for mid-week, nothing specific to gate on
  - Jamie can release
- [Jamie] continue with API stabilization discussions
  - Default propagation behavior discussion: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/851](https://github.com/open-telemetry/opentelemetry-kotlin/issues/851)
    - Action: Jamie sketch out interface/module design for approach for built-in propagators etc in API (or separate module)
    - Action: Carlos ask spec SIG about concept of global propagators
  - Partial change: altered the default propagators for the SDK: [https://github.com/open-telemetry/opentelemetry-kotlin/pull/971](https://github.com/open-telemetry/opentelemetry-kotlin/pull/971)
    - Action: check spec for defaults and comment on PR
- Finishing up PRs for [JSON Encoding](https://github.com/open-telemetry/opentelemetry-kotlin/pull/688) / [File Export](https://github.com/open-telemetry/opentelemetry-kotlin/pull/689)
  - Serializing to string ok for now due to constraints of kotlinx.serialization, and holding end-result in memory anyway
  - [https://github.com/fab1an/kotlin-json-stream](https://github.com/fab1an/kotlin-json-stream)
- [Ilia] FYI working on “Improve OTLP serialization attempts” [https://github.com/open-telemetry/opentelemetry-kotlin/issues/796](https://github.com/open-telemetry/opentelemetry-kotlin/issues/796)
  - Action: Ilia open issue around gzip
  - Trade-off not clear so let’s leave this alone for now
