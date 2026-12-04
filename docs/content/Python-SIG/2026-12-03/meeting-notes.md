## Meeting Notes

### Attendees
- Riccardo Magliocchetti (Elastic)
- Lukas Hering (Oracle)
- Dylan Russell
- Leighton Chen (Microsoft)
- Hector Hernandez (Microsoft)
- Aaron
- Pablo Collins (Cisco)
- Sajid Ali
- Josh Winerman (Cisco)

### Agenda
- Riccardo: declarative configuration issues
  - provide a way for downstream distribution to update exporter configurations
- opentelemetry-instrument activates instrumentors explicitly disabled in declarative config, solve this with config provider? [https://github.com/open-telemetry/opentelemetry-python-contrib/issues/5375](https://github.com/open-telemetry/opentelemetry-python-contrib/issues/5375)
- Hopefully 1.46.0 tomorrow or early next week
- [Lukas]: Logs stabilization PRs merged [https://github.com/orgs/open-telemetry/projects/123](https://github.com/orgs/open-telemetry/projects/123)
  - - [aaron] [https://github.com/open-telemetry/opentelemetry-python/issues/5996](https://github.com/open-telemetry/opentelemetry-python/issues/5996), Aaron will open a PR for the timeout args
- [Liudmila] Review / merge span type? [https://github.com/open-telemetry/opentelemetry-python/pull/5819](https://github.com/open-telemetry/opentelemetry-python/pull/5819)
- [Liudmila] OpenAI-v2 deprecation - ready to merge ? [https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5262](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5262)
  - - Leighton will take a look
  - - Dylan can take over Diego one
  - - Sajid: [https://blog.github.com/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/](https://blog.github.com/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/)
