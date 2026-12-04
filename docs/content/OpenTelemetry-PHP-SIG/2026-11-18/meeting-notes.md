## Meeting Notes

### Attendees
- **Brett McBride**
- **Chris Lightfoot-Wild**
- **Pawel Filipczak**

### Agenda
- [BM] tagged new versions of everything in core
- [BM] [security vulnerability](https://github.com/open-telemetry/opentelemetry-php/security/advisories/GHSA-fc6f-cp96-6g5w) fixed, released as SDK 1.16.1
- [BM] a lot of dev-tools work to enable release dashboards, eventually release automation (not quite ready as of 2026/11/18)
- [BM] packagist has a maintainers API now
- [CLW] SemConv 1.45 package caused some breakages
  - [https://github.com/open-telemetry/opentelemetry-php-contrib/pull/772](https://github.com/open-telemetry/opentelemetry-php-contrib/pull/772)
  - (action) BM to check what other SIGs do. Can weaver add deprecation for a release or two? (update: weaver provides them, I will release 1.45.1 with all deprecations - DONE)
- [CLW] HttpConfigProvider vs contrib - how do they work together? (action: BM)
- [TB] Can we move SIG back 15 minutes. (action: yes, BM to do this: DONE)
- [BM] (action: make CLW and PF maintainers: DONE)
