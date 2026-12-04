## Meeting Notes

### Attendees
- David Ashpole (Google)
- Jacob Aronoff (Tero)
- Isha Bhaedwaj (Devtron)

### Agenda
- Policies initial spec: [https://github.com/open-telemetry/opentelemetry-proto/pull/865](https://github.com/open-telemetry/opentelemetry-proto/pull/865)
  - [dashpole] Regex vs. Glob for matchers
    - *I would recommend against regex, for cross-language SDKs, using an engine that supports re2 syntax can be difficult. Declarative configuration uses glob syntax for this reason and I think fits better for an SDK concern. It's unfortunate but the reality.*
    - [https://github.com/jaronoff97/opentelemetry-proto/pull/2](https://github.com/jaronoff97/opentelemetry-proto/pull/2)
    - **Consensus**: We want to support both glob and re2, with re2 being optional.
    - AI: We need to define how optional fields are handled in the spec.
  - [dashpole] Head Sampling vs. Tail Sampling for TraceSamplingPolicy
    - *Changing the trace sampling percentage. This is covered by this spec, but not fully implementable in SDKs as defined, though a subset is. The SDK design has sampling decision at span creation and many of the fields the spec here permits matching on are not available at span creation (eg span status, message, events, etc).*
    - [https://github.com/jaronoff97/opentelemetry-proto/pull/7](https://github.com/jaronoff97/opentelemetry-proto/pull/7)
    - AI: For consistent probability sampling, can it only be applied as head sampling?
  - **Deferred**: [dashpole] Enabling / Controlling Telemetry
    - *Turning individual instrumentations or all instrumentations off and on. Because application agents doing instrumentation is an intensive feature with significant overheads, this is best done using instrumentation scope to decide whether an instrumentation is enabled or disabled (this happens before span creation and avoids triggering instrumentation overheads as scope is decided on entry to instrumentation). Note that using sampling is not generically possible because the sampler doesn't have knowledge about which instrumentation is creating it*
    - *Turning individual signal exporters (traces, metrics, logs, profiles) off and on.*
    - *Changing the logging level of the SDK. [...]*
    - *Changing the configuration of a select few instrumentations. [...]*
    - [https://github.com/jaronoff97/opentelemetry-proto/pull/8](https://github.com/jaronoff97/opentelemetry-proto/pull/8)
