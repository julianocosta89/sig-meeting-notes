## Meeting Notes

### Attendees
- Robert Pająk (Splunk)
- Jason (Splunk)
- Jack Berg (Grafana Labs)
- David Ashpole (Google)
- Tyler Benson (ServiceNow)
- Reiley Yang (Microsoft)
- Bob Strecansky (Intuit)
- [Florian Lehner](mailto:florian.lehner@elastic.co) (Elastic)
- Liudmila Molkova (Google)
- Matt Wear (Dash0)
- Daniel Dyla (Dynatrace)
- Michele Mancioppi (Dash0)
- Josh MacDonald (Microsoft)
- Carlos Alberto Cortez (Dash0)
- Martin Kuba (Grafana Labs)
- Trent Mick (Elastic)
- Aaron Abbott (Google)
- Jay DeLuca (Grafana Labs)
- Tyler Yahn (Splunk)
- Armin Ruech (Dynatrace)

### Agenda
- [Tigran - can’t attend, 1 min] Please review trace data model doc: [https://github.com/open-telemetry/opentelemetry-specification/pull/5238](https://github.com/open-telemetry/opentelemetry-specification/pull/5238)
- [Josh / Dan, 15 min] SchemaURL behavior w/ Entities - [https://github.com/open-telemetry/opentelemetry-specification/pull/5147](https://github.com/open-telemetry/opentelemetry-specification/pull/5147)
  - bug in schema url [https://github.com/open-telemetry/opentelemetry-specification/issues/3361](https://github.com/open-telemetry/opentelemetry-specification/issues/3361)
  - We have two options:
    - allow merge (which wasn’t allowed previously)
    - get rid off the schema URL to align with the Entity SIG vision
- [Robert, 1 min] Last call to review [https://github.com/open-telemetry/opentelemetry-specification/pull/5235](https://github.com/open-telemetry/opentelemetry-specification/pull/5235)
- [Robert, 5 min] Proposing to merge [https://github.com/open-telemetry/opentelemetry-specification/pull/5186](https://github.com/open-telemetry/opentelemetry-specification/pull/5186)
  - Jack Berg has a prototype which was closed [https://github.com/open-telemetry/opentelemetry-java/pull/8656](https://github.com/open-telemetry/opentelemetry-java/pull/8656). The spec change is good based on the learnings from the prototype.
- [Martin, 15 min] Browser SIG update
  - [status update doc](https://docs.google.com/document/d/1hTowNFH6l6VcZlLWTV0VcAyhe3xSuILmPisZZ6gdCRg/edit?tab=t.0)
  - [Josh S] Compared to the previous multi-resource entity OTEP - It looks like you're attaching an entity to "context" and pulling that in via processor.  Having this as an SDK feature for any event-based signal to be able to target a Resource that isn't the SDK-default, similar to the previous OTEP, but an expansion that allows similar behavior via context scoped entities. Would be happy to partner with you or help with that.
- [Liudmila, 2 min] restarting SIG updates [https://docs.google.com/document/d/1pdvPeKjA8v8w_fGKAN68JjWBmVJtPCpqdi9IZrd6eEo/edit?tab=t.nqwlftsrgoay](https://docs.google.com/document/d/1pdvPeKjA8v8w_fGKAN68JjWBmVJtPCpqdi9IZrd6eEo/edit?tab=t.nqwlftsrgoay)
  - Proposal: every time when a new SIG starts, the maintainers will come to this meeting, introduce themselves, give folks an overview of the project vision/scope/goal/etc. Similar updates can be considered when a SIG reaches significant milestones.
  - To provide feedback, please comment on the doc/tab or reach out to Liudmila directly.
- [Dashpole, 2 min] Composable views update:
  - [https://github.com/open-telemetry/opentelemetry-specification/pull/5173](https://github.com/open-telemetry/opentelemetry-specification/pull/5173)
  - One change: first wins -> last wins
  - Planning to merge by the end of the week.
- [Liudmila] Span type OTEP is ready for review [https://github.com/open-telemetry/opentelemetry-specification/pull/5233](https://github.com/open-telemetry/opentelemetry-specification/pull/5233)
