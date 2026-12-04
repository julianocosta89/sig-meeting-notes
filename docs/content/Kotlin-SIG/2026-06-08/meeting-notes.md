## Meeting Notes

### Attendees
- Jason (Splunk)
- Hanson Ho (Embrace)
- Leonid Stashevskii (JetBrains)

### Agenda
- Are there specific requests from the Kotlin language/compiler team?
- Kotlin version should be able to target 2.0 even from 2.4.0
- Stability progress [Hanson]
  - Attributes API stability
- How do we actually declare a single module stable?
  - We’re not yet using -alpha
  - We can’t really use semver
  - We do have the @ExperimentalApi annotation, but it’s class by class
  - Let’s at least create a matrix of api components and what we have declared stable.
- Declaring “stable” for individual api components can be:
  - Add to the matrix as “rc” or stable-ish
  - Remove any relevant @ExperimentalApi annotations from api classes
  - …then we we go 1.0 we are stable stable
- AI: Jason to start the matrix in the API readme
