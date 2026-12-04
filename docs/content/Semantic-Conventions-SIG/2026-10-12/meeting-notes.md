## Meeting Notes

### Attendees
- Christophe
- [Daniel Dyla](mailto:dyladan@gmail.com)
- Armin Ruech (Dynatrace)
- Liudmila

### Agenda
- [Christophe] How to define metrics
- [Liudmila] v2 migration
  - Entities:
    - Trivial (no renames, no concerns):
      - [https://github.com/open-telemetry/semantic-conventions/pull/4194](https://github.com/open-telemetry/semantic-conventions/pull/4194)
      - [https://github.com/open-telemetry/semantic-conventions/pull/4193](https://github.com/open-telemetry/semantic-conventions/pull/4193)
      - [https://github.com/open-telemetry/semantic-conventions/pull/4191](https://github.com/open-telemetry/semantic-conventions/pull/4191)
    - Less trivial
      - zOS https://github.com/open-telemetry/semantic-conventions/pull/4174
    - Rename
      - https://github.com/open-telemetry/semantic-conventions/pull/4169
      - GCP https://github.com/open-telemetry/semantic-conventions/pull/4173
    - Convert to attribute group
      - Device https://github.com/open-telemetry/semantic-conventions/pull/4166
      - Browser
      - Possibly aws.log
      - Android https://github.com/open-telemetry/semantic-conventions/pull/4168
  - Weaver config suppression for policies [https://github.com/open-telemetry/weaver/pull/1820](https://github.com/open-telemetry/weaver/pull/1820)
- [jsuereth] Weaver v2 Syntax Breakage incoming - Entities
  - Identity no longer has requirement_level
- [Christophe] [https://github.com/open-telemetry/semantic-conventions/issues/4117](https://github.com/open-telemetry/semantic-conventions/issues/4117)
