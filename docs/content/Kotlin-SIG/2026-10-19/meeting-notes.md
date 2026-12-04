## Meeting Notes

### Attendees
- Jamie (Embrace)
- Jason (Splunk)
- Hanson Ho (Embrace)
- Rafael (OLX)
- Viorel (Kobudei)

### Agenda
- [Jamie] Contribfest label so far: [https://github.com/open-telemetry/opentelemetry-kotlin/issues?q=is%3Aissue+state%3Aopen+label%3Acontribfest](https://github.com/open-telemetry/opentelemetry-kotlin/issues?q=is%3Aissue+state%3Aopen+label%3Acontribfest)
  - Aim to add a few more issues, potentially simpler ones?
- [Jamie] Propagation update: created a PR stack with some changes [https://github.com/open-telemetry/opentelemetry-kotlin/pull/1254](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1254)
- [Jamie] Linux support: [https://github.com/open-telemetry/opentelemetry-kotlin/issues/1234](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1234)
  - Support for Linux feels good natural fit
  - Check maintenance burden from CI etc?
  - Reserve right to turn off if not used etc
  - Create guide for adding new targets with steps, and also document levels of support
  - Do we run all platforms on CI? Not yet
    - Consider nightly job for tvOS etc
    - Track issues for any targets that don’t have CI coverage
- [Viorel] File Export Feature: [PR](https://github.com/open-telemetry/opentelemetry-kotlin/pull/689) is ready to be merged
  - Action: Jamie review
- [Rafael] PR approved but not merged yet
  - Action: merge 1269
