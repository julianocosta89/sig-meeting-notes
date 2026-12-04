## Meeting Notes

### Attendees
- Hanson Ho (Embrace)
- Jamie Lynch (Embrace)
- Jason (Splunk)
- Leonardo (Amazon)
- Grace Lim (Amazon)
- Dan Gomez Blanco (New Relic)

### Agenda
- [Jamie] Kotlin API/SDK donation proposal
- [Leonardo] Performance SLAs for instrumentation itself? App startup latency, memory, cpu, etc
  - Should there be SLAs for these types of things?
  - Questions from customers about their app SLA for additional incremental latency
  - Jason’s paper on overhead: [https://community.splunk.com/oqeym24965/attachments/oqeym24965/ProductNewsAnnostrumentation%20Overhead.pdf](https://community.splunk.com/oqeym24965/attachments/oqeym24965/ProductNewsAnnouncements/293/1/How%20to%20Think%20About%20Instrumentation%20Overhead.pdf) [uncements/293/1/How%20to%20Think%20About%20In](https://community.splunk.com/oqeym24965/attachments/oqeym24965/ProductNewsAnnouncements/293/1/How%20to%20Think%20About%20Instrumentation%20Overhead.pdf)
      - [https://www.youtube.com/watch?v=fvmzAX_ZyvM](https://www.youtube.com/watch?v=fvmzAX_ZyvM)
- [Leonardo] Client tracing (again!) -- use trace linking to organize spans in a session (avoiding the need for long-running span)
  - Want to visualize session-based traces in a generic way
- Existing SpanLink UI support is rooted in usage in distributed tracing, i.e. causal \relationships between spans
  - SpanLinks don’t account for logs/events
  - Hanson propose for Leonardo to test out the implementation to see how well it works, as the option of waiting for something to spring up in the OSS world to visualize this is probably not satisfactory
- [Dan] OpenTelemetry roadmap (WIP) and status of client-side project
  - [https://github.com/orgs/open-telemetry/projects/158](https://github.com/orgs/open-telemetry/projects/158)
  - Rescoping the efforts of this SIG to smaller project? How would this work?
      - New guidance in the project management doc about starting projects within SIGs [https://github.com/open-telemetry/community/blob/main/project-management.md](https://github.com/open-telemetry/community/blob/main/project-management.md)
- [Grace] Where should we define semantic conventions for screen loads and app launch spans? Specific per platform (android, iOS, browser) or for all apps? Screen lifecycle event vs. span.
