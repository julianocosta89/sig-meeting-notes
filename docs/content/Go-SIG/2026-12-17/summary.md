## Key Topics
- Florian Lehner presented a design doc, requested by Robert, for adding process context support to the Go SDK via a new module.
- The API is kept minimal, with memory mapping and naming handled internally. The doc references an OTAP SDK configuration PR from Scott and a limitation on the OBI/eBPF profiler side.
- Process context is opt-in rather than enabled by default, because the process context protocol is not yet stable.
- Naming was discussed: "new publisher" versus "get or create publisher." Florian noted this affects naming only, not behavior. No global getters or setters are planned.
- David Ashpole said the design seems reasonable pending a detailed read-through. Attendance was low (Tyler and Robert were reportedly out), and the meeting adjourned early.

## Action Items
- David Ashpole: Complete a detailed review of the process context design doc (timing may slip to next year).

## Participants
David Ashpole, Florian Lehner
