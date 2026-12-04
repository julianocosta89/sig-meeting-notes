## Meeting Notes

### Attendees
- Josh Suereth
- Liudmila
- Bogdan
- Reiley
- Armin
- Carlos

### Agenda
- [josh] Security Rotation - Should we talk with GC on chat?
  - Who owns fixing the security dashboard?
    - GC?
    - TC?
    - Security SIG
  - FYI - we're passing credentials for security rotation so only active rotation has admin access
- [josh] Automating the rotations - [[Public] OpenTelemetry Technical Committee Rotation Automation](https://docs.google.com/spreadsheets/d/1GuhkiK4MjzcFij_KQojiE_2yGsFvPV6wC7fqHULGm98/edit?gid=0#gid=0)
- [josh] Entities SIG updates -
  - After looking at prototypes and specification SIG, decided an API is needed
  - We need a "init" / "startup" mechanism for the SDK + Resource.  It's implicit now.
  - Treat "Resource" as instrumentation - Weaver codegen, libraries separate from SDK, etc.
- [josh] Private topic?
