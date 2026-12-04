## Meeting Notes

### Attendees
- Ruediger Schulze (IBM)
- Matt Hostrom (BMC)

### Agenda
- The POC in #20 has been split into 37 pull requests, #43–#80 (#66 is a Renovate PR). Each one is based on `main`, passes CI on its own, and most keep the hand-written part around 500 lines.
- All 13 of @pellared's review comments are fixed in them; see the [reply on #20](https://github.com/open-telemetry/semantic-conventions-mainframe/pull/20#issuecomment-6970587058).
- #47 Virtualization entities I: please start here. It sets the identity scheme, and 27 pull requests build on it.
- #43 Tooling: Weaver 0.25.0, semconv 1.44.0, docs templates (19 depend on it)
- #46 Rename `mainframe.lpar.name` → `mainframe.partition.name`
- #44 Housekeeping
- #45 Reference stack · #67 CONTRIBUTING: authoring rules
- Opleano - ZVDT - Get a z/OS instance from the TAC
