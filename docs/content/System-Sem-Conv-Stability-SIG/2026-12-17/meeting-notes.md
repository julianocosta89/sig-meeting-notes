## Meeting Notes

### Attendees
- Pablo
- Braydon
- Christos
- Donal

### Agenda
- [Donal] System metrics promotion to RC: [https://github.com/open-telemetry/semantic-conventions/pull/4366](https://github.com/open-telemetry/semantic-conventions/pull/4366)
- [Donal] Hostmetrics top level config errors PR:
  - [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/54491](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/54491)
- [Igor (won’t attend)] mounted machine-id detection in the system detector
  - [https://github.com/open-telemetry/semantic-conventions/issues/4437#issuecomment-7734606453](https://github.com/open-telemetry/semantic-conventions/issues/4437#issuecomment-7734606453)
- [Pablo] Deciding which scrapers are beta vs stable
  - Discussed what mechanism we can use for subcomponent stability; for now we can rely on a single feature gate per component
  - Decide which subcomponents we want to put as stable
  - List of hostmetrics scrapers
    - Stable
      - cpu
      - disk
      - filesystem
      - load
      - memory
      - network
      - paging
      - processes
      - process
      - system
    - Beta
      - hardware
      - nfs
- [Bharat] Review request to address two small bug fixes: #[53844](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/53844) (filesystem scraper autofs duplicates) and #[53869](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/53869) (nfsscraper nfs.operation.name Linux 4.19–7.3 mapping)
