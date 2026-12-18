## Key Topics
- **Patch release and bootstrap cleanup:** Riccardo released a patch that silences warnings. The bootstrap script still suggests deprecated instrumentations, so it should point to the GenAI instrumentation packages available in the Python GenAI repo. Liudmila suggested a test run of the release-scraping script to check reliability.
- **Automated contributions:** Gaurav proposed an open-source tool for detecting automated accounts in CI. Riccardo's test found that many first-time contributors show automation patterns, and he favors closing those PRs. Emídio suggested making the check an opt-in shared workflow.
- **OpenAI v2 and Bedrock deprecation:** The current OpenAI v2 instrumentation breaks with newer GenAI and OpenAI SDK versions. The deprecation PR pins supported versions, warns on manual instrumentation, and backs off when the new instrumentation is installed. A similar Bedrock PR is waiting on review. Because releases now happen in lockstep, these changes must ship before the next Python release.
- **Context ergonomics:** Dylan proposed a context-manager helper for attaching and detaching context and a wrapper for generators, plus a typed ContextKey class. Aaron raised concerns about the wrapper's scope, the naming, and API surface, and suggested typed overloads on existing functions instead.
- **Docs build and theme:** Sajid reported Sphinx build errors from skipped symbols and asked whether they block the docs build. The publish workflow doesn't treat warnings as errors, so it isn't blocking. Riccardo noted that type-check errors in the exporter need fixing. The group also discussed changing the docs theme for readability.

## Action Items
- Riccardo: Address review comments on the bootstrap/instrumentation PR and test the release-scraping script.
- Liudmila: Create a tracking issue so the GenAI Bedrock release is not missed before the next Python release.
- Liudmila: Review the Bedrock deprecation PR and get it merged.
- Aaron: Leave review comments on Dylan's context wrapper PR, including the naming and overload suggestions.
- Dylan: Post the context-related bugs he found and check whether Aaron's suggested overloads solve them.
- Sajid: Open a dedicated issue on the docs theme with before/after Sphinx screenshots.
- Sajid: Continue the docs PR for the OTel configuration.
- Gaurav: Evaluate integrating the automation-detection tool into CI, and coordinate with shared-workflow owners on an opt-in approach.

## Participants
Tammy Baylis, Riccardo Magliocchetti, Liudmila Molkova, Gaurav R, Emídio Neto, Dylan Russell, Aaron Abbott, Sajid Ali Syed
