## Meeting Notes

### Attendees
- Michele Mancioppi (Dash0)
- Antoine Toulme (Splunk)
- Jack Berg (Grafana Labs)
- Diego Hurtado (Dash0)

### Agenda
- Should we support s390x
  - Fundamental question is whether the operator should take a wholistic approach and concern itself with the overall user experience, or only concern itself with its backyard (i.e. detect libc, avoid crashing app, set env vars)
    - Consensus is only concern with our backyard with caveats
      - Upgrade integration tests to verify e2e data flow (will likely need to exempt s390x for .NET and python)
      - Proper s390x github runners
      - Need to document limitations of s390x, in particular **probably** no support for .NET and python
      - Continued support of s390x is contingent on someone volunteering to maintain it
      - Operator should probably have e2e data flow tests for s390x, because its unlikely that .NET and python work
