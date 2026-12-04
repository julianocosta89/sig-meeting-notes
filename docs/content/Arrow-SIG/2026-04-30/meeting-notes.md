## Meeting Notes

### Attendees
- Laurent Querel (F5)
- Albert Lockett (F5)
- Jake Dern (F5)
- Aaron Marten (Microsoft)
- Drew Relmas (Microsoft)
- Utkarsh Umesan Pillai (Microsoft)
- Tom Tan (Microsoft)
- Nikhil Manchanda (Microsoft)
- Josh MacDonald (Microsoft)
- Swapnil Ashtekar (Microsoft)

### Agenda
- [Triage]
  - Note! Try to modify triage labels
- [Drew] Processor Chain / Stopwatch timer
  - [Implement pdata-propagated stopwatch timer across processors by drewrelmas · Pull Request #2747 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/pull/2747)
- [Jake] Benchmarks look very different on different machines
  - [Seeing spikes in certain metrics after #2723 · Issue #2744 · open-telemetry/otel-arrow](https://github.com/open-telemetry/otel-arrow/issues/2744)
  - Three mysteries:
    - Worse performance on server or docker than desktop
    - OTLP looks worse than OTAP
    - Smooth loose worse than Open mode load.
