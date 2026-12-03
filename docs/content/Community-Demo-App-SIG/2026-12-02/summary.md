## Key Topics
- **Release process and image tagging:** The demo image is tagged `latest`, so older forks pull new images and break. Juliano attributed this to release steps done in the wrong order (the `.env` image version must be updated and merged before the release). Som proposed tagging images with the release version and automating the release steps. There is no release automation yet beyond the changelog tooling.
- **PR and issue tracking:** The OTel Demo Triage dashboard tracks issues. PR volume (about 30 per week, roughly 10 human-driven) doesn't yet justify a separate PR tracker. Several PRs are pending review, including docs PRs and a CI improvement.
- **GenAI and C++ service updates:** Shenoy is compiling gaps between the LLM service and the latest GenAI semantic conventions. Juliano cleaned up deprecated C++ usage that produced build warnings.
- **External dependency demo:** The team discussed showing external dependencies in the service map using client spans. Instead of adding an uninstrumented service, they agreed to add a mock OpenAI call to the existing LLM service, using VCR caching so the demo works without an API token.
- **Model access and OpenRouter:** Participants discussed Bedrock, Claude endpoints, and OpenRouter for swapping models. Som and Juliano raised concerns about vendor lock-in and commercial dependence.

## Action Items
- Juliano: Cut the 3.2.0 release, updating the `.env` image version first, and review the history of why demo and image versions are separate.
- Juliano: Run the demo with an API token, record the external call (JSON trace or screenshot), and share it in an issue.
- Juliano: Review and merge pending docs PRs, and ping authors on stalled PRs.
- Shenoy: Review the GenAI semantic-convention gap list and post it as a GitHub issue.
- Shenoy: Look for internal OpenAI or Bedrock access, and update the VCR cache for the mock external call.
- Som: Send logs of the VCR recording problem with the new model to Juliano or Shenoy.

## Participants
Juliano Costa, Som Banerjee, Srinjoy Mukherjee, Shenoy Pratik
