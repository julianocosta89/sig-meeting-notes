## Key Topics
- **Span priority and verbosity:** Discussed how to keep parentage intact when intermediate "verbose" spans are not sampled. Participants proposed propagating the nearest sampled ancestor's span ID (e.g., via tracestate) and possibly recording how many spans were omitted. The group agreed this would extend the spec and asked for an OTEP.
- **Non-recording spans and context:** Considered treating unsampled spans as non-recording spans that still have span IDs, or using lightweight events instead. Raised concerns about attributes being written to the wrong span.
- **OTEP process:** Juan Vega asked how proposals move from spec to SDKs. Joshua MacDonald outlined the OTEP workflow: a short design document, prototypes, then experimental status once several implementations exist. He cited OTEP 235 (consistent probability sampling) as an example that has reached four implementations.
- **Zero count proposal:** Chris Marchbanks reported that the zero count change is implemented in several places. The group agreed to define behavior when both threshold and zero count are present, with the threshold erased in that case, and to propose it as experimental.
- **Jaeger server-controlled sampling:** Chris is close to a working implementation and hopes to give a show-and-tell at the next meeting.

## Action Items
- Joshua MacDonald: Share the meeting notes and recording with the author of the span-priority OTEP proposal.
- Peter Findeisen (tentative): Draft a proposal for propagating the nearest sampled ancestor and build a prototype.
- Chris Marchbanks: Open a spec change for zero count, defining the behavior when threshold and zero count are both present, and propose it as experimental.
- Chris Marchbanks: Prepare a Jaeger server-controlled sampling show-and-tell for the next meeting (December 17).

## Participants
Otmar Ertl, Joshua MacDonald, Peter Findeisen, Juan Vega, Chris Marchbanks
