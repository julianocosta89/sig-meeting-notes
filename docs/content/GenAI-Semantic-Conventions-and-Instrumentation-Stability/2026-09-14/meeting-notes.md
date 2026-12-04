## Meeting Notes

### Attendees
- Trask Stalnaker (Microsoft)
- Dylan russell (google)
- Liudmila Molkova (Google)
- Aaron
- Wolfgang ([Honeycomb.io](http://Honeycomb.io))
- Ankit Singhal (Microsoft)

### Agenda
- Usage: [https://github.com/open-telemetry/semantic-conventions-genai/pull/374](https://github.com/open-telemetry/semantic-conventions-genai/pull/374)
  - Current proposal:
    - Histogram: gen_ai.client.inference.usage.input_tokens
    - Counter: gen_ai.client.inference.usage.detailed.input_tokens
  - Option A (drop usage):
    - Histogram: gen_ai.client.inference.input_tokens
    - Counter: gen_ai.client.inference.detailed.input_tokens
  - Option B (drop usage, replace detailed with usage):
    - Histogram: gen_ai.client.inference.input_tokens
    - Counter: gen_ai.client.inference.usage.input_tokens
  - Option C (new word for detailed):
    - Histogram: gen_ai.client.inference.input_tokens
    - Counter: gen_ai.client.inference.something.input_tokens
  - Option D:
    - Histogram: gen_ai.client.inference.input_tokens_per_operation / _per_inference
    - Counter: gen_ai.client.inference.input_tokens
  - Histograms are for more advanced (tracking outliers)
    - So prioritize naming for the Counters
      - gen_ai.client.inference.input_tokens
      - **gen_ai.client.inference.usage.input_tokens**
      - gen_ai.client.inference.input_token.distribution
      - gen_ai.client.inference.input_token.histogram
      - gen_ai.client.inference.input_token.count
      - gen_ai.client.inference.duration (per operation)
      - gen_ai.client.inference.input_tokens_per_operation
      - **gen_ai.client.inference.operation.input_tokens**
      - gen_ai.client.inference.operation.duration
- Metric renames: [https://github.com/open-telemetry/semantic-conventions-genai/issues/249](https://github.com/open-telemetry/semantic-conventions-genai/issues/249)
- Look through stabilization board [https://github.com/orgs/open-telemetry/projects/204/views/2](https://github.com/orgs/open-telemetry/projects/204/views/2)
