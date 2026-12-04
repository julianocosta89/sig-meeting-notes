## Meeting Notes

### Attendees
- Jonathan Halliday (IBM)
- [Florian Lehner](mailto:florian.lehner@datadoghq.com)(Datadog)
- [Felix Geisendörfer](mailto:felix.geisendoerfer@datadoghq.com) (Datadog)
- Josh Bonczkowski (New Relic)
- Roger Coll (Grafana Labs)
- [Nayef Ghattas](mailto:nayef.ghattas@datadoghq.com) (Datadog)
- Vinay (New Relic)
- Aravind (New Relic)

### Agenda
- Review action items:
  - Felix:  `time_unix_nano` needs clarification in the proto if this is start or end of collection
    - Felix: No updates yet, but will work on it shortly.
  - Felix: Refine the [problem statement](https://docs.google.com/document/d/1joZH-S1-ncTWtEk6CfaKJwFo8hyZtDGQQseRGeCMVqw/edit?tab=t.0) for period type handling into a proposal and action plan. See details [here](#bookmark=id.8jjiruke6z2u).
    - Felix: No updates yet, but will work on it shortly.
  - Jonathan: [payload change](https://github.com/open-telemetry/opentelemetry-proto/pull/786) (#786) updated - now that we have versioning (#857) the breaking change is ok. Awaiting review. Note we don’t have semconv for original profiling formats, only for frame types. See [issue](https://github.com/open-telemetry/opentelemetry-proto/issues/555). That won’t hold up this change, mostly format is inferred from file name.
    - 🚨Needs Reviews.
- Josh Bonczkowski
  - From New Relic’s APM Plus Org.
  - Working on Profiling, will add support for consuming the profiling OTLP data.
  - Working with Vinay and Aravind
- Java Serviceability Meetup
  - Jonathan: Anybody presenting on OTel?
  - Felix: I wasn’t planning yet.
  - Jonathan: I might be on vacation.
- Resource attributes
  - Boris Marinov: Resource attributes are not seen in most frontends. I can filter by attributes, but I can’t see the data usually. Is this related to storage?
  - Felix: Datadog splits payloads by resource and shows the individual attributes in the profile list view.
  - Nayef: The flame graph aggregation doesn’t show them by default.
  - Felix: We can also filter in the left panel (facet explorer).
  - Nayef: Splitting the flame graph by all resource attributes would get messy.
  - Boris: “Group by” for different attributes might make sense.
