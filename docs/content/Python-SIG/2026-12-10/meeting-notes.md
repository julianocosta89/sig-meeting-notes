## Meeting Notes

### Attendees
- Tammy Baylis (SolarWinds)
- Riccardo Magliocchetti (Elastic)
- Diego Hurtado (Dash0)
- Lukas Hering (Oracle)
- Emídio (Independent)

### Agenda
- Riccardo: basic http weaver tests [https://github.com/open-telemetry/opentelemetry-python-contrib/compare/main...xrmx:opentelemetry-python-contrib:weaver-e2e-tests-scenarios?expand=1](https://github.com/open-telemetry/opentelemetry-python-contrib/compare/main...xrmx:opentelemetry-python-contrib:weaver-e2e-tests-scenarios?expand=1)
  - Spotted issues:
    - [https://github.com/open-telemetry/opentelemetry-python/pull/6045](https://github.com/open-telemetry/opentelemetry-python/pull/6045) deprecated and wrong type attribute
    - [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5453](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5453) omit http.route if not available instead of empty string
    - [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5114](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5114) (already reported)
    - [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5335](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5335) (already reported)
- [aaron] [https://github.com/open-telemetry/opentelemetry-python-contrib/issues/5426](https://github.com/open-telemetry/opentelemetry-python-contrib/issues/5426)
  - [https://opentelemetry.io/docs/specs/semconv/registry/attributes/url/](https://opentelemetry.io/docs/specs/semconv/registry/attributes/url/)
  - [https://opentelemetry.io/docs/specs/semconv/exceptions/](https://opentelemetry.io/docs/specs/semconv/exceptions/)
  - [https://github.com/open-telemetry/semantic-conventions/pull/971](https://github.com/open-telemetry/semantic-conventions/pull/971)
  - Python is the only language to capture exceptions by default – stop this? (breaking)
  - Python redaction processor?
    - PRs for config support: [https://github.com/open-telemetry/opentelemetry-python/pull/5922](https://github.com/open-telemetry/opentelemetry-python/pull/5922) , [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5327](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5327)
