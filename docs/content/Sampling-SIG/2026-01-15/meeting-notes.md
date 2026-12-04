## Meeting Notes

### Attendees
- Josh M
- Yuanyuan
- Peter F
- Otmar E
- Alf K

### Agenda
- Spanmetricsconnector: supporting fractional counts
  - Talking about extrapolating floating point counts into span metrics
    - This is possible for Sum values
    - Basic problem is that OTel does not have a floating point-cout histogram
  - Three alternatives
    - Round floating points for use in histograms
    - Set a non-integer multiplier on the histogram
    - Probabilistic rounding: we can use probability to assign integer counts with probability to preserve fractional expected value
  - Not mentioned; propose a new histogram data type! This is not a realistic alternative. If errors ever become a real problem, maybe this is a real solution. Histograms are already for estimation.
- [tail sampling processor]: [https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/44378](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/44378) still open. No response from reviewers after many months.
