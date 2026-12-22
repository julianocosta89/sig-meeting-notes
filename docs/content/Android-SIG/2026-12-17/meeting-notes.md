## Meeting Notes

### Attendees
- Vishwan (Grafana)
- Jason (Splunk)
- Ben (Grafana)
- Jamie (Embrace)
- Cesar (Elastic)
- [Yash Raghubanshi](mailto:yash.raghubanshi2024@nst.rishihood.edu.in)

### Agenda
- [Cesar] Just making sure no further feedback is needed before merging this stack: [https://github.com/open-telemetry/opentelemetry-android/stack/2332](https://github.com/open-telemetry/opentelemetry-android/stack/2332)
  - We like it
  - Sounds like we’re clear to proceed, thanks Cesar!
- [Robert/Ben/Vishwan] On behalf of Robert Magnusson -
  - Feedback on [CPU and memory reporting (#2387)](https://github.com/open-telemetry/opentelemetry-android/pull/2387), particularly [opt-in periodic reporting (#2394)](https://github.com/open-telemetry/opentelemetry-android/pull/2394).
  - Opt-in
  - Shouldn’t be too intrusive
  - Would it be nicer to see cpu over time (like as a metric?)
  - GC info could also be helpful
  - Does the android platform allow us to get gc data?
    - There should be a way to get a histogram
      - (which we probably don’t want to materialize as a histogram??)
  - CPU info can be misleading – because it’s for the entire device, and not app specific.
    - DD might have a way to get it from linux
    - Might be pid/process specific
  - Debugging in production vs. RUM/DEM
- [Marius] Give short status update on the AppLaunch - Vitals experimental module / Align with the team
  - TTID with warm/cold start attributes
  - Looking for alignment
  - Will create an issue and continue discussion
  - [https://github.com/open-telemetry/opentelemetry-swift/pull/1321/](https://github.com/open-telemetry/opentelemetry-swift/pull/1321/) for first draw to compare
- (aside) release branches
  - Stacks are leaving behind branches
  - Can we turn on auto-delete on merge
    - Maybe, but it’s scary with release branches and patching?
