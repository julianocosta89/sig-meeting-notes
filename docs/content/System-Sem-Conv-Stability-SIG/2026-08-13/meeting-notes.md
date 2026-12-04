## Meeting Notes

### Attendees
- Dónal O’Sullivan (Elastic)
- Braydon Kains (Google)

### Agenda
- [Dónal] Process scraper RC adoption, feature gate is on the process scraper in the PR, this should probably be at the receiver level?
  - One global hostmetrics feature gate should be used along with granular feature gates per scraper
    - We need the global one first and the granular one needed.
    - Hostmetrics.semconv
    - Hostmetrics.process.semconv
  - Leave feature gate per scraper, we will need granularity.
- [Dónal] Which namespace can we move to RC next? System?
  - Host entity needs to be stabilized.
  - Take inventory of metrics we have in semantic conventions and are not in hostmetrics.
    - Create Github issue for this
