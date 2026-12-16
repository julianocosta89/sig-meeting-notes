## Meeting Notes

### Attendees
- Robert Pająk (Splunk)
- Jack Berg (Grafana Labs)
- Jason (Splunk)
- cleverchuk(Solarwinds)
- Liudmila Molkova (Google)
- David Ashpole (Google)
- Matt Wear (Dash0)
- Armin Ruech (Dynatrace)
- Josh MacDonald (Microsoft)
- Jay DeLuca (Grafana Labs)

### Agenda
- [Jason, 7.5 min+] Everyone’s favorite topic: SPAN EVENTS
  - TL;DR - Should Kotlin implement the Span.addEvent() API?
  - [The OTEP](https://github.com/open-telemetry/opentelemetry-specification/blob/fd43145dde7e5192ebc59a20992d98a3e6af5553/oteps/4430-span-event-api-deprecation-plan.md#in-the-specification) from a year and a half ago mentions that it should be marked deprecated in the spec, but [it isn’t yet deprecated in the spec](https://github.com/open-telemetry/opentelemetry-specification/blob/fd43145dde7e5192ebc59a20992d98a3e6af5553/specification/trace/api.md#add-events).
    - is this maybe still being worked on?
  - Implementing something which should be (imminently?) deprecated seems silly.
  - What should/could we do to make this clearer for other implementations?
  - [Robert] After I gathered some feedback and talked with different people I am no longer confident deprecating would be a good thing for our ecosystem. See [https://github.com/open-telemetry/community/issues/3312](https://github.com/open-telemetry/community/issues/3312). There are some valid use cases where users may still prefer using Span Events over Events (log based). I think we should just focus on favoring Events over Span Events e.g. I think this is already true for semantic conventions. Maybe in the spec we could consider making *span.AddEvent* and *span.RecordException* as OPTIONAL (and not mandatory per spec) instead of deprecating and add also add some notice what can be used instead; e.g. creating events instead of calling *span.AddEven*t and finishing span with error and follow [Recording errors on spans](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/recording-errors.md#recording-errors-on-spans) instead of *span.RecordException*. In my opinion, this would be less aggressive than deprecating, especially that we agreed that span events will remain in the Trace Data Model.
  - Consensus: It's fine for Kotlin to leave it out until it's needed. It can always be added later.
  - TODO: (Liudmila) Collect context on what needs to happen before we can deprecate Span Events
- [Robert, 3 min] Review [Remove the deprecated Zipkin exporter specification #5514](https://github.com/open-telemetry/opentelemetry-specification/pull/5514)
- [cleverchuk] Review [https://github.com/open-telemetry/opentelemetry-specification/pull/5415](https://github.com/open-telemetry/opentelemetry-specification/pull/5415)
