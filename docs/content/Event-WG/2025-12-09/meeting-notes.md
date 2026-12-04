## Meeting Notes

### Attendees
- Robert
- Liudmila
- Robert
- Emily Stolfo (Elastic)

### Agenda
- Planning for [https://github.com/open-telemetry/opentelemetry-specification/issues/4710](https://github.com/open-telemetry/opentelemetry-specification/issues/4710)
  - We should have everything ready
  - Robert is going to submit a PR
  - Want to merge  by Jan 15th (time where SDKs can start emitting them over otlp)
- [Robert] PTAL [https://github.com/open-telemetry/opentelemetry-specification/pull/4741](https://github.com/open-telemetry/opentelemetry-specification/pull/4741)
- [Emily] Question about writing sem conv for cloud provider logs/events
  - Some providers plan to export logs as otlp in the future
  - For specific components like load balancers, does it make sense to define sem conv for common log fields between providers (given the above)
  - Should there be conventions
    - YES
  - Where they should be
    - Probably next to the receiver or owned by the provider itself
      - It's currently painful to support tooling outside of semconv
      - Possible to hand-write and also there is metadata.yaml
      - Please check with Antoine Toulme (collector-contrib maintainer) on tooling
    - Would be good to have something mentioned in semconv
    - Regardless where they are, would need to be built on top of core semconv
    - Please share with this group, we'll be happy to review - /cc @open-telemetry/semconv-log-approvers
    - As we're working on it, we might find common things to be added to semconv
  - Possibly related:
    - [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/azure/azure-events.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/azure/azure-events.md)
    - [https://github.com/open-telemetry/semantic-conventions/pull/982](https://github.com/open-telemetry/semantic-conventions/pull/982)
- Exception vs error
  - Exceptions was created to model exception and is applicable to languages that use them
    - Go uses exception anyway in span.RecordError (as implementation of RecordException Trace API)
    - Can we box exception in only for this use cases
    - Non-blocking question:
      - How many logging bridges use exception.message?
  - Option 1: exception for exceptions only, errors are broad.
    - Clean
    - Back-compat concerns
      - Can  be limited to spans events, non-span events could be different
  - Option 2: unify around exception, deprecate error.message
  - Logger: log error vs log exception
  - Span:
    - record terminating errors on spans, some people still want their errors in logs, there could be a processor to record them as logs
  - Conclusion: let's go with option 1, we won't regret it in 5 years
- Logs SIG board: [https://github.com/orgs/open-telemetry/projects/65](https://github.com/orgs/open-telemetry/projects/65)
