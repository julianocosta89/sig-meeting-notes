## Meeting Notes

### Attendees
- Trask Stalnaker
- Endre Sara (Causely)
- Dat Ngo (Arize)
- Nikhil Chitlur Navakiran (Microsoft)

### Agenda
- [Steve] [gen_ai.task.id](https://github.com/open-telemetry/semantic-conventions-genai/issues/787)?
  - Generalized from a2a.task.id
- [Steve] [gen_ai.user.id](https://github.com/open-telemetry/semantic-conventions-genai/pull/552)
- [Omer] (for next week Dec, 15) - model serving signals update [GitHub - kubernetes-sigs/model-serving-signals](https://github.com/kubernetes-sigs/model-serving-signals)
- [Liudmila/Dylan] Python release this week?
  - Metric renames - token usage metric
  - Waiting on anything?
    - Decide on token metric breaking change
- [Arjun] - Authorization decision event for tool calls (semantic-conventions-genai PR #844, issue #766): measured gap (7 of 8 surveyed runtimes enforce approvals, none records the decision joinably); XY-code1’s negative control on #239 independently executed and reproduced (trace/tool-name joins misattribute without a call id; an explicit local correlation id does not); proposal is a gen_ai.authorization.decision log event plus gen_ai.authorization.decision.id (Recommended) on the execute-tool span; asks: attribute name and requirement level, alignment with #239. Note: Arjun cannot attend on Dec 15 (travelling) and will respond asynchronously; Rajesh has been asked whether he can introduce the item if he is attending.
- [Endre] server.address/server.port convention in genai spans represents the gateway address when going through a gateway - just confirmation after slack [https://cloud-native.slack.com/archives/C06KR7ARS3X/p1797018245182869?thread_ts=1773175975.641959&cid=C06KR7ARS3X](https://cloud-native.slack.com/archives/C06KR7ARS3X/p1797018245182869?thread_ts=1773175975.641959&cid=C06KR7ARS3X)
