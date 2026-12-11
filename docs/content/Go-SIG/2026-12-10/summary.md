## Key Topics
- **Auto SDK placement:** Options for where the Auto SDK package should live were discussed. Robert suggested moving it to an internal package, since Auto SDK is backed by the API, and Tyler raised concerns about instrumentation offsets needing exercised public code paths. Tyler asked for review and feedback on the issue.
- **Experimental meter type conflicts:** Puneet proposed closing the planned gate that rejects combining experimental meter options, since no user complaints have come up and tests already cover some integration. Tyler agreed.
- **gRPC client-only handler interface:** Puneet proposed a new client-only handler interface that lets users supply server host and port, aligning with the spec. Tyler raised performance concerns about the lightweight interceptor, so benchmarks will be run before merging. Puneet is not rushing the merge.
- **KubeCon talks:** Robert and Bryan reported talk acceptances for KubeCon, and Robert described a proposed talk on complex attributes in OpenTelemetry.

## Action Items
- Robert: Add the "move to internal" approach as a separate option in the Auto SDK issue, and verify whether the Auto SDK can be exercised from an internal package.
- Puneet: Run gRPC interceptor benchmarks to measure the performance impact of the new client-only handler interface.
- Tyler: Review the gRPC interface proposal and respond by the beginning of next year.
- Puneet: Close the experimental meter gate issue rather than applying it.

## Participants
Tyler Yahn, Robert Pająk, Puneet Singh, Bryan Boreham
