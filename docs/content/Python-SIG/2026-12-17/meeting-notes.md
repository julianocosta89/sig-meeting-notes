## Meeting Notes

### Attendees
- Riccardo Magliocchetti (Elastic)
- Tammy Baylis (SolarWinds)
- Dylan Russell
- Liudmila Molkova (Google)
- Gaurav Ramnani (InterSystems)
- G Yuvaraj
- Emídio (Independent)
- Aaron Abbott (Google)
- Sajid Ali
- Pablo Collins (Splunk/Cisco)

### Agenda
- Riccardo: 1.46.2 is out!
- Riccardo: workflow for getting genai instrumentation knowledge to bootstrap [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5483](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5483)
- Gaurav: Would using https://agentscan.tools/ in CI help with improving signal:noise ratio around AI / automated contributions?
  - Maybe a suggestion for [https://github.com/open-telemetry/shared-workflows](https://github.com/open-telemetry/shared-workflows)
- [Liudmila] OpenAI-v2 deprecation continued - [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5260](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5260).
  - Disable experimental path
  - Remove dependency on util-genai
  - Deprecate API with warning
  - Back-off when new instrumentation is installed.
  - Works nicely with [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5483](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5483), consistent with bedrock [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5266](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5266)
  - Ready to go?
  - Please review [https://github.com/open-telemetry/opentelemetry-python-genai/pull/1016](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1016) – merge before Python contrib release
- Dylan: Discuss common otel context problems / ergonomics…
  - [https://github.com/open-telemetry/opentelemetry-python/pull/6072](https://github.com/open-telemetry/opentelemetry-python/pull/6072)
  - [https://github.com/open-telemetry/opentelemetry-python/pull/6080](https://github.com/open-telemetry/opentelemetry-python/pull/6080)
  - Related issue: [https://github.com/open-telemetry/opentelemetry-python/issues/2606](https://github.com/open-telemetry/opentelemetry-python/issues/2606)
  - wrapt?
  - [https://pydantic.dev/docs/logfire/reference/generators/](https://pydantic.dev/docs/logfire/reference/generators/)
      - Sajid: I have a couple of docs questions:
  - - When working on getting the automodule docs for `opentelemetry-configuration`, local docs builds raise errors and sphinx is configured to treat warnings as errors that prevent local builds. Given that typechecks run as part of the CI, does the docs build need a bugfix or is this a known error that is to be neglected? Same issue occurs on the contrib repo as well.
  - - The contrib docs site is bit harder to navigate with the default theme, would it be acceptable to use the same layout/theme as pip does (for reference this is now a nested ToC appears in pip: https://pip.pypa.io/en/stable/development/architecture/package-finding/)
