## Meeting Notes

### Attendees
- Trask
- Robert
- Liudmila

### Agenda
- SIG work buckets
  - Log/exception OTEP
  - Log filtering
    - AI Trask to prototype in Java
  - Complex attributes
    - AI: Liudmila will work on the blog based on the real attribute in semconv we're adding
  - Span event deprecation
    - Future - after log/exception OTEP
- Are events stable? Yes!
  - Went stable April 11
  - Austin’s blog post 1 week later
  - Blog post?
    - It’s stable now in the spec
      - Language SDKs?
        - Java stable event name but no complex attributes
        - …
    - Things to come still (complex attributes, exceptions)
    - “It's RECOMMENDED to use the collection of attributes to represent the details of the event.” (from semconv language)
  - Should we stabilize [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/events.md](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/events.md)?
