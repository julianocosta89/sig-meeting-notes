## Meeting Notes

### Attendees
- [Liudmila] PRs to review
- Downstream check fixes:
- drop genai entity association patch, [weaver#2006](https://github.com/open-telemetry/weaver/pull/2006)
- docs/markdown: render 'Replaced by' for renamed deprecations without a note, [opentelemetry-weaver-packages#125](https://github.com/open-telemetry/opentelemetry-weaver-packages/pull/125)
- docs/markdown: read signal opt-in from annotations.advisory.opt_in, [opentelemetry-weaver-packages#126](https://github.com/open-telemetry/opentelemetry-weaver-packages/pull/126)
- TODO: semconv PR that updates to new weaver packages
- v2-blockers fixes:
- Validate nested refinements against the base signal, [weaver#1998](https://github.com/open-telemetry/weaver/pull/1998)
- v2: fail when ref_group references a signal, [weaver#2007](https://github.com/open-telemetry/weaver/pull/2007)
- V2: support schema-url that points to manifest [https://github.com/open-telemetry/weaver/pull/2013](https://github.com/open-telemetry/weaver/pull/2013)
- V2: remove signal-level requirement_level, [weaver#2014](https://github.com/open-telemetry/weaver/pull/2014)
- Unblocks v2 RC - [https://github.com/open-telemetry/weaver/pull/2016](https://github.com/open-telemetry/weaver/pull/2016)
- [Liudmila] To discuss: transitive dependency collisions [https://github.com/open-telemetry/weaver/issues/1999](https://github.com/open-telemetry/weaver/issues/1999)
- Problem:
- Registry: my.company.foo
- Depends on semconv-genai (refines RPC span for MCP)
- Depends on semconv (defines RPC span)
- My.company.foo:
- Can define `http.request.method` - no conflict - defined in transitive dependency, not used by GenAI
- Can redefine RPC span (replacing base for MCP refinement from semconv-genai)
- Proposal:
- Don’t allow conflicts with transitive dependencies in check / publish / generate
- Resolve full tree
- I.e. require each dependency to be published or path-override to be provided at check / publish time
