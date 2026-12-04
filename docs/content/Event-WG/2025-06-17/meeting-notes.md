## Meeting Notes

### Attendees
- Liudmila
- Trask
- Robert
- Austin
- Mihir

### Agenda
- Complex attribute OTEP - [https://github.com/open-telemetry/opentelemetry-specification/pull/4485](https://github.com/open-telemetry/opentelemetry-specification/pull/4485)
  - [trask] Ping various language maintainers
    - Python - Liudmila will ask Python maintainers to approve/review OTEP
    - Java - Let's ask **Jason** to review
    - C# - Liudmila will ask **Alan W** and **Cijo**
    - Rust - Liudmila will ask Cijo
    - C++ - Lalit is OOF
    - JS - Liudmila to ask Daniel
    - PHP - Trask will ask Bob
    - Ruby - Trask will ask
    - Swift - Trask will ask
    - Collector - Trask will ask
    - ✅ Go - already approved by Robert and David
    - ✅ Erlang - Tristan already approved
- Attribute limits
  - How to handle arrays?
    - New attribute limit “array length”
      - Also applies to bytes
    - SDK will truncate all arrays to this limit (whether plain or inside complex attribute)
