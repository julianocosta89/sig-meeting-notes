## Key Topics
- **GenAI semantic conventions docs reorganization:** Liudmila proposed restructuring the docs so each operation groups its spans and metrics, with generated per-span and per-metric pages. Trask supported it, and it should land before stability is declared.
- **ATIF v2 and OTel alignment:** Google (Pereira, Sujay, Summit) presented ATIF v2, a trajectory format for agent quality, training, and observability that supports streaming capture and tree lineage. Liudmila and others see it as mainly a storage format, with trajectory events that belong in OTel. Participants agreed to pursue a mapping between OTel and ATIF to close semantic gaps, while keeping two formats for now.
- **Gaps for trajectory support in OTel:** Summit noted OTel lacks step IDs, a trajectory ID distinct from session ID, and delta-based prompt/response capture. Liudmila suggested starting with a trajectory ID definition and prototyping in agent harnesses. Felix raised possible shared JSON schemas for content blocks.
- **Instrumenting cached LLM responses:** Pranav raised double-counted tokens when a framework returns cached responses. Participants noted that an inference span is a client call to a provider, so cache hits generally shouldn't produce one. Options discussed were a cache event, a span attribute, or instrumenting below the cache. No decision was made.

## Action Items
- Liudmila to send the docs restructuring PR.
- Google team to share the ATIF v2 RFC, the OTel-to-ATIF mapping doc/screenshots, and the Harbor Framework ATIF branch; community to file issues there.
- Summit to add trace ID and span ID as metadata in the ATIF trajectory and step model.
- Liudmila and Trask to start defining trajectory ID in OTel and prototype trajectory emission in agent harnesses.
- Pranav to explore a proposal for representing cached responses (events or attributes) and follow up on the related issue.

## Participants
Liudmila Molkova, Tammy Baylis, Trask Stalnaker, Pereira Braga, Sujay Solomon, Summit Tuladhar, Chris Larsen, Felix Becker, Jamie Danielson, Pranav Sharma, Aaron Abbott, Don Branson, Dylan Russell
