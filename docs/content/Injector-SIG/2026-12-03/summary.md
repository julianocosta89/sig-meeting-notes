## Key Topics
- **Spec compliance matrix:** The matrix uses dashes for unknown statuses, though blank is more canonical. Maintainers rarely update it, so Jack suggested involving language SIG maintainers to fill in injectable-distribution requirements.
- **Injectable distribution contract:** Jack proposed using the Java agent as a model for a formal contract covering the activation mechanism and prerequisites, which would help other languages follow suit.
- **Runtime detection policy:** The group agreed the injector should detect runtimes before injecting, aiming for good coverage rather than perfection, with a config override as an escape hatch. Node.js detection is working well, so the focus turned to Ruby and Python.
- **Python and Ruby detection:** Diego noted that older Python versions (such as the 3.10 shipped with RHEL) are still in use. Detection may depend on exported symbols, which would need to be tested.
- **Version detection vs. runtime detection:** Version checks are case-by-case. The group agreed these should be separate configuration options, rather than coupling runtime detection to the JVM minimum-version setting.

## Action Items
- Jack Berg: Start a conversation with the Java SIG about a formal injectable distribution contract for the Java agent.
- Bastian Krol / Diego Hurtado: Create separate issues for Ruby and Python runtime detection.
- Group: Revisit decoupling runtime detection from the minimum-version configuration next week.

## Participants
Bastian Krol, Jacob Aronoff, Jack Berg, Diego Hurtado
