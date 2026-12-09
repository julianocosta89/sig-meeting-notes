SIG: OpenTelemetry Specification SIG + Maintainers Sync
Date: 2026-12-08
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Jack Berg (Raintank, Inc. – Grafana Labs) 00:02:22 Hi, everyone. We'll get started in 2 minutes today. There's a couple of items on the agenda, but there's room for more topics if you If you want to talk about anything. Also, there are 48 open PRs on the Specification Repo right now, and so, like.
That's a lot of noise, and so if you have anything that you want to cut through the noise, and maybe think is close to a state of merging, or needs some sort of attention, or conversation to get it moving, please add it to the agenda, and maybe we can whittle away at that number.
All right, we're 4 minutes over, so let's get started. Is… is Robert here? Yes, Robert's here. Robert, you have the first two topics, so do you want to take it away? I'll share my screen.
Robert Pająk (Splunk Inc.) 00:04:07 Bye.
Yes, I just wanted you to share. Thanks.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:04:12 Yep. There we go.
Robert Pająk (Splunk Inc.) 00:04:18 Okay, first PR, so I was on the… PC security rotation last week, and based on the things that I see how work, and what are… what is the workload, and etc, I was just thinking about, kind of, improving, making easier, kind of.
More effective process of finding vulnerabilities.
And here's my proposal.
Regarding how to, yes, changes response, the security incident response, and how to triage Make it easier triaging vulnerabilities below high.
My, may be wrong judgment.
is that usually things which are, assuming that they're already scored properly, if they are below or lower, or low severities, most tools can find these, vulnerabilities anyway, and probably we can, I think that handling them on public PRs May just make, we'll just make Our velocity higher in fixing those.
I'm particularly interested in the reasons why this policy Is bad or dangerous?
And I'm looking for feedback. It already has some approvals and support for some Maintainers, but I do not intend to rush or force it, I just want to improve our processes to have better, better yeah, to be better in our processes and make… like, the reason is that I also want to make it more secure. I just also do not want to be in a position… we don't want to be in a position that we discard and treat something as not security problems, because the process is too heavy.
So I just proposed to make the handling easier, just to make sure that we still can agree that things are, you know, security concerns, but just, if they are not that severe, we just make the handling of it a little bit easier.
Any questions or feedback? Anyone?
Okay, then I'm looking for… Reviews and feedback asynchronously? Yeah, go on, Jack.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:06:44 Sorry, I'm just… I'm just processing this real time a little bit, so, Okay, so a security advisory comes in, it's from somebody, you know, we haven't heard of before, and it has a CVE score that they've assessed on their own.
And it's… it's in the triage bucket. And so, ultimately, you know, we're trying to figure out whether we can address this in public, which has less… less process, less hoops to jump through, or whether we need to address it in private, which, you know, requires private forks. Private forks have all sorts of issues, that we've talked about, from a usability standpoint. And so, what… what is the decision-making that needs to… that's needed to determine that we can, that we can address this in public. So, you talk about the score here, so, like, there's a score threshold, and so that means that everybody involved has to sort of agree that the score that's being assigned to it is below this threshold, and you're, like, reasonably confident in it.
And I guess there's maybe a time issue? I haven't gotten through all of your texts as well, but, like, are you thinking that, like, there's a time element of, like, like.
you know, where you try to kind of maybe address it in public only once you think that you're going to be able to address it in a reasonable amount of time? Or are you open… are you comfortable just saying, like, hey, even if we don't know when this is going to be addressed, we can convert this to a public issue and address it whenever, you know, people have time?
Robert Pająk (Splunk Inc.) 00:08:23 This is not prop… this is not proposing at all to convert it to public issue.
This is saying if you… you can address it as a public PR. So I do not propose converting it to issue. I propose still tracking it as a security incident, but when you have the fix ready, open a public PR.
And then, depending… and then also… and also, it should be agreed, even if it's medium or low, the maintainers can still decide that maybe it's so critical, I don't know, it's a core component, it's… I don't know, the hot path.
it's still… it's not like, you know, it's just allowing to make up a review. And then.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:09:04 But not mandatory.
Robert Pająk (Splunk Inc.) 00:09:05 Exactly. And then, when it's merged.
The Maintainers can decide, do they… do they think that it's too… too much noise to publish a security advisory for what?
Or it's better just to close it and consider the security issue, because maybe Mainainers of a given app component just say that they do not want to have, you know, CVs for low and something which is, you know, kind of… they just want less noise. And also, they should still documented in the advisory, they can always reopen it, and then publish later. It will be always in the history. That's the proposal here.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:09:47 Tyler?
Tyler Helmuth 00:09:50 Yeah, I just wanted to say, anything that can make this process smoother would be, like, a warm welcome. We just had a problem with our roof yesterday, where we merged something from a private fork into core, and… it, like, broke the entire release process, like, stuff, like, main wasn't broken anymore. And that's because we can't run actions in the private forks, so we don't know if that commit's actually gonna work or not.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:10:17 Is this some, is this proposal something that the collector, SIG would take advantage of, Tyler?
Tyler Helmuth 00:10:25 Absolutely.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:10:26 Okay.
All right, well, I encourage folks to go and take a look at this, give your thoughts. If you agree with it, approve. If you disagree, Robert is especially interested in dissenting opinions, so please, please share any.
Robert, what do you think about leaving this open for, another 5 to 7 days, something like that?
Robert Pająk (Splunk Inc.) 00:10:49 At least so we'.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:10:50 Yeah, okay. It seems like kind of, you know, at least, in theory, a sort of controversial thing to say that, like, you can address security advisories in public, so, yeah, a little bit of extra time seems good.
Robert Pająk (Splunk Inc.) 00:11:05 I'm not able to merge it anyway, it's entirely soft anyway, I think.
Carlos Alberto Cortez (Dash0) 00:11:09 Right, that's what I wanted to ask, by the way. Riley is taking time off, because it's Christmas, and I don't know whether we want to wait for him.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:11:19 Let's see, who… Who else has permission to merge?
Just right.
Robert Pająk (Splunk Inc.) 00:11:30 Bass factor. Rally's gone, security is gone.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:11:35 What if we, I think we're probably okay to merge this, because… if the TC has, like, majority approval or something like that, because the TC ultimately backstops security, and, you know, we're delegating security, to the… to the SIG security, so, Yeah, I think we can wait for Riley, or if, you know, at least 5 TC members approve it, we can go ahead and merge it, so… Okay, looking forward to approvals on that, or reviews. Josh?
Joshua MacDonald (Microsoft) 00:12:11 I say that's reasonable. I know Riley would like to have more members in SIG security, if anyone feels passionate about this.
I think otherwise he's sort of threatened… implied that we should eliminate that SIG, and then what? The TC takes back over the same responsibilities. So, it's sort of the same.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:12:31 Sort of the same. There's a… The TC is only delegating to a separate SIG if there is a separate SIG. Right now, the TC is just delegating to Riley.
Okay, next topic. Robert, this one's from you.
Robert Pająk (Splunk Inc.) 00:12:51 This one is about clarifying the Maintainers when there's a V2 of API. I created it based on the SwiftCore proposal to archive SwiftCore for V2, and creating a V3.
which I'm not sure is a constitutional decision. And I… I was reading the existing spec.
And, as a… as a non-native speaker, I found it not clear, but Codex also found it not clear, but he understands what it meant, so I just made it more explicit and easier to read. Like, things like latest minor version was kind of awkward, last major.
So I just used, different words to describe the intent.
I, yeah, Cortez also found the original PR and discussions with Ted. I also asked Ted, as a… on private message to take a look at this PR, if it's… if it's what was the original proposal. But what I understand, the thing is, when there's an API, if the old API still needs to be supported for 3 years, which means that for the same period of time, for these 3 years, there must be an SDK which supports, supports it, and have, backport security and backfaces. This is my understanding.
That's right.
Trask Stalnaker (Microsoft Corporation) 00:14:19 this is pre-existing, here, but I don't really agree with bug fixes must be backboarded.
Robert Pająk (Splunk Inc.) 00:14:34 This code was written, but also… but this is for API. It doesn't mean… so, for SDK, it is different. If you make a new SDK, and there's the V1 and V2, there's nothing in the Specification which requires you to make bug fixes for V1, if it's not a new V of the API, I think the crux here is to make sure that the V1, there's an SDK which has, you know, bug fixes and sub-security support. That's my understanding. It's not adding more, you know, more, kind of… guard lays for the SDK, V2, V3, etc.
Trask Stalnaker (Microsoft Corporation) 00:15:15 Yeah, I know, I just wanted to call out that, I mean, my general understanding of maintenance releases is we guarantee security fixes, but, I mean, like, we've done major version bumps in the Java instrumentation.
And we've supported the old one for, you know, like, 9 months, and… Yes, we will target… we will backport some bug fixes.
But, oh man, if we had to backport… if it was a must, we had to backport all, bug fixes, that's… A lot.
Robert Pająk (Splunk Inc.) 00:15:55 My understanding is that this requirement is only for API related, and I think this is in order to discourage making a V2 of API, which.
Trask Stalnaker (Microsoft Corporation) 00:16:04 Okay.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:16:05 Wait, so Trask, yeah, so is… going to that, did you read this portion of the spec as applicable to instrumentation distributions, like the Java agent? Like, you know, API is sort of a nebulous term, because it might refer to, like, any API, but I think in the context of this sentence, there's, like, context clues that suggest that it's about, like, you know, the API set of interfaces.
the corresponding SDK.
And not any API within the OpenTelemetry ecosystem.
Robert Pająk (Splunk Inc.) 00:16:37 Indeed, there's a separate… if you just… Scroll lower, there's a conflict. No, no, just at the end, if you scroll at the end.
You can exclude, and yeah, country packages, country packages available with an API, yeah.
Trask Stalnaker (Microsoft Corporation) 00:16:53 So, I read it as the SDK… the SDK, like the Java SDK, not instrumentation, but I read it as that you would have to backport all SDK bugs Is that not the case?
Robert Pająk (Splunk Inc.) 00:17:10 No, it's not the case. Only for APIs. If you make a… if you, right now, if you have a… if you create a V2 of the API, and you create, I don't know, a V3 of the SDK, which does not support V1, then you still need to support the V1 for 3 years, whatever it means. It can be on the latest SDK version, the latest SDK version also supports V1 of the API, then you need to backport, but if it doesn't.
then you have also to maintain the V2 for the users of the V1.
Okay.
Trask Stalnaker (Microsoft Corporation) 00:17:43 I guess the part that confused me is it says maintaining an older SDK release line, so that… I thought it was about…
Robert Pająk (Splunk Inc.) 00:17:50 Or the…
Trask Stalnaker (Microsoft Corporation) 00:17:51 backporting.
Robert Pająk (Splunk Inc.) 00:17:52 Only for the SDK.
Trask Stalnaker (Microsoft Corporation) 00:17:53 drugs.
Robert Pająk (Splunk Inc.) 00:17:55 Yes.
As well, that's only for this API.
Trask Stalnaker (Microsoft Corporation) 00:18:00 Okay.
It was also hard for me. I'm confused, but that's okay.
Robert Pająk (Splunk Inc.) 00:18:05 I think it's less confu- I think this is less confusing, we can make it even less confusing if you find out how.
But in my opinion, the original census is even more confusing.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:18:18 Yeah, I think, I think this is an interesting question about, like, the intersection of these backporting bug fixes to, to instrumentation and backporting SDK bug fixes to instrumentation packages as well. But, like, the scope of this PR, I do think, is fairly narrow, and it's just trying to, like, clear up some ambiguity around this specific phrasing, like, latest minor version of last major version. Like, and so… you know, I think it's worth talking about Trask, but, maybe orth… probably orthogonal to this PR.
Because I don't think this tries to expand any scope or do anything, it's just trying to, like, fix some pros.
Trask Stalnaker (Microsoft Corporation) 00:19:04 Okay, I think the part that I think is confusing… so I… I didn't interpret it as meaning instrumentation at all, but I did interpret it as meaning SDK, backporting SDK fixes, because of the specific phrasing in there that says maintaining an older SDK release line.
In which case, bug fixes must be backported to that release line. To me, that says… SDK bugs should be… must be backported.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:19:33 Do not… do you not, like, agree with that? So, like, it seems pretty reasonable to me. So, if we were to release a V2… a V2 of our SDK, and, you know, we identified some… and it shared behaviors, it shared bits with, like, the original V1 of the SDK, and we identified some bug in, like, the V2, you know, I would want to backport that to the V1 of the SDK for some period of time.
Trask Stalnaker (Microsoft Corporation) 00:20:01 So we're… are those, like… because I guess the way I look at maintenance releases, is people can stay on those maintenance releases, and there should be no regressions.
But we're not… like, doing new… work there, necessarily, unless it's, like.
a catastrophic bug, or something that, you know… but in general, if it's been working fine for… 4 years.
Is the bug really that critical that has to be backported?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:20:34 Yeah, that's… That's, that's a good… Point, and it's kind of like, you know, getting at the line between bug and security fix, because the catastrophic type of bug is probably getting into security fix territory.
To, say, security.
Trask Stalnaker (Microsoft Corporation) 00:20:53 in the, in the… We have a definition, of when to make patch releases.
And that includes, Like, memory bugs… It's kind of, to me, it's a similar list.
Where it's… what do we say?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:21:18 Are you talking about in the Java core?
Trask Stalnaker (Microsoft Corporation) 00:21:21 In the instrumentation, but we've spelled out, patch releases are only made for regressions, security vulnerabilities, memory leaks, and deadlocks.
Right, we've spelled this out very explicitly, and to me, that's the same list more or less that I would… you know, I mean, backporting to a patch release is similar to, you know, backporting to a… Maintenance release to me.
I wouldn't want… I don't know how many, I mean, how many bugs…
Joshua MacDonald (Microsoft) 00:21:53 I'm sorry.
Trask Stalnaker (Microsoft Corporation) 00:21:54 are getting fixed on the daily, you know, in the SDK repo.
But then you start to argue over what's, you know, something's a bug fix or not.
It… the must language, I don't love, but…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:22:12 So, okay, so what… so the existing language said bug and security fixes must be backported, and so this just, like, carries on that existing language. And so, like.
I still think that it's, like, orthogonal to this PR, which is clarifying the pros, but I do think, you know, based on talking to you just now, like, it would be good to, you know, add maybe a phrase in here that talks about how, like, maintainers have some discretion about what constitutes, like, a bug fix versus, like, feature development. Like, basically, security fixes must be back porches.
Security fixes must be backported. Bug fixes… like.
like, maybe should, but maintainers have discretion. And, like, the discretion is sort of the… those additional criteria that you just described, those deadlocks and things like that.
Trask Stalnaker (Microsoft Corporation) 00:23:03 Yeah, honestly, my preferences may be backported, just… Again, the idea of maintenance.
Grant, like, there's so many things that can be considered bugs that are, like, these little narrow edge cases.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:23:22 Oh, wow.
Exactly. And, like, we're obviously all being, you know, learning about the extent of the bugginess of our code right now.
Trask Stalnaker (Microsoft Corporation) 00:23:31 Yes, yes, agents couldn't find eternal… Edge cases.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:23:37 Right, so… I agree with you. So, like, were you mentioning you were going to open a PR that maybe adjusts this language?
Trask Stalnaker (Microsoft Corporation) 00:23:46 I wasn't, I was just complaining, I was just speaking up to complain. Okay.
I only noticed it because I looked at, you know, this PR here, and I agree, it's unrelated, it's… it's prior, it's pre-existing.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:24:00 If anybody wants to set their agent on, like, relaxing this language, I would review and probably approve that, so… Okay, we're past… the time allotted for that topic, but that's okay, because we have excess time on the agenda. So, the next topic is from Carlos.
You wanna talk about trace continuation strategy?
Carlos Alberto Cortez (Dash0) 00:24:27 Yeah, basically, this is an absurd that Ricardo, one of the Pintel Maintainers, opened some time ago, and he has been receiving some feedback back and forth, he did address the last round of feedback two weeks ago, and I wanted to bring the attention to it.
Long story short, this is about trust boundaries, and when you want to potentially stop propagation.
And then you have a few different options, depending on what… how your application wants to handle this. So, for example, you could decide that everything that you're getting Outside your service, like, no, you will just drop the parent context, you know?
Or you will keep it as a span link, for example. And this requires a new component at the SDK level called Decider, Tracer Decider, if I remember correctly, or Decider. Similar to Sampler, you get… you pass some information to it.
attributes, links, span types, span name, and then it decides… Thank you for that, yeah, it was… And, yeah, the idea is, of course, that you can do something around this to, you know, stop the boundaries, and some SDK deciders would be coming out of the box, similarly to, samplers, like, always on, always soft, part-in-based, etc, you know?
And I wanted to get… and this is the… yeah, can you… you go up a little bit? Up a little… there we are, sweet. So, in this part, this is probably the important part regarding, ingress. When you have this decider, you have three different decisions. Continue is the usual that we have now, like, anything that is, extractive.
we just use. Then we start with links is that, instead of using that, parent… as a direct… the parent context or the propagation context, instead of direct parent, you keep it as a link, or you just drop entirely this.
And there's a section where it's mentioned that you can define your rules, so, you know, you can check for, some attributes, or some name, or something, and then you decide what to do.
That's the important part, and now, the thing that probably I would like people to get a look at, it's one part where it mentioned a new abstract method for Tracer, and that's on the egress.
Which is probably a polemical thing, if we could go a little bit, Below, below, a little bit more… oh, there we are.
There. Tracer applied a greatest continuation, and basically this is… This will be polemical, and the… And disclaimer, I was reviewing this, and then I realized that I would like to get other people's feedback. I don't only to review this. But long story short.
This is kind of a wrapper for Inject.
And then it would apply the rules.
I'm not sure I feel like this is the best way to go, like, instead of accessing the composite propagators.
Object, you just go and do this thing here, and it will do the checks for you.
And that's it, yes. The rest of the details are in the tab. Please review. As I said before, this tab has been open for a little while. You might review that.
he provided some feedback, if I remember correctly, and that's it, yeah, we need more eyes on this. And I will continue with my feedback, with my review and my feedback later on, but it could be great to get all at the same time, because it has been two weeks since the last, feedback, being applied that Ricardo did for this.
Sorry for talking too much.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:28:07 Hey, Carlos and Josh, rather than inventing a new component, could this type of, decider functionality be incorporated into a sampler? I guess, when is a decider invoked, and what's its rela… like, what's its invocation relationship to… to sampler? Is it invoked in, like, the same part of a span?
Or at the same time? And, like, would implementations essentially just, like, invoke the sampler, invoke the decider, sequentially or something?
Joshua MacDonald (Microsoft) 00:28:46 I feel like I asked the same question, on the PR, and it might be… I can't remember the answer.
Carlos Alberto Cortez (Dash0) 00:28:53 Yeah, I have details for that. Basically, it's that, The sampler only uses… it's called after the decider. The decider is only what to do. Do we put… Conceptually speaking, do we take the propagation context and we put it in the context, or we just reset that? And then it goes the sampler.
So the sampler, you know, it's, like, goes after.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:29:20 Could they be… could they be merged, though? Because, like, Sampler returns… sampling result.
And, sampling result could, I guess, in theory, be expanded to include an adjusted context?
Carlos Alberto Cortez (Dash0) 00:29:36 That could be considered, I'm not sure that would be the way to go, but yeah, if you think that's a good point, yeah, I can probably… well, I don't know whether… when is the next sampling call, and mention that to Ricardo as well.
Whether that can be explored. My gut feeling, honestly, is that it won't be a… it won't be nice, but… Probably would explore it, just in case, you know? Best case.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:29:58 I guess… I guess the reason not to would be if, like, the concerns are… always orthogonal. Like, if a decider is always making decisions based on things like span kind, like, whether it's, like, a messaging parent or something like that, and samplers are always making decisions like, hey.
like, what's the probability that I should sample, or like, you know, what are the routes that I should sample? Things like that. Then, merging them together, you'd have to find a way to, like, attach all of those decider, functionalities to all of your existing samplers.
Like, so you'd have to say, like, oh, parent-based sampler now, like, accepts, like, a root sampler, and a this, and a that, and also some sort of criteria for the decider.
And trace ratio-based sampler has to accept, like, a ratio and also criteria for the decider. And composable rule-based sampler has to accept rules And also, criteria for the decider. So, that would be a reason to keep them separate, is if their concerns are, like.
almost always orthogonal from each other.
Carlos Alberto Cortez (Dash0) 00:31:11 Yeah, so my impression is that the details when implementing such thing will be hard, but I think it's… we need to go back to the… design room, and yeah, check on that. But I will pass this information. I can leave a comment.
Myself on this one, whether this is something worth discussing.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:31:29 So, just some general feedback, too, is, like, this is a… this is a big, complicated document, and… I think to get work like this done in OpenTelemetry, that has, like, a lot of implications, it's gonna have implications on the API, it's gonna have implementations on the SDK, it's gonna have implications on instrumentation, on configuration. It's literally, like, across the board, and so I think some sort of… more organization is going to be needed to get support and keep things moving from this. Like, you know, I haven't… I don't think I remember Ricardo coming to this and talking about this very much, but, like, if it's just… if Ricardo is operating under the impression that, like, you know, people are just going to review this OTEP and then it'll happen, it'll just sort of die.
Like, somebody needs to take ownership and collect other people to work on this and keep things moving along, or else, you know, the… it'll reach the same conclusion that so many projects do in OpenTelemetry, which will… it will quietly lose interest.
Carlos Alberto Cortez (Dash0) 00:32:39 Yeah, I think, yeah, this is the reason why I'm coming here now, and I will provide some of this feedback to Ricardo, yeah. And if… I think that's a good piece of feedback.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:32:50 Is it… is it appropriate for the sampling SIG to sort of, like.
like, is the sampling SIG super busy with other work right now, or is the sampling SIG, like, an appropriate place for people that are interested in this to, like, come together and work on moving it forward?
Joshua MacDonald (Microsoft) 00:33:08 Yes, and I guess I approve this sort of on this… on the… with this thinking that it's an OTEP, there still needs to be prototypes, and maybe the point you made, Jack, would fall out of those prototypes. Like, this makes more sense as a sampler.
I do always encourage people to come to Sampling SIG. It's rarely full, and it rarely finishes a whole hour, so… but there's usually a good conversation topic, and this would be one of them.
Yeah, and I also had a feeling this was overlapping with the work that Lyudmilo is doing right now, and I'd like to see her comment on that.
Carlos Alberto Cortez (Dash0) 00:33:41 Yeah, that would be great, too. By the way, Jamac, do you have a call this year? I hope you don't cancel the call next week, because you don't have a call this week for the something group.
Joshua MacDonald (Microsoft) 00:33:50 Not this week. And I recall talking about not doing it next week, right, because it's the last day before, you know, a day before a holiday break for me, so I think we're postponing until mid-January on this.
Carlos Alberto Cortez (Dash0) 00:34:04 Okay, in the meantime, I can just provide the feedback to Ricardo, and if anybody else has… opinions. I still need to provide my own feedback on some parts of the second half of the document, but good eyes could be great.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:34:18 Yeah, and…
Joshua MacDonald (Microsoft) 00:34:18 Anyway, last week's… last week's sampling SIG, we did talk about the topic from last week's Spec SIG, which was the topic of trace verbosity, and it was a good conversation, so we're happy to take on topics like that.
Carlos Alberto Cortez (Dash0) 00:34:31 Nice.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:34:33 Yeah, I think it's good to remind ourselves what, what Josh said, which was, you know, this is an OTEP, and, you know, there's still a lot of work that has to be done downstream of the OTEP, and so, like.
what are the signals we're looking for when, like, an OTEP is ready to merge? Like, how perfect do we have to be? Or, you know, can we get pretty close? Can we get, like, conceptually, like, in the ballpark? And then, you know, merge it and let the sampling SIG run with it from there? So, I think my signal… everyone's gonna have their own criteria, but I think the signal that I'm looking for is that people that are like, trace experts in the community have reviewed this and given their approval, and then, like, at that point, like, sort of, it is sort of bubbled up and, you know, and then I would review it and approve it as well, probably. So… Yeah, looking for other trace experts to… to sort of take the lead.
Carlos Alberto Cortez (Dash0) 00:35:33 Perfect. Yeah, okay, so I will, pass, this feedback, to Ricardo, and yeah, let's see how it goes.
equipping the.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:35:40 Yeah, thank you.
Carlos Alberto Cortez (Dash0) 00:35:41 Yeah, we can, restart the conversation with something SIG.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:35:48 Alright, David, you have the last topic on the agenda, and we have about 15 more minutes, so if anybody has other topics, consider adding them.
David Ashpole (Google LLC) 00:36:01 We'll see, this might take 15 minutes.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:36:03 Right.
David Ashpole (Google LLC) 00:36:05 And I… I hated opening this issue, I'll just say. But so, I was… I've been working to try and stabilize the… Attributes Advisory Parameter for a few weeks now.
Cleaning up spec language, cleaning up some implementations.
And… I was trying to use it in GoContrib, And realized that I couldn't.
So the case I ran into is that go hotel HTTP allows Dynamic attributes to be provided by users.
in… we call it a labeler, but it's in similar fashion to the contextual attribute, OTEP, that we've all been discussing for the last 6 months.
you pass something in through the context, and then the instrumentation grabs those extra attributes and passes them to the API for you, so that You can kind of work around the fact that the instrumentation hardcodes all the attributes and provides some extra ones, right?
But if you use default attributes, or the attributes advisory parameter, With the intent of Making some of the attributes that the instrumentation passes default off.
Right, or opt-in.
Then you lose all of the users.
attributes as well that are provided dynamically, because the attributes instrument advisory parameter is passed at instrument creation time, and is a static list of the Attributes that you want enabled by default.
So… it's super late in this process, right? We've already had this spec for, like, a year.
So I'm really hesitant to change it, but I wanted to at least raise the topic for discussion.
There's one… so there's a few… I gave a bunch of examples that… I could find with AI, right? So this is a pretty common pattern across languages, having dynamic attributes in some form.
There's a second pattern that Is implicated if we switch it.
Right, so right now, it's a list of the… Ones that you want to keep, and the rest get disabled by default.
You could also… Have a list. We could instead switch it to be a list of the ones you want to be opt-in.
the one case that is on the flip side of this that would be impacted is, the way that Java records its attributes.
Is by always keeping the same bundle of attributes for traces and metrics.
And… Apparently that would be, like, a little bit less performant.
If we switched it to be a list of opt-in attributes.
But I wanted to ask the question of whether we should change at this point.
Or if there's other things I haven't considered.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:39:04 So, I have two thoughts off the cuff. One is, is that, somebody opened an issue related to this a while back, where they were complaining about the ergonomics of using attribute advice in views. Because basically, like, if you want to select an additional attribute, which is outside of that advice set, you have to list all of them in the advice, plus, like, the additional ones that you want to include. So you need to have, like, knowledge of semantic conventions.
And it's just, like, it's unpleasant. Like, wouldn't you… wouldn't it be more convenient to just, like, say, hey, in addition to all the stuff that I have, also include this?
So, like, that's kind of similar to what you're talking about here with, like, opt-in attributes.
David Ashpole (Google LLC) 00:39:56 Yeah, it's like, I guess that part is, unfortunately, for better or worse, already stable. My thinking is, if we wanted to address that, we would probably do something similar to what we did for… to what we're doing.
For, mergable views.
Where we kind of introduce, like.
A mode or a toggle where you can get reasonable.
Like, the view is still an include-exclude list.
But it would be nice if the behavior, if I said include, was a diff from the default, rather than a replacement entirely.
Right. Like, we could introduce a new mode for that.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:40:33 A new mode, or just, like, an entirely new property that was, like…
David Ashpole (Google LLC) 00:40:36 for that.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:40:36 Yeah, and you couldn't have both at the same time, they were mutually exclusive. But, like, yeah, it's kind of ugly, and cluttery.
David Ashpole (Google LLC) 00:40:43 I think it's… this… this is an orthogonal question, I think, where it's just about the… just how we… how we decide, to pass in opt-in or opt-out attributes, to the API.
But I agree, it's kind of… There's similar ergonomics, and… Anyways.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:41:03 Yeah, yeah. And then the other thing that I was gonna mention was about, So, you know, you were saying that for the Go HTTP instrumentation, it's, like, dynamic at record time. There's this labeler that records the additional dynamic attributes, and it's, like, it's too late, right? So, like, the labeler, it doesn't inform the instrument instantiation, where, like, the attribute advice is set.
And I guess my question to that is, like, why? Like, why… Why couldn't, like, the instrumentation be refactored so that, like, a labeler is provided at instrumentation initialization time, and is able to inform the attribute advice, and with, like, additional keys? And then also, that same labeler is evaluated at runtime to, you know, extract additional contacts and add as attributes.
David Ashpole (Google LLC) 00:41:57 Yeah, yeah, I was actually… the first thing that popped into my mind was the, propagator API, where there's, like, a keys function.
And then you still have the… the map, like, dynamic stuff later, but you're expected to obviously only provide your keys.
I had that idea, I think it… if you're trying to use this with baggage, There's still, like, a… An actually dynamic case?
It's in…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:42:27 You don't know which keys…
David Ashpole (Google LLC) 00:42:28 I don't know what people are using. Right. In terms of our packages, it's one of the most popular Go packages.
So it's… I… I'm a little… like, totally we could… you can work around it, I think.
And in the future, like, I want this all to be replaced with contextual attributes, because that's the… the generalization of the pattern we're already doing. One… I think option number two that you're sharing right now is, We could make it so that context scoped attributes.
Are not impacted by the… Attributes Advisory Parameter, so that those just always pass through And it doesn't matter what you set for your advisory parameter.
That would fix it for us in, like, 6 months, or whenever… context, scope, attributes land, right?
It doesn't help our labeler.
I guess? Because we still have to use the API today.
But that's, like… that was the best I could come up with as a, like, way to make this work.
without… Either breaking our current users, which is totally within the realm of possibility, or… Changing the API that we've been working to stabilize.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:43:48 That doesn't seem bad, like what you proposed with contact-scoped attributes being sort of separate. So, like, you know, you could, you know, you just kind of, decide that advice is an instrumentation concern, and so the advice is always going to be set by instrumentation, and, you know, normally it just, like, comes directly from semantic conventions, so you don't try to touch that. And… you know, context, scoped attributes come from the user. And the final attributes that land on, like, the metric are a composite of, like, what the instrumentation wants and what the user wants. And, you know, two different sources, two different configurations.
Trask Stalnaker (Microsoft Corporation) 00:44:31 Do context-scoped attributes… does the proposal already include, Like, a way to stamp Attribute as, like, low cardinality, or that you want it on metrics?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:44:46 not low cardinality. That was something that was, like, you know, we were going to explore in the prototyping phase. But it's like, you know, a lot of stuff was left undone in context-scoped attributes, like waiting for languages to, like, uncover problems and try to address them in, you know, whatever way they see fit, and then, you know, let the best ideas bubble up.
You know, for the Java implementation, what we did with context-scoped attributes for our prototype is we We gave a signal-specific selection of, you know, so for traces, logs, and metrics, each of those, you can have a selection where you say, the input is your scope and your attributes, and you get to select which attribute keys for that scope and that set of attributes are retained.
from the context scoped attributes. So, we do have the expressiveness to say what you said, Trask, where it's like, you know, for metrics, I want these attributes From context-scoped attributes to be, assigned to the metric.
But you don't… it's not based on cardinality.
Trask Stalnaker (Microsoft Corporation) 00:45:56 One of the qualifiers was, Signal type, or how do you know if it's a metric?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:46:02 So, it's just, like, at configuration time, you have separate, like, predicates, one for traces, one for logs, one for metrics.
Trask Stalnaker (Microsoft Corporation) 00:46:09 Oh, you could… Oh, okay.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:46:09 You could have those predicates, like, the same predicate for all cases, or you could have metrics be different.
Trask Stalnaker (Microsoft Corporation) 00:46:15 Makes sense.
David Ashpole (Google LLC) 00:46:21 Yeah, so I… yeah, as I said, I think that's definitely a viable path we could take. It does mean that, at least for Go, we Can't adopt the… Attributes Advisory Parameter until Context scoped attributes lands.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:46:37 I think you could, you just, like, you just can't… like, take this, like, HTTP case, it's just, you know, you can solve the labeler.
Situation, because you could go in a direction where the instrumentation is initialized to, you know, be able to, you know, have the keys that the labeler is going to attach at initialization time, but you can't fully solve it, because you want to be able to get, like, this baggage case.
David Ashpole (Google LLC) 00:47:01 Yeah, I mean… like, I'd like the labeler to go away if we're gonna have context-scoped attributes, so I'm, like, slightly hesitant to go introduce a new labeler, you know, a few months before we're gonna take it away, like… Yeah, I agree. There's questions, like, the GoSIG has to answer here as well.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:47:21 What's, like, your absolute, like, simplest possible thing that would allow Go to get what it wants on the shortest timeline?
David Ashpole (Google LLC) 00:47:35 Oh, hmm, that's a good question. I… I don't… I don't know if that's the important question. I feel like… When I, when I first…
Tyler Yahn (Splunk) 00:47:46 I think I might… can we turn that around on, like, Java? Like, I'd rather ask the question of, like, how are you doing it? Like, how is the… instrumentation in Java, providing dynamic attributes for users.
And resolving that with advice.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:48:03 Yeah, that's, like, so, Trask, maybe you can get into what we do with the instrumenter a little bit, but, like, so, the reason I posed that as a question was just because, like, if we think context scope attributes is an important part of the future, then, like, the way to, like, get to that future faster is to, like, prototype those.
And, and so, like.
that's… that's what I think we ought to do, and, like, that's been a priority of mine, is, like, you know, seeing that, that thing move forward. But in terms of what we do today, like, Trask, do we have any analog of this, like, labeler in the instrument?
David Ashpole (Google LLC) 00:48:40 scroll up, there's a Java section there that, I don't know, maybe… maybe will help, refresh your memory.
It's correct.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:48:50 Set attributes advice. Attribute Extractor includes user-supplied extractors.
So…
Trask Stalnaker (Microsoft Corporation) 00:49:02 Yeah, so, I mean, I don't… We don't have anything… Like that from a dynamic attribute.
like, automatic dynamic attribute perspective, I mean, people can, if they need to add a… SDK… span processor, or metric, or something like that.
But… Yeah, I don't think there's a simple way today to solve that.
Of getting anything onto metrics beyond what we set as the attributes advisories.
But honestly, we have not… Had any user… Complaints or requests about that.
Tyler Yahn (Splunk) 00:49:52 So if a user wanted to translate baggage into attributes, like, they can't do that today?
Trask Stalnaker (Microsoft Corporation) 00:50:00 We have a component to do that, but… Yeah, the advisory is going to… Win out there, right?
So…
Tyler Yahn (Splunk) 00:50:13 Okay.
So it sounds like the same problem exists there as well.
Trask Stalnaker (Microsoft Corporation) 00:50:18 Yeah, yeah, we just haven't had any users.
Notice.
David Ashpole (Google LLC) 00:50:25 Or I think…
Tyler Yahn (Splunk) 00:50:25 It sounds more like this is a systemic issue, not necessarily, like, a Go issue. I'm guessing, I don't know if other folks on the call from other languages can weigh in on that.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:50:37 it's pretty nuanced. Like, you have to be exercising a couple of things in tandem. Like, you want to be able to extract include additional attributes from advisory parameters, or that would be excluded from advisory parameters, and be trying to, like, extract custom contacts from baggage or something like that.
Tyler Yahn (Splunk) 00:50:56 Well, I… yeah, but I'm not exactly sure if that's the case. Like, it may be nuanced in this example to synthesize, like, an example for you, but, like, I think it's foundational to the attributes advisory.
API and, like, functionality, and I think that's what David's getting at, is that, like, we're about to go stabilize this, and if we're, like, foundationally not able to express something that we need to do with that API, like, let's… let's pause and… Determine if there's a path forward, and, like, what's that path forward to express that?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:51:26 I agree, I'm just trying to explain maybe why, like, folks maybe haven't encountered this.
David Ashpole (Google LLC) 00:51:31 I think?
My… My impression from looking at it was that some languages have used the advisory parameter for a long time.
And there is a sprinkling of issues out there that say that, oh, it's not enough just to enable the dynamic attribute, you also have to go turn it on via a view.
And so, for languages where that's already the norm, and people encounter this, like, there's a… the workaround is, like, use a view to turn the attribute on.
And so… like, for Go, we… because of our versioning and stuff, we don't have usage of the default advisory parameter in our APIs yet. And so for us, like, we're looking at this going, oh, like, actually, we're gonna have to break some users, if we, like, switch to this new API.
But maybe other languages have already been using it for a while, and so that's not, like… That, like, breaking behavioral change isn't a concern, right?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:52:30 So that's a good point. So I guess, like, you know, if I understand correct, there is an escape hatch done. You can just use the Vue API.
To get the exact attributes you want.
David Ashpole (Google LLC) 00:52:40 Yep.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:52:42 It's just… unpleasant.
David Ashpole (Google LLC) 00:52:45 Well, it's just gonna surprise some people.
Tyler Yahn (Splunk) 00:52:47 Does that require, like, a wildcard thing? Or, like, just how does that work with, like, baggage, though?
David Ashpole (Google LLC) 00:52:53 for baggage out. I think the baggage cases may be… pretty speculative. I think the more common case is… I'm extracting something fairly basic from an HTTP request.
Tyler Yahn (Splunk) 00:53:05 Yeah, I guess I… just more, like, dynamic keys, right? Like, we're using baggage because it's a really well-known issue, but, like, I could totally see as well that, like, there are other, like, ways to annotate things coming in that are not a priori, like, known at startup time.
And so it's like…
Trask Stalnaker (Microsoft Corporation) 00:53:20 I've known, I would worry about the cardinality.
Tyler Yahn (Splunk) 00:53:24 Oh, I mean, yeah, I would too. Especially for, like, metrics. But, like, if these are things that are going on, like, other telemetry signals, or if you have a way to clear memory, like, yeah, I think that there's… I think there's use cases that, like, it could happen. I agree, like, I think the cardinality becomes really important there, but, like, I do wonder that, like.
Even in the baggage situation, right? Like, the baggage situation could definitely explode things, so it's not really ideal. But… it's like, if you can't solve that with a view, then I guess that's more my question, is like, is that the answer that most of these other languages have done, is just use the view?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:54:00 I think what I'm hearing is that you can solve it with a view. If I understand all the components right, you can't solve it with a view in Java.
And probably, in theory, in Go as well, but, like, if I understand David's point correctly, like, the problem is, is that, like, if you want to start migrating the Go instrumentation to be setting this advice, as soon as you do that, you're gonna have, like, a breaking change for the users, because they previously were getting their labeler values, like, automatically included, and now, as soon as the instrument updates to set the advice. Now they have to use a view to get the behavior that they were getting before.
David Ashpole (Google LLC) 00:54:39 Yeah, that's.
Tyler Yahn (Splunk) 00:54:39 Yeah.
Is it… sorry, go ahead, David.
David Ashpole (Google LLC) 00:54:43 No, that's all I wanted to say.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:54:45 I understand, yeah, so, like, I get why.
Tyler Yahn (Splunk) 00:54:48 If that's…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:54:49 adopt it?
Tyler Yahn (Splunk) 00:54:50 If that's the case, I don't see that as too big of a problem, honestly.
Like, if there is a way to solve this with a view.
then, like, that instrumentation is not stable. Like, we're trying to stabilize it. So, like, that is something that, like, we can work through.
It may take us a little longer to go through that process.
But, like, if there is an escape hatch there, then I think that that's a solution that we should try to go for. But if it's, like, if the view can't solve the dynamic keys problem, then that's… that's not really… viable, is the thing.
David Ashpole (Google LLC) 00:55:22 I'm actually mostly… like, Tyler and I and the Ghost SIG can work… can figure out what to do, like, in the short term and long term. I think the questions I'm trying to ask here are, one is.
is… do we have the right API? Is listing the keys that you want to keep the right API?
My, my first… like, we've had this for a long time, so it's normal. My gut reaction to finding this was like, oh, that's weird, because really what the instrumentation is trying to do is to turn off some things by default, right? So my gut reaction was, we have the wrong API.
But I know that there's a lot of… that there's some nuance there, and it impacts, I think especially the way Java writes your instrumentation today. So I wanted to bring it and understand if… If that's even a viable path that we should consider, or if it's, like.
would be too painful. Like, obviously there's some amount of pain for Go. And then… Like, we're talking about… you know, well, you can enable it via a view, but that's also the question that we should try and answer, I think, is… Is that the, like, if I, as a user in general, like, today with labelers and stuff, or tomorrow with default, or with context-scoped attributes, if I want to provide some additional attributes dynamically.
is the expectation that I… Long-term, should have to go enable it via a view.
Or is… is, like, the expectation that if I pass a context scope attribute, it should get turned on, generally. Or is that… I guess that's part of the context scoped attribute API?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:57:03 So I think you… I think that's a good question, like, is this the right API? Like, especially when we're considering stabilizing something, like, we want to gut check, is this the right API? There's two APIs we have. There's, on the instrumentation side, there's, like, set attributes advice.
And then on the view side, there's, like, set which attribute keys you want to, like, retain. And the view side is stable.
the API side, or the instrumentation side is, you know, in proposal, and then there's an interaction between, like, the data from this and views. And, so I actually think that this API, like, set attributes advice, is probably correct.
I don't have a problem with instrumentation saying, like, hey, according to these semantic conventions, these are the attributes that, like, that, you know, I should, you know, I should keep by default.
And the questions, in my mind, are whether the Vue side of things, the Vue API itself is correct, and whether the interaction between that… the views and the data from this are correct, from the instrumentation API are correct.
But this, this actually seems… like, this… this passes my, like, my smell test of, like, you know, what instrumentation should provide.
Trask Stalnaker (Microsoft Corporation) 00:58:23 Well, it lines up with the current view configuration, where you list the attributes.
That you want to include?
David Ashpole (Google LLC) 00:58:36 That… whoop.
Was it… I'm… maybe I'm misremembering. Oh, yeah, that's right, isn't it? Is it included?
Trask Stalnaker (Microsoft Corporation) 00:58:43 Gamble.
David Ashpole (Google LLC) 00:58:43 Or is it just an include right now?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:58:48 It's insult.
And declarative config, it's include-exclude.
And this is glob pattern matching, so it's like, each one of these is…
Trask Stalnaker (Microsoft Corporation) 00:59:01 Oh, God.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:59:01 a list of.
Trask Stalnaker (Microsoft Corporation) 00:59:06 So the metric view attributes… Can you go back to the… metric view attributes.
So, attribute keys is include, exclude. That's interesting.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:59:27 That's pretty expressive.
David Ashpole (Google LLC) 00:59:30 what I… I think the question… the debate here is… is, in a sense, whether this is… an include list or an exclude list, right, in the API. It feels like it would be… More than necessary to have both.
Tyler Yahn (Splunk) 00:59:47 Yeah, I kind of think that's… that's what it's coming down to as well, right? Like, the… you're talking about the Advice API?
Yeah, I agree, because this kind of goes back to what Jack's point was, was like that whole, like.
mechanics of including attributes on top of defaults? Like, is this… API may be right, but, like, is the functionality the API provides right?
Jack Berg (Raintank, Inc. – Grafana Labs) 01:00:07 Exactly. Like, the API seems right, because it seems to mirror semantic conventions. That's, like, that's, like, a positive point, but it's like, is the interaction with that in VueConfig correct?
Like, the behavioral interaction.
Tyler Yahn (Splunk) 01:00:22 Well, no, I was saying, like, is there an additional part to this API that's missing as well?
So, like, like you're saying, it follows semantic conventions, and it allows expressiveness of semantic conventions, but, like, it doesn't allow, like, an end user to come in and say, like, I also want these things, and to bundle them in addition to whatever the default ones back in from instrumentation are.
Jack Berg (Raintank, Inc. – Grafana Labs) 01:00:43 Yeah.
Yeah, okay. So… I gotta… I gotta be time police. So this… this is a good discussion to have. If you have concrete thoughts, let's… let's follow up on the issue.
Yeah, okay.
Thanks for coming, everyone.
David Ashpole (Google LLC) 01:00:58 Thanks.
Trask Stalnaker (Microsoft Corporation) 01:00:59 I…
