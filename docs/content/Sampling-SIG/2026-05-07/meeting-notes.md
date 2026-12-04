## Meeting Notes

### Attendees
- Peter F
- Josh M
- Otmar
- Chris M.

### Agenda
- [jmacd] Will press for .Net SDK work next week
- [jmacd] Can’t make it to the May 21 meeting
- [chris/jmacd] About tail sampling thresholds
  - Dropping traces is an option, but we can also block traces
  - This code base is too widely used to abandon
  - Using 1-second batches
  - Find the “Adaptive Threshold Sampling” paper from ~2024
