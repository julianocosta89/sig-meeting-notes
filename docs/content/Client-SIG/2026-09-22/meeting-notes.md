## Meeting Notes

### Attendees
- Hanson Ho (Embrace)
- Martin Kuba (Grafana Labs)
- [Ted Young](mailto:theodore.young@grafana.com)(Grafana Labs)
- Vishwan (Grafana Labs)
- Michael Bushe (Dartastic.io/Mindful Software, LLC)
- Jared Freeze (Palo Alto Networks)

### Agenda
- [Hanson Ho] Bootstrapping [Client-Side semconv repo](https://github.com/open-telemetry/semantic-conventions-client-side%20)
  - Contains scaffolding, but no conventions yet
    - Please review and nitpick the layout and wording, especially in the templates
  - Which (existing and proposed) namespaces should we claim?
    - Namespaces we choose to own will be deprecated in the main semconv repo
    - Existing namespaces: app, session, client, browser
    - New (possible) namespaces: android,
    - Action Item: Martin take a look which namespace to migrate here (e.g. session, app)
    - Have a look at the existing Dart semconv
  - Still not clear if everything should go here, or if some language-specific things should live in the SDK repos
    - Version numbers are tricky
      - Registry version number vs convention version number
      - Multiple registries mean multiple registry version numbers
    - Let’s try to move everything into one repo and see how painful that is.
    - If we need to move back to separate platform-specific registries, we can do that after we’ve all agreed on what that registry should look like.
    - Dart/Flutter will move everything to the client-side semconv repo and try to use the federated semconv toolchain as part of bootstrapping the SIG
  - How do we organize the directory where all the conventions live?
    - Directory for namespace, a file for each concept:
      - e.g. model/app/attributes.yaml
    - Everything for a namespace in a file:
      - e.g. model/app.yaml
    - Everything for a concept in a file:
      - e.g. model/attributes.yaml
  - What is the approval process for new semconv?
    - Discuss next week!
