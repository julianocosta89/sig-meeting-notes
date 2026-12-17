SIG: eBPF Instrumentation
Date: 2026-12-16
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Giuseppe Ognibene (Coralogix)** 00:53 Hi, everyone.
**Mario Macías** 02:05 Hello, everybody!
**Mike Dame (Odigos)** 02:10 Hello.
**Mario Macías** 02:33 So, probably today will be a short… Meetings, since most people is… or many people is on holidays.
**Gregor Zeitlinger** 02:48 Looks like it.
**Mario Macías** 02:54 So, I guess we can't… Hello?
I guess we can… We can start.
Let me share quickly my screen.
Okay, can't you see my screen?
**Giuseppe Ognibene (Coralogix)** 03:30 Yes.
**Mario Macías** 03:33 Okay, so this… this first entry is related to a pull request that… Tyler started, but, Robert is continuing while… Tyler is on… on holidays.
I see it's ready to merge, but there is a CI failing.
But I felt, from you, Robert, I felt some sense of urgency to… to merge it.
But I don't know if we… if it's easy to fix this for… this first Weber stuff, or…
**Robert Pająk (Splunk Inc.)** 04:14 I don't think this weaver is connected at all. Is it not also failing on main, or random failing? This is also not blocked This is also, also this adds this, Required check, check required, or required checks, and this passes.
So, Tyler gave a check of all of the lists of the jobs that need to pass before merging, and this week.
Which is not part of this track.
**Mario Macías** 04:45 Okay, yeah, it's weird. I've retriggered it many times, and always fails. Have you tried rebasing the pull request? So, let's… Because I saw that pull request failing many times, but if I go to the latest PRs, it's not failing anymore. I don't know if… It was something failing into main, and if… with a… and that was later fixed, and after a rebase, we can fix it.
**Robert Pająk (Splunk Inc.)** 05:22 I rebased it, I think, yesterday.
If I remember correctly.
If you go to the latest con… to the comments.
**Mario Macías** 05:35 Avoidable. Yeah.
**Robert Pająk (Splunk Inc.)** 05:39 One, yeah.
**Mario Macías** 05:40 Yeah, yeah, if you try to rebase, we can merge. Otherwise, I will later propose in the channel whether it's safe to merge or not.
So, to see what the other people are… okay.
**Nimrod Avni** 05:54 I think it's feigning on some, like, missing… GPU test, but maybe that, like, if you merge from main, maybe that's, like a CI issue that it's not taking the latest run.
**Mario Macías** 06:08 Yeah.
**Nimrod Avni** 06:10 Go to the, like, the top.
of this, report. Basically says…
**Mario Macías** 06:16 Oh, God.
**Nimrod Avni** 06:16 metrics. I'm guessing they are covered if main passes and this PR didn't touch it.
**Robert Pająk (Splunk Inc.)** 06:23 Yeah, it didn't touch it at all, exactly.
**Nimrod Avni** 06:26 I'm guessing it might be some CI issue, I think it's… It's fine to merge.
**Mario Macías** 06:32 Yeah.
Hmm, okay, let's… let's try a rebase, and otherwise… If the rest of the team agrees, maybe it's safe to… to merge anyway, after our rebase, but let's first… let's first try our rebase into me.
Okay, so next one is Mattia.
**Mattia** 07:05 Yes, so we discussed a little bit on Slack this issue.
So the… the rough idea is to… so right now, we are… every code, every new code that we add, we are adding that in, not internal packages, so we are,
**Mario Macías** 07:21 extent.
**Mattia** 07:21 the public API, and we are… since we have our versioning policy, we are, continuing to look up ourselves.
So… so the plan, is to… for V1, to… to move, to start moving, to, to keep this method, deprecated and start moving, as much stuff as possible in, internal.
Stuff that is not the main instrumenter, or metals that allow external, projects to modify the config, or stuff like that. And, For new code to add everything under internal.
And… Yeah.
**Mario Macías** 08:06 As long as possible.
**Mattia** 08:07 else that I forgot?
Yeah, and since we haven't released… since it's a bit of time that we don't do a release, we can also remove… I mean, moving internal some methods that we haven't released yet.
**Mario Macías** 08:24 Okay.
**Mattia** 08:24 200, functions, or something like that.
**Mario Macías** 08:29 Yeah, I think the smaller we keep the public API, the better.
Either anyway, in January, I will propose be more flexible regarding our versioning any way, because I think this will help minimizing those breaking changes, but to be honest, those breaking changes are not important.
from the user's perspective, I mean, users don't care about public API.
Yeah, Rafael?
**Rafael Roquetto** 09:04 Yeah, I think you kind of answered my question now, but, just, This will be thorough. So… and I'm kind of ashamed to say that I don't fully understand, still, our… like, API policy?
So, sorry if I'm saying stupid things.
But my understanding is that, for now, we… we kind of… the current policy is that we… Everything that's no internal, should be froze in terms of API whenever we do a release, is that correct?
**Mario Macías** 09:40 I mean, you can add new… you can add new features, but you shouldn't remove. It's more a kind of versioning policy, as if OB was a library, which we… we… we actually use it as a library in Vela, but it's not a library that thousands of components usage, so that's why I suggest we could be more… more flexible, because we won't break.
compilation, rather than maybe Vela, that we can fix, or audio, maybe.
**Robert Pająk (Splunk Inc.)** 10:19 Mario… I'm not sure… I'm not sure, to be honest. I know that people are using it internally. I'm not sure how do you have the confidence that it won't change others.
Greek others.
**Mike Dame (Odigos)** 10:32 I wouldn't…
**Mario Macías** 10:33 At some point, we've never… we've never promoted Bela as a library. I mean, we… it's a feature nice to have, that we document, it's possible. We could do even a search in GitHub to see how many how many… projects included.
**Robert Pająk (Splunk Inc.)** 10:56 But the problem is that these are also used internally, not public.
People are basically creating their own in-house things.
**Rafael Roquetto** 11:04 But, in that sense, I mean, I… well, I'm gonna try to keep this short, because I think we should discuss this, when Tyler is back.
**Mario Macías** 11:13 Yeah, in January better.
**Rafael Roquetto** 11:15 But, My ignorant opinion is, like, if people are… are using this internally, like, for instance, like Grafana is.
Maybe that's something we can… if there is a great demand for API stability, that should be considered.
But, like Mario was saying, I don't think, and I could be wrong here, we ever made that promise, and I think that's a prerogative of the project itself, not the people who are, going wild west, for lack of a better word, and using it like we do at Grafana, so… but maybe that's something we should.
**Mattia** 11:52 Excuse me.
**Rafael Roquetto** 11:53 obviously, that's… Just a thought.
**Mario Macías** 11:57 Stop.
**Mattia** 11:59 Yeah, I think, I think right now, regardless of the consumers that the project has, I think we made that promise anyway, so it's a bit too late to…
**Robert Pająk (Splunk Inc.)** 12:09 Yes, that's exactly, Mattia. That's what I want to say, that it already publishes. Versioning MD already says that, that semantic versioning also is for for Go APIs. We could do it going V2. We could then change the versioning, but right now, I don't think we can do anything when we are V1.
**Mario Macías** 12:28 Okay. Yeah, nothing is…
**Mattia** 12:30 us from doing a V2 in January, for example, but
**Mario Macías** 12:34 Yeah.
**Mattia** 12:35 No.
**Mario Macías** 12:36 Yeah, I agree. The promise is made, we need to commit to it, but I will revisit it. Or even if we don't… or even if we don't want to break it, there are some cases in which I think we could even be flexible. I see this… I don't know if it's from you, Mattia, or from Giuseppe, that did this update.
from UE32 to UE64, which didn't break any… any… Or it shouldn't break any compilation, but even, it was…
**Mattia** 13:10 It was real.
**Mario Macías** 13:11 projected, so it's… I think that even if we want to be stable and try to promise not breaking compilations, or these YAML libraries that didn't break anything, but due to this martial change that nobody invokes manually, they were also reverted, so I think… okay, let's talk in January, but I think there are some aspects we could flexibilize. Yes, Mike?
**Mike Dame (Odigos)** 13:36 Yeah, I just want… I was looking for how to raise my hand on Slack, but the, the, like, versioning is also… not just all one Go API, too. It's kind of, you know, when I was doing, like, the dynamic selector stuff, I kind of thought, well, this clearly isn't part of, like, the OBV1 guarantee that we're going to be doing, and this is, like, intended to be flexible, so we could… and I think, like, the, the config fields themselves, too, or, like, that's a different kind of issue, so it could be part of maybe we break it up into, you know, certain, like, downstream consumer-able parts are still not guaranteed stable, and that's even kind of, like, Bela does it, Bodagos does it.
you know, you can't… to other people's point, you can't assume from a… I don't really like the GitHub search approach. It's good for, like, kind of a pulse, but, you don't know who you're breaking on, I think that… I'm also leaning in the, like, there could be some flexibility, because this… or area.
I… it's reasonable to assume that you're working with something that is a little early. If we've already shipped things as V1.0 and guaranteed stability on them, that's kind of tough, but… Yeah, my main point is maybe there can be, like, subsections, and these areas of the Go API are stable, and maybe that's kind of.
**Mario Macías** 15:03 Hmm, back.
**Mike Dame (Odigos)** 15:03 walking ourselves a little bit. Oh, we actually meant just this part is stable, but… Maybe that's clarifying, too, right? Could be that way. So… Just some thoughts on.
**Mario Macías** 15:17 Okay.
Yeah.
Okay, so let's talk in January.
If you, if you agree.
Okay, we have a third point from Robert.
**Robert Pająk (Splunk Inc.)** 15:45 I think Mike also can, describe this, or can jump in if I, tell something wrong. So, the goal, the… we have this auto SDK, in a separate repository, it was in Go Instrumentation, and it's been.
**Mario Macías** 16:01 Goodbye.
**Robert Pająk (Splunk Inc.)** 16:01 Recreated.
And there was also some issues in the auto SDK, and I thought that probably the easiest way… there is a separate issue. If you go to the summary, there's Auto SDK discussed in 971 for… 9714, which is in the first line.
So, we have explored together with Tyler and Mike, and I think, like, 7 options.
And this is one of the options when I propose to move this auto SDK as something internal that's going to be… that can be instrumented by OB Bailout or any other kind of eBPF agent.
And, this… so, if you go backwards, because I don't think we have enough time to describe everything.
And it's just better if everyone goes on his own pace. So, I created… this is the PR, which is in AutoGo, to establish these hooks, as internal things.
So that we do not publish a new API that may break. Also, I don't think we even need to… I'm not sure if there's any use case to use the Auto SDK. I look at some code, I think Mike has as well. I have found some past projects, but I haven't found anyone, like, dynamically changing between Auto SDK, manual SDK. I haven't personally found anything like that. If there is some cases like that.
We can also introduce it later, but here, because we are introducing a new hook, I think it's better to keep it internal until we have a demand that needs to be exported public.
So there's also a companion PR for, for, for OB.
yeah, exactly, this one, OB Componion, where I try to… which tests this approach at this, at the new, Meet Probes, yes, new probes, add the new U-pros, and checks, adds some tests, and also tries to… changes, like, the, the go mode to, with the examples to check if everything would work end-to-end with those changes. So, it has, like.
Two, like, one integration test, one end-to-end test, which tries to check if it's working.
I also… there were also some kind of issues around contacts.
And, which was, I think, also kind of a little bit fixed by Ron in, in between when we started to move this kind of into AutoGo. So, this PR, I think, fixes some of them. Not everything is fixed, because I didn't want to kind of, blow up too much this PR, so I just started creating follow-up issues, because this PR is already gigantic. I even considered even, even removing some of the fixes that I already did. I don't know, Mike, if you have some… if you reviewed the PR, if you have some thoughts on it, or not really.
Regarding DPR.
**Mike Dame (Odigos)** 19:00 No, I didn't get to look at the context parts of that yet. I was caught up to everything up until you said the context, and I said, oh yeah, I'm supposed to look at that.
But besides that, everything else is, you know, for… to catch people up, the, the pain is on agents, like… like Obi, I guess Baylor will import it from Obi, Odegos. We'll need these new symbols that we need to probe. It's the same probes that you had before.
I don't know if the, with the context stuff, I do need to look into that if that changes anything, but… when we talk about breaking changes, it's sort of our own medicine here, so we're moving it. Yeah, the question just then becomes, how long do you support both symbol paths? It's a pretty small update. The auto SDK itself, to what you're talking about, making it internal.
Yeah, it really shouldn't be imported by anyone, ever. There's no reason to do it. It kind of just makes people confused and think that they have to do it.
There's ways through the… if you are really looking for, you know, am I… if your app wants to know, am I being auto-instrumented right now? It can get that through just, like, the global tracer path.
So, that's not really a problem.
But then I think David, brought up issues with making… either the tests, or this… I think it was just the tests even making this, part of the root module, so something to consider there. Either way, I think it's gonna move to OTELGO, and we do at least have the symbol updates that we'll need, which should be, this PR here, right? So… Yeah, I… I need to check the context stuff, and I'll ask Brian about it, too. I saw his PR.
But… Yeah, I don't think that this is too much of an OB SIG problem.
Besides adding the new support, right?
**Robert Pająk (Splunk Inc.)** 20:54 Yeah, also, this is about also making support and also double-checking if you don't need it as a public API. So this is why I also want to make sure that we are in line, that we are just, you know, we're just one team, and… Have a common agreement if it's the right approach.
**Mike Dame (Odigos)** 21:12 Yeah, yeah, no one should be using it as the public API, There's no real reason to have that. It's meant to be zero code. The whole point is it's no code, so the fact that it's a public thing right now is, what we were talking about, I think just, like, a relic of how it was first implemented.
And it doesn't need to be that way.
**Mario Macías** 21:41 Okay.
**Robert Pająk (Splunk Inc.)** 21:46 So, what I'm looking is just at least some confirmation from at least some maintainers of OB that this approach is okay. Even if you do not want to, you know, review the autogo APR, just making sure that this is something that kind of is in line, and then we can also add the support, you know, be… is Mario?
**Mario Macías** 22:06 We are already doing this, we are already supporting the OTEL Go SDK. So, yeah, I don't see any reason this extra step is not aligned with Obi. So, in principle, I think it's… Reshef It's in line with what we are… been doing also.
**Robert Pająk (Splunk Inc.)** 22:30 Cool.
**Mike Dame (Odigos)** 22:39 Yeah, and I'll ask you offline, too, if you have the link to that, what that context PR was, because I meant to look at that, too. Sorry.
**Mario Macías** 22:53 the link to watch PR, to watch PR?
**Mike Dame (Odigos)** 22:56 Sorry, the context, bug that Robert mentioned.
**Robert Pająk (Splunk Inc.)** 23:03 I will just add some here, some hyperlinks here, as a bullet.
**Mike Dame (Odigos)** 23:06 Don't.
**Robert Pająk (Splunk Inc.)** 23:07 Give me a sec.
**Mike Dame (Odigos)** 23:08 Thank you.
**Mario Macías** 23:09 Okay.
Cool. So… any other… any other issue you would like to… To talk about any pull request that has been waiting for too long in the review queue.
So… Then, I guess, otherwise, we can… finish this… Sick of the year.
So, happy holidays, or happy December, or see you in January, when everybody's back.
**Rafael Roquetto** 23:56 Yeah, happy holidays, everyone.
**Mike Dame (Odigos)** 23:58 Oh, that is happening.
**Nimrod Avni** 24:00 Bye-bye.
