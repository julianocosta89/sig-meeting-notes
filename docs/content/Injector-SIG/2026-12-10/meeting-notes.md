## Meeting Notes

### Attendees
- Jacob Aronoff (Cribl)
- Bastian Krol (Dash0)
- Jack Berg (Grafana Labs)
- Diego Hurtado (Dash0)
- Michele Mancioppi (Dash0)

### Agenda
- Treat * as a valid list value: [https://github.com/open-telemetry/opentelemetry-injector/issues/484](https://github.com/open-telemetry/opentelemetry-injector/issues/484)
  - Do it 👍
- Status of PHP and Ruby: well underway both
- **Runtime detection and minimum version detection:**
  - Should runtime detection be opt-in or opt-out. What is the default mode: “Always Inject” or “Only inject when runtime has been detected”?
    - Decision: “Spray and pray” to be opt-in
  - Should runtime detection be coupled to the minimum version detection, and how?
    - Depends on the runtime: Python, PHP and [Node.js](http://Node.js) may never work well to have version detection in the injector itself, and it is instead delegated to the stage 1 injection
    - Adding runtime version detection later in the Injector is not a reversible decision with “Spray and pray” to be opt-in, so we may need to declare that we will keep the option to introduce version detection in minor releases although it might be considered a breaking change by some clients
    - What will the configuration surface in the injector look like?
