## Meeting Notes

### Attendees
- Jamie (Embrace)
- Jason (Splunk)
- Rafael (OLX)

### Agenda
- [Jason] Contribfest is happening in November as part of Kubecon.
  - Kotlin is in the mix
  - Lets tee up some issues next month
  - Action: Jamie needs to add contribfest label, find issues achievable within ~1hr. 5-10
- [jason] Entities
  - [https://opentelemetry.io/docs/specs/otel/entities/data-model/#resource-and-entities](https://opentelemetry.io/docs/specs/otel/entities/data-model/#resource-and-entities)
  - Have we given this any consideration yet?
  - Might help to get this in earlier rather than retrofitting later?
  - Action item: Jason will find a link to the java apis
  - Action: Jamie create milestone and initial issues
  - Resource: [https://github.com/open-telemetry/opentelemetry-kotlin/tree/main/sdk-api/src/commonMain/kotlin/io/opentelemetry/kotlin/resource](https://github.com/open-telemetry/opentelemetry-kotlin/tree/main/sdk-api/src/commonMain/kotlin/io/opentelemetry/kotlin/resource)
- [Jamie] Propagation update, working on making propagation only require Context param: [https://github.com/open-telemetry/opentelemetry-kotlin/pull/1248](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1248)
- [Jamie] Action: try PR stacks on propagation changes
