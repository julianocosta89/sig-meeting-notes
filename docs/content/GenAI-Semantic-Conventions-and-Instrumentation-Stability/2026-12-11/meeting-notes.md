## Meeting Notes

### Attendees
- Liudmila
- Trask

### Agenda
- Statuses / finish reasons
  - Inference
    - Finish_reasons -> gen_ai.response.status - whatever provider returned, non-normalized
    - Normalized
      - Gen_ai.operation.status
        - In-progress
        - Incomplete
          - Not a separate value: Max_tokens
        - Requires_action
          - Tool_call // maybe a separate value
        - Cancelled
- Let's do this just for inference as a next step:
  - **Gen_ai.response.status.code - normalized  // http status code**
    - **Buckets of successful, warning, error codes**
  - **Gen_ai.response.status.sub_code | reason  - original // raw**
- Operation Status
  - Not errors: In-progress / incomplete (completed up to N tokens / iterations)  / cancellation / refusal (?) / completion
    - Like 2xx http codes
    - Spans | where (attr[operation.status] == null || attr[operation.status] == "completed") and attrs["error.type"] == null
