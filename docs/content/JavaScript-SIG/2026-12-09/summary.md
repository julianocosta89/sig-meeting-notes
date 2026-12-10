## Key Topics
- **TypeScript version and dev dependency:** The team agreed to keep the TypeScript version at 5.7 for now and see whether anything breaks. Patch updates will follow the policy that minors up to 2 years old get patches. Renovate config in contrib still needs updating to match core.
- **Test and generated-type checks:** Package-lock changes will no longer need to trigger the full TAV (tested versions) run, since the other required tests still run. Generated types for the configuration package will be checked for changes so that Renovate PRs which alter output get reviewed.
- **Propagation when OTel SDK is disabled:** A PR proposes keeping context propagation enabled when `OTEL_SDK_DISABLED` is set, as the spec requires. The team noted it is a significant behavior change that needs clear docs. Instrumentations and the context manager still run in that mode.
- **GenAI capture message content:** The boolean value for the capture-content env var is no longer accepted, which creates inconsistency across GenAI instrumentations. The team agreed to standardize on the new env var name, accept both names temporarily, and discuss declarative config support for GenAI settings.
- **Declarative config for instrumentations:** The `instrumentation.general` schema tracking is being removed. Whether to add a per-instrumentation `enabled` flag or use distro include/exclude patterns is still open and needs cross-SIG coordination.

## Action Items
- Trent: Open an issue to add a check that regenerates configuration types and fails on unexpected changes.
- Trent: Comment on the symbol-stringification PR in the logs SDK.
- Trent: Add docs and discussion on the impact of propagation remaining enabled under `OTEL_SDK_DISABLED`.
- Trent: Propose a GenAI section under `instrumentation/development.general` in the OTel configuration repo.
- Marc: Review the new GenAI/BAI instrumentation PR (migrated from OpenInference) by tomorrow.
- Raphaël: Open a PR updating the OpenAI Agents package to the same capture-content behavior.
- Pranav: Update GenAI instrumentations to the new env var name, accept both names temporarily, document the declarative config caveat in READMEs, and check with the Python SIG.
- Jackson: Finish the LangChain migration PR, then set the package to publishable (remove `private: true`).
- Matt: Remove `instrumentation.general` tracking and the deprecated domain, and research an enabled-flag approach versus distro include/exclude.

## Participants
Marc Pichler, Jared Freeze, Trent Mick, Raphaël Thériault, Jackson Weber, Pranav Sharma, Matt Wear, Hector Hernandez
