SIG: Semantic Conventions SIG
Date: 2026-11-30
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Liudmila Molkova 00:01:39 Hello!
Good morning, everybody.
Christophe Kamphaus 00:01:42 Good morning.
Trask Stalnaker (Microsoft Corporation) 00:01:46 Well, that's…
Serkan Kenar (Microsoft) 00:01:48 Good morning.
Trask Stalnaker (Microsoft Corporation) 00:01:49 Up the right angle.
Ayyy.
Let's give one more minute here.
And then we'll get started.
Serkan Kenar (Microsoft) 00:03:08 Can I ask a quick question?
Trask Stalnaker (Microsoft Corporation) 00:03:11 Yeah.
Serkan Kenar (Microsoft) 00:03:11 If you want to give us, like, proposed agenda items, we need to enter them in the document, or before the meeting?
Trask Stalnaker (Microsoft Corporation) 00:03:19 You can add them right now.
Yeah, yeah.
Do you have a link?
Serkan Kenar (Microsoft) 00:03:23 Yeah.
I just want to discuss… this issue.
Okay, let's mute it now.
Thank you.
Trask Stalnaker (Microsoft Corporation) 00:03:33 Yeah.
Cool, let's get started. Ludmila, do you want to… Share for this?
Oh, Ludmila stepped away. Okay.
Liudmila Molkova 00:03:55 Sorry, I'm back.
Yeah, actually, no, can you just open the link, and…
Trask Stalnaker (Microsoft Corporation) 00:04:06 Yeah.
Liudmila Molkova 00:04:08 So, what we talked about last time, if you scroll all the… oh, sorry, this is the wrong link. I think this is 10-153, It's the issue, it's fixing 1053.
Oh, yeah, sorry.
So, if we scroll down all the way, so pretty much what we discussed last week, The, the, the version on the bottom?
So we wanted to kind of mix the namespaces, and we wanted to, show the version in individual pages in the skibbi URL.
So what it means is that we would need to, build an Uber registry.
The something and some con for a baby on a teleo that… brings all the dependencies together, offer the right conventions, build the Uber thing, And… doesn't even need to… we don't even need to publish this schema URL. This is not… Doesn't need to be a schema URL.
The tricky part, that it's not possible.
Yet, in Viva, because of some minor… Things we decided not to do, because we didn't think we needed them.
But it means that we kinda got stuck on this.
For a bit. We can do dirty hawks.
But… To name a few.
There is… two places where AWS conventions are defined, and it may go against what we discussed before. So there is AWS, like, AWS Lambda, or SRE in the core, and there is AWS Bedrock Refinements in GenAI.
So, we have conflicts and namespaces, and in theory, this merge could be trivial, and we can hack it and not LIO, but I'd rather not add hacks there.
So I kind of want, your thoughts and… agreement that it's a good idea to have an Uber register in Semantic Conventions.
And this is the right place for it.
Trask Stalnaker (Microsoft Corporation) 00:06:48 Does that unblock the work?
Or it's still blocked by the Weaver stuff, wherever we have that Uber registry?
Liudmila Molkova 00:06:58 Yeah, yeah, but I mean, it's… it's relatively easy to unblock Weaver, I can make a change, we'll review it, we'll release Weaver, it just will take… Sometime.
Okay. Probably a matter of weeks.
Trask Stalnaker (Microsoft Corporation) 00:07:10 And so the question is if we consider this, like, an official artifact that we… Publish out of Semantic Conventions versus just a Temporary artifact that we use for generating the documentation site.
Liudmila Molkova 00:07:29 The question is, we probably need to do the Uber registry, right?
if… Are we comfortable having a dumb?
This, the Uber Registry in Semantic Conventions.
Trask Stalnaker (Microsoft Corporation) 00:07:45 What, what would be the other usage for the… having the Uber registry outside of Docs?
Christophe Kamphaus 00:07:53 It was code generation, wasn't it?
Liudmila Molkova 00:08:01 Right?
So it's… it's probably language-specific, but Trasky wanted to have, like, GenAI together with the rest of Semconf, right?
Trask Stalnaker (Microsoft Corporation) 00:08:13 In the documentation.
Liudmila Molkova 00:08:17 Oh, no, no, you asked about different… Use each other than documentation.
Trask Stalnaker (Microsoft Corporation) 00:08:22 Yeah.
Liudmila Molkova 00:08:22 Christoph is saying that, let's say, Java Semantic Conventions artifact.
would generate that.
Trask Stalnaker (Microsoft Corporation) 00:08:31 Oh, I see.
I was imagining we would have a different artifact per registry in Java, due to the versioning… Okay. Because each one has its own version.
And so far, we've aligned the version of the artifact with the version of Semantic Conventions.
Liudmila Molkova 00:08:56 Okay.
So… There is no obvious usage.
bad documentation.
from my perspective, this is compelling enough.
It doesn't need to be… it doesn't need to be strictly versioned or published.
But, like, as an end user, if I go somewhere, I should be able to see all the open telemetry-governed conventions together. This is also our place to enforce policies if we need to.
Trask Stalnaker (Microsoft Corporation) 00:09:38 Oh, like, the overlapping policies kind of question with, like, AWS?
Liudmila Molkova 00:09:44 Yeah.
Well, the worse, like, if some conventions decide to adopt some new naming pattern, or something else.
Trask Stalnaker (Microsoft Corporation) 00:09:55 Oh, if.
Liudmila Molkova 00:09:56 We're…
Trask Stalnaker (Microsoft Corporation) 00:09:56 If they're not using the same Rego stuff.
Liudmila Molkova 00:10:00 not using the same rego stuff, yes, decide to… do something that… that wouldn't work, or… The duplication is an interesting question, we won't detect it, obviously, but we can try.
Trask Stalnaker (Microsoft Corporation) 00:10:18 And so that… the one in Semantic Conventions wouldn't have a version number associated with the Uber registry, it would just be… off of Maine.
Liudmila Molkova 00:10:31 Yeah, I'm thinking that eventually we probably… get to some platform up until Emmetry release, right? The packaging SIG would maybe eventually say, okay, everything is aligned to this version of the Subaru registry, maybe it's versioned in a funky way with a year or something.
But, I don't think we have to do this now, but eventually, probably.
Trask Stalnaker (Microsoft Corporation) 00:11:03 Cool, I think as long as we're not, Versioning it, and, like, releasing it.
Then, the… there's no… There's no risk.
Basically, of… keeping it in Semantic Conventions. Not that I'm necessarily against versioning and releasing it, but that, I feel like, would require, like.
a little bit more thought, yeah. I'd want to be sure, since, we wouldn't want to… yeah.
So if it doesn't require doing that, then I say just go for it.
Liudmila Molkova 00:11:42 Okay. Awesome.
Yeah.
So, thanks, then I'll, follow up with the Weaver fixes, and we will… Move on.
So, the second one is… We are done with all the blockers in some conf, core repo with the V2 migration.
We untangled all the difficult pieces, so I wanted to switch us to the shared templates.
it's not the full list, there is one more thing to decide that I haven't prepared for, but this is a small list of just catch-up issues that we fixed in Semconfident. All of this is a trivial thing, for example, the… the multi-line descriptions.
So, I'll… I'm asking folks to take a look, there are some examples.
This hard…
Trask Stalnaker (Microsoft Corporation) 00:12:56 Doesn't… I was just wondering why I didn't get a notification for this, but I think it… maybe before we added the… Semcom?
Maintainers here?
Liudmila Molkova 00:13:12 So… oh, interesting.
It should have…
Trask Stalnaker (Microsoft Corporation) 00:13:16 Adoptate code owners.
Liudmila Molkova 00:13:18 Alright, and I should have a PR for this.
Trask Stalnaker (Microsoft Corporation) 00:13:24 Okay, yeah, yeah. Oh, spec Semcon, Spec Semcon… Oh, I see, that's only for those, okay, and then this is… Yeah, yeah.
Liudmila Molkova 00:13:42 Yeah, I'll also bug Josh, but essentially, these are the small pieces. There is a bigger piece of… do we update, We have two parts. The attribute registry, attributes and entities registry is done with one command.
And it generates the layout for the registry, and there is another command that just updates snippets.
there is a separate question of, do we do this together? Do we do them separately? How we keep the links working? Let's talk about this next time. For now, I just have a bunch of tiny fixes.
Trask Stalnaker (Microsoft Corporation) 00:14:22 Okay.
Cool. Will you… odd… the reviewers…
Liudmila Molkova 00:14:31 Yeah… Yes, I will.
Trask Stalnaker (Microsoft Corporation) 00:14:37 Okay, we just added… we didn't… do we want SEMCOM approvers or SEMCOM maintainers?
Should we decide on that?
Liudmila Molkova 00:14:49 Give me one sec, So we merged the PR… let me send you the link, We merged the PR in the admin repo.
And it dictates what we did, yeah. And…
Trask Stalnaker (Microsoft Corporation) 00:15:07 Okay, some combo perverse, okay.
Right. Cool, so… so we just need to update the code owners here, but, I don't think that will… Oh, you have it.
Oh, yeah, I might be able to approve it.
Liudmila Molkova 00:15:20 88.
Trask Stalnaker (Microsoft Corporation) 00:15:25 Let's see, although I'm not a code editor yet, so let's see… No.
Liudmila Molkova 00:15:32 dinner.
Trask Stalnaker (Microsoft Corporation) 00:15:34 But I'm… but I'm not in the code owners.
And it requires a code owner approval… approval?
Liudmila Molkova 00:15:42 Huh.
Okay, so I'll bug Josh.
Trask Stalnaker (Microsoft Corporation) 00:15:46 Cool.
Liudmila Molkova 00:15:48 Yeah.
Yeah, we can move on.
Trask Stalnaker (Microsoft Corporation) 00:15:55 Alright, alright.
Liudmila Molkova 00:15:56 Thank you.
Trask Stalnaker (Microsoft Corporation) 00:15:56 Christophe… Guidance on adding… How to define metrics.
Yeah, it does.
Christophe Kamphaus 00:16:07 That's, enough.
approval, so, I think it could be merged. I just wanted to ask you.
If anyone… Wants to take a look still.
Trask Stalnaker (Microsoft Corporation) 00:16:22 join once.
Alright.
Thanks.
Liudmila Molkova 00:16:37 Christoph.
Trask Stalnaker (Microsoft Corporation) 00:16:38 On to our final topic, Serkan. Hey, oh, no, we lost Serkan.
Add an SDK metric reader uptime signal.
Liudmila Molkova 00:17:00 Oh, there was an auto tap for this, right? The uptime.
Oh, for the self-observability.
Trask Stalnaker (Microsoft Corporation) 00:17:13 Yeah, yeah, I wonder if the self-observability stuff… Maybe… Do we have… yeah.
Hmm.
I feel like there's other people who have been… doing the SDK health stuff. I'll follow up and check,
Liudmila Molkova 00:18:26 Didn't we add spec approvers to this group recently? Or didn't we make spec approvers… Co-owners for this.
Trask Stalnaker (Microsoft Corporation) 00:18:39 That sounds familiar.
Yes, okay.
Thank you.
Okay! Oh, let's see, Christophe has a new… Yep.
Christophe Kamphaus 00:19:26 It just got ready to review a few minutes ago.
Trask Stalnaker (Microsoft Corporation) 00:19:30 Okay.
long-running…
Christophe Kamphaus 00:19:33 And it's a pretty big one. It's the one we discussed last week.
about, yeah, life cycle events.
For long-run expense.
Trask Stalnaker (Microsoft Corporation) 00:19:44 Yeah…
Christophe Kamphaus 00:19:46 Specifically for CICD.
And I already, did a few review rounds with, with AI.
I implemented a prototype in ZCollector, it's linked.
Trask Stalnaker (Microsoft Corporation) 00:20:00 Oh, nice.
Liudmila Molkova 00:20:06 So you're adding the… all three, right? Started and progress.
Christophe Kamphaus 00:20:11 Yeah, started in progress and ended.
Liudmila Molkova 00:20:16 what is the guidance for users? Like, when… when would they… Use events, and when would they use pants?
Or, like…
Christophe Kamphaus 00:20:32 Question?
Liudmila Molkova 00:20:33 Huh.
Christophe Kamphaus 00:20:34 So I define C events, And… In suspense, In the guidance for suspense, I just said.
That they may run for a long time, and instrumentation may offer an option for turning on lifecycle events.
And for the events themselves, I gave guidance that Users might want to filter out these spans in that case, so they don't have duplicate spans in their backend.
Liudmila Molkova 00:21:17 To then, essentially, You get spans.
Your event… are events obtained, or are they… Yo.
Christophe Kamphaus 00:21:27 So your opt-in.
Liudmila Molkova 00:21:31 Okay, so they are obtained, and then users decide to enable them.
Yeah. And then, They can decide what to use and drop. They can sample out all the spans if they want to.
Christophe Kamphaus 00:21:49 Exactly, and they could then use the AICD events connect, or they call, connector in the collector.
To recreate suspense.
Liudmila Molkova 00:22:03 Oh, they would… Interesting.
Trask Stalnaker (Microsoft Corporation) 00:22:08 you cash… Yeah.
Christophe Kamphaus 00:22:12 And that was a point that we… I got as feedback in the SPAC meeting.
That this connector has to be stateful, because it needs to remember previous events, And it also requires… Routing, so you would need to route all events of the same Spun to the same… Collector.
Liudmila Molkova 00:22:41 Take, essentially, like, tail-based sampling.
Just to hear.
Christophe Kamphaus 00:22:44 Exactly.
Liudmila Molkova 00:22:49 We talked before… And I think David Sashpal has a lot of feedback on the… Requirement level for events.
And we kind of got rid of the opt-in events in… Gen AI?
Would, like… There is the idea.
that… For logs, the opt-in mechanism is the log level.
Do you… do you… Like, if we said, okay, those are the bug, then… Users enable them by enabling the debug level.
For this group, for example, and probably they have the bug off by default.
Regardless.
Christophe Kamphaus 00:23:42 Yeah, here I gave guidance that all the events should be info-level by default.
Except if the ended event resulted in an error, then… It should use severity error.
Liudmila Molkova 00:24:04 Yeah.
Trask Stalnaker (Microsoft Corporation) 00:24:06 under your… what you're thinking, Liila's under David… Proposal, like, this would be… to be opt-in, this would be, like, always debug.
Under the idea that you're always getting You're… you're getting your spam data.
Regardless, but if you want this… sort of early…
Christophe Kamphaus 00:24:33 I mean, you would have to instrument your spans in the first place.
And then, I did say already in the guidance around spends that you would have to opt-in to using these events.
So… whether that's using debug level, or… Just with a flag.
Liudmila Molkova 00:24:59 It's just, like… You effectively need to opt in twice, because… you… have, let's say, even info, like, you would need to say, okay, I want the info, because probably, like, hopefully people have info often high-scale services. Well, maybe not for… anyway, so, like, you opt in twice. You say, okay, I want InfoLogs, and I want this event too.
And, like, I think David's argument that we should, and I kind of shared that we should have one Mechanism, if we already have it.
But, like, I was thinking that the started event is… way more important than ended, because you already have a span. The span is the ended event.
It's like, why do you even want to end that event?
Christophe Kamphaus 00:25:57 You would… Want it?
if you don't send spans at all, if you don't transmit the span at all, Unsenia.
Liudmila Molkova 00:26:08 You don't gain anything, right? So, like, you… you can transmit a span, or you can transmit an event.
Christophe Kamphaus 00:26:16 Yo.
Liudmila Molkova 00:26:18 transmit.
Christophe Kamphaus 00:26:19 We see events… we see events.
If you get an ended event, you know that the span is finished, and you can emit from the event the span.
But if you… Don't send an ended event.
but only C-SPAN, okay, you get C-SPAN, but then you do not know If that's… okay, you would need to consider both.
Otherwise, you would not know.
Has the span ended or not, or was it abandoned?
Liudmila Molkova 00:26:56 You don't know either, right? If you can… if you couldn't send the end event?
Yeah, sorry, if you wouldn't let that…
Trask Stalnaker (Microsoft Corporation) 00:27:04 means in the… in the collect… in the connector, you would need to listen for spans as well to close that out.
Which…
Liudmila Molkova 00:27:17 But we don't need a connector, because we already report spends.
Trask Stalnaker (Microsoft Corporation) 00:27:23 Hmm…
Christophe Kamphaus 00:27:28 But what if C-SPAN is lost?
Liudmila Molkova 00:27:33 What if event is lost?
Trask Stalnaker (Microsoft Corporation) 00:27:35 What is the.
Christophe Kamphaus 00:27:36 And then you have the timeout.
You have a timeout, and the connector marks the span as abandoned.
and emits the span up to that point.
Liudmila Molkova 00:27:51 It can still do this.
Christophe Kamphaus 00:27:53 Yeah, because it has the in-progress events and the started event.
Liudmila Molkova 00:28:00 Okay, so my…
Christophe Kamphaus 00:28:02 You might lose some attributes, like the result or the error type.
Liudmila Molkova 00:28:09 Okay, the progress. I can get behind it. The end, though, it is this pen.
Christophe Kamphaus 00:28:16 Yeah, because it has pretty much all the attributes of C-SPAN, including the start time.
So, it basically is a span.
Liudmila Molkova 00:28:27 Do… do we need it?
Christophe Kamphaus 00:28:35 If we want to close… C-span correctly.
I would say yes.
Trask Stalnaker (Microsoft Corporation) 00:28:42 Why can't the connector listen for the span?
Christophe Kamphaus 00:28:46 Yeah, that was my next thought.
Can it listen to both, and… detect… CICD spams.
Liudmila Molkova 00:29:02 And we want to listen, like, the reason we want to do this is to… Because we want to detect abandon spans.
Christophe Kamphaus 00:29:14 Yes.
Liudmila Molkova 00:29:18 And then, We… And also, we want to detect them from out of the process. We wouldn't solve it with the SDK processor, because we… would… We don't expect workers to be online, and we expect them to crash, and that's what we want to detect as well.
Exactly. Success.
Christophe Kamphaus 00:29:46 G.
Liudmila Molkova 00:29:46 fresh.
Christophe Kamphaus 00:29:47 the controller might restart, so it could be a second SDK or a third force that ends the span.
Liudmila Molkova 00:29:59 So we need a place that knows that Span has started out of the process.
And know… and have a timeout that it didn't finish within whatever.
Or did make a progress.
Christophe Kamphaus 00:30:16 That's what's… That's what the prototype is doing, the connector.
You could also do it in the SDK.
Because I already say… If an, new process takes over.
Because the previous spawn has crashed.
It needs to know certain data, like the SPAN ID, trace ID, If it should emit an end event for… It's the same span.
So you might as well, Store the span itself and emit it.
as a span in a new SDK.
Trask Stalnaker (Microsoft Corporation) 00:31:01 So I guess, Christoph, They ended… I think, if you think that, like, that feels the most contentious to me as well.
Just so if you could… if there is, sort of, you could isolate why… Like, what your argument is for keeping that over a span… over… Why we need that, even though it sort of feels duplicative of span.
And sort of include that.
reasoning here.
Christophe Kamphaus 00:31:42 Yeah, can you post that as a comment?
Yeah.
Trask Stalnaker (Microsoft Corporation) 00:31:46 Yeah.
Liudmila Molkova 00:31:49 So, I… I can give a couple of reasons, why I wanted it in the past, I'm not sure… they are… super strong, so that's why I'm pushing on this. So one of the reasons is… In Gen AI, we have exactly the span end, which we just don't call it that.
And we added this because we have large attributes, and… Backends are more… that tolerate large logs.
Better in general, slightly better than large spends.
don't think it's a good reason, and it doesn't… it's not apply… applies to CAICD.
The other reason…
Trask Stalnaker (Microsoft Corporation) 00:32:42 We're already blowing that away with storing prompts and everything on spans now, it feels like.
Liudmila Molkova 00:32:51 Oh, we have a choice, right? So, in instrumentations, we have a choice where.
Trask Stalnaker (Microsoft Corporation) 00:32:55 Store that one.
Liudmila Molkova 00:32:56 One or another, or both.
Trask Stalnaker (Microsoft Corporation) 00:32:58 I see.
Liudmila Molkova 00:33:01 The other reason, it was a very good one, when I worked on Azure SDKs is that we don't expect our users to actually have Span Expert configured.
And we want an easy way for spans to appear in logs. So, like, if I only have logs around.
then I can even create some context, and everything. They want expert spans, but they would have correlated structured logs, at least, and they can be printed to SD out and whatnot.
Do we, so the, the way… I… hoped we could solve it is… Maybe we put the end event behind.
Debug severity.
Because it's interesting to know that things are updating, and that they started.
And then you get a span, but, like, you can… opt-in and to end event differently, it has, like, more verbosity, and as a debug or trace log, it almost doesn't matter that it's duplicative.
Christophe Kamphaus 00:34:25 Yeah, I think that makes sense. And users can choose whether they Keeps a span, and filled out debug events.
The, debug under default.
Or if they opt in to the end event, and use the connector to recreate the span.
Trask Stalnaker (Microsoft Corporation) 00:35:12 What was your second example, Ludmila?
Liudmila Molkova 00:35:15 And… If users don't have tracing configured, we can write spans as logs.
Christophe Kamphaus 00:35:40 I would also add… In the collector.
It's easier to detect an end event.
In order to terminate the span.
So now I think it's to detect this corresponding span.
But I might be wrong about that.
Trask Stalnaker (Microsoft Corporation) 00:35:59 When, once we have span type.
Christophe Kamphaus 00:36:07 I guess not.
And in any case, you would have the trace ID, span ID, which are stable, so if you can pick those up… Yeah, I can.
I think that would be fine.
Liudmila Molkova 00:36:27 I think we are mostly blocked on whether a connector can know about both logs and spans at the same time.
And I'm not… an expert in collector, so… but AI tells me that, no, it's not possible.
And essentially, what's not possible is the scenario of, okay, spend started, And it never ended.
Unless the end event is immediate.
Christophe Kamphaus 00:36:58 Yeah.
Trask Stalnaker (Microsoft Corporation) 00:37:11 And these are defined as, kind of gen… Generic?
Or just very specific CICD… events.
Christophe Kamphaus 00:37:25 It's very specific CICD events.
So, the event type… Determines also which Span type it corresponds to.
And then for each spend type, you have Started, progress, and ended event types.
Yes, that was… That was one of the discussions we had, whether it should be generic events.
Or specific ones, and here I wanted to start with specific ones, just to… C.
How it goes, and later, maybe… And generalize some.
Trask Stalnaker (Microsoft Corporation) 00:38:24 Alright.
Anything else you wanted to… Bring up about this one.
Christophe Kamphaus 00:38:33 No, I think I already got a few good questions I can look into now.
But if you want to, take a closer look, feel free.
Trask Stalnaker (Microsoft Corporation) 00:38:48 Cool, Serkan, hey, welcome back, let's, So, I did CC folks who… I would, just from a very quick reading of this, I would expect this to be something that the SDK health metrics cover.
But, so I copied the folks that work, are responsible for those metrics to see if they've got thoughts.
But if there's anything you wanted to raise here, I assume you looked at the SDK health metrics, and did you find those not applicable to your case?
Serkan Kenar (Microsoft) 00:39:45 to be honest with you, like, I'm not aware of, like, the full scope of the health metrics. Maybe they are, like, more covering the application or the service met… the health, but… This is particularly for the like the pipeline.
If the application is, like, idle for a long time, and there's no application metrics being emitted.
for idle collections.
It would be helpful to identify that, actually, the pipeline is active at the moment, and Application's ready, and then the pipeline is healthy.
But I will… I will… I will check the, SDK Health Metrics, thanks for the pointers.
I just wanted to bring it up to the discussion. Yeah, I'm sure.
Trask Stalnaker (Microsoft Corporation) 00:40:30 Check the exporter behavior on the metrics exporter behavior for both delta and cumulative.
Because I think that they… For certain types of metrics, at least, they are going to emit that, like, if they're configured on a one-minute Period. I think they do, like, continue to emit Those, even if there's no, like, a counter would continue to get emitted.
Even if there's no updates to it?
Since the last time, which sounds like… is that what your concern is?
Serkan Kenar (Microsoft) 00:41:11 But in this case, like, do we know what… and… upfront, like, which metric to follow, like, which metric to track. So is it, like, application-specific?
That can be… the reason this is, like, introduced here. So, for example, the duration is suggested by another member in the community.
And I've checked the behavior of the duration. Some SDKs are following it.
Java, for example, is, like, collect… like, but only after, like, the first collection.
It is emitted.
In Go, it is provided for… through the global meter provider, which doesn't mean that, like, the current meter provider is actually, emitting these metrics.
in .NET.
It's not implemented at all.
So, there's also inconsistency here. So, one of the options is Like, we can go for a new signal, but also, like, if this is not applicable, or this is, like, not necessary.
The… not necessary. We can go for, clarifying the… Behavior of the duration metric.
Or, as you suggested, like, I was… I will, like, more investigate the SDK health metrics and see if that covers this use case.
Thanks for the pointer.
Trask Stalnaker (Microsoft Corporation) 00:42:31 Yeah, yeah, so I… I think the SDK health metrics Are the right place for us to solve your problem.
It is… the SDK health metrics are about the pipeline health, so, it does… My understanding is it does cover your question.
If there are issues, like, certainly it has not been, it's an area that's been under active development over the last year, so not every… all the languages have implemented it yet, as you found.
but there is the… So that's kind of, you know, a gap that… you could explore with, you know, the SDKs that… where you want it implemented.
I am trying to understand the GO problem here.
First, for Java, only after collection completes is this a problem?
Serkan Kenar (Microsoft) 00:43:42 Slightly. It's just, like, the fact is, it's just, like, missing one interval. If there's, like, every interval is, like, one minute or so. You have to, like, the first visibility is observed after the second one, like…
Trask Stalnaker (Microsoft Corporation) 00:43:56 Oh, I see, because… yes, I understand what you're saying, because it's the… the duration of the collection itself. Okay, that's interesting.
Yeah… So that would be, yeah, so… Look at the other… SDK health metrics, see if there's any that are more applicable.
Possibly even an uptime?
metric could be interesting in the… in the SDK health metrics.
Serkan Kenar (Microsoft) 00:44:33 By SDK help metrics, do you mean the, the SDK metrics?
Open their metro SDK metrics.
Because that's the one I've… analyzed.
An additional one?
Trask Stalnaker (Microsoft Corporation) 00:44:50 Here, Lynmila dropped the link in the chat.
Serkan Kenar (Microsoft) 00:44:53 These are the ones, right? So, yeah, this is what I've seen, actually.
And the closest one is, like, this duration.
What's painting it.
Other than that, nothing matches.
Trask Stalnaker (Microsoft Corporation) 00:45:04 Sure.
Lives started… Right.
And so all of these, for example, for Java, none of them emit in the first cycle.
Operation metrics.
Serkan Kenar (Microsoft) 00:45:27 The closest one, as I said, is the collection.duration.
And for Java, this is, like, limited in the second cycle.
Trask Stalnaker (Microsoft Corporation) 00:45:35 Actually, okay, okay.
Serkan Kenar (Microsoft) 00:45:36 NET not implemented.
Trask Stalnaker (Microsoft Corporation) 00:45:39 So, I mean, that, you know.
an option to explore could be, like, otel.sdk.uptime, right? If we did think that an uptime A traditional uptime metric would be interesting.
There has been… discussions… In the past.
Serkan Kenar (Microsoft) 00:46:03 And comments, actually, I put up these earlier uptime proposals and everything.
Trask Stalnaker (Microsoft Corporation) 00:46:08 Bucks.
Oh, yes.
Serkan Kenar (Microsoft) 00:46:10 Conclusion on that one. It was closed due to the OTAPS moving to a new repo, but there was no conclusion.
There's been quite a few, actually. These are the only three ones, like, three of them are, like, input.
Very closest to what we are looking for here.
Trask Stalnaker (Microsoft Corporation) 00:46:29 Yeah.
Liudmila Molkova 00:46:29 looking in particular for the metric reader, and from the description, it sounds like that you're concerned about Go and using the global, that it's not the global uptime.
of the SDK, but uptime per component? Is it fair, or is it just because…
Serkan Kenar (Microsoft) 00:46:47 I just wanted to highlight.
Liudmila Molkova 00:46:48 found.
Serkan Kenar (Microsoft) 00:46:50 It's just like the… I wanted to highlight the inconsistencies between different SDKs.
Liudmila Molkova 00:46:57 Yeah, so maybe the answer is both, that we should, if it's… there is not enough clarification on the collection duration about the global versus all metric readers.
Plus, there is no metric that can actually tell whether the metric reader.
Started the collection.
And if you're interested specifically in the metric reader components, then it sounds like we would need the per-component update metric.
Serkan Kenar (Microsoft) 00:47:35 this is, like, exactly for, for that purpose, right? Like, metric readers.
They could be, like, using different export paths and everything.
We would like to understand this particular metric reader is… Active, running, but just, like, the fact that there's no, active application metrics, but… the SDK and the pipeline itself is actually healthy.
This is a very common use case, very common scenario that we have with our internal or external customers.
The claim is, like, the metrics pipeline is not working.
But when we observe it, like, the first thing we check is, like, the Kenar metrics. Our internal implementation is, like, if the Kenar metrics are flowing, we know that, yes.
pipeline is set up correctly, everything is flowing. The only fact that is, like, maybe you misconfigured your application metrics.
It really saves time.
saves everyone's time, and you see, like, how many, implementations are out there, also how many instances are out there. It's also helpful information.
Sometimes it is implemented as just, like, a Boolean flag.
The damage 1 or 0?
Like, in Zero case, you cannot observe it anyhow, but… In this case, just to say that's, like, just to give additional information, maybe, an uptime.
Signal is better, so you can see how long it has been running.
But it's really useful in our use cases, like we have seen many, many cases, we have solved like this.
Trask Stalnaker (Microsoft Corporation) 00:49:12 I think it would be… it would be great, Serkan, if you, are able to bring this So we have a specification meeting, on Tuesdays at the same time as this meeting.
And that meeting has, is the… SDK, more of the, like, SDK maintainers and SDK implementers, and the folks who are… more intimately familiar with and about the SDK health metrics.
I think you would get some interesting Feedback or thoughts, if you're able to… Bring the topic there.
Serkan Kenar (Microsoft) 00:50:01 Okay.
Okay, thank you so much.
I'll do that.
Trask Stalnaker (Microsoft Corporation) 00:50:05 And, yeah, and feel free to, ping me on Teams.
Serkan Kenar (Microsoft) 00:50:10 stupid.
Thank you. Thank you very much.
Liudmila Molkova 00:50:14 Thank you.
Trask Stalnaker (Microsoft Corporation) 00:50:18 All right. We have hit the end of the agenda. Anything anybody else wanted to bring?
Liudmila Molkova 00:50:25 Do we want to spend some time at Triage?
Trask Stalnaker (Microsoft Corporation) 00:50:29 Sure… Workflow for modifying conventions… looks like Ludmila… Maybe has,
Liudmila Molkova 00:50:54 Yeah, it's probably on me to take a final rule, approve, and merge, I'll do it.
Trask Stalnaker (Microsoft Corporation) 00:50:59 Cool.
Let's see… This one is on me.
Where are we at?
Oh, I still haven't gotten used to not scrolling to the bottom.
Okay, just… Okay, so nothing new there. I need to look at that. Oh, we've got, lots of… SIG approvals… Christophe, looks like you are… we're looking at this… Maybe, maybe not.
Christophe Kamphaus 00:51:49 It's been some time, I will have to take another look.
Trask Stalnaker (Microsoft Corporation) 00:51:53 creation time attributes, Kubernetes creation time… Oh. No, I don't see… Why does… I don't understand why the dashboard Let's see, oh.
Oh, okay. You have a very… Not much of a, involvement.
Alright, so that one looks like we need to look at… Let me add notes.
Hmm, I wonder if… Mario is participating in probably… Should probably… Get him into that approval group, but this looks like it has… SIG approvals… Recommend… async upbound counter for SDK processor queue metrics.
This is… somewhat… Related, possibly Serkan. So key size and capacity are observed at every collection.
Liudmila Molkova 00:54:17 Yes, Serkan, if you, if you, would like to clarify anything in the collection duration.
Happy to review the PR.
Serkan Kenar (Microsoft) 00:54:30 Okay.
Liudmila Molkova 00:54:38 So this is just, like, a trivial clarification that makes total sense, the queue… Capacity… Looks like a synchronous.
Bing.
Trask Stalnaker (Microsoft Corporation) 00:54:53 Yes, because we're not tracking it as it grows and shrinks.
Liudmila Molkova 00:54:59 Or even if we do.
It's… Not, like, something you would add or remove.
Trask Stalnaker (Microsoft Corporation) 00:55:08 Not something you would add or remove.
from the… yeah, maybe I don't quite follow the different… If it's a counter… so if it's a counter.
Are we not exporting it if there's no diff?
Since the last time.
Liudmila Molkova 00:55:35 Oh, no, I think… The point is that you're not adding and removing when you decide, but you're reporting it every time, whenever the collection occurs, because… the SDK is getting this data on every Collection cycle.
Trask Stalnaker (Microsoft Corporation) 00:55:57 SDK is getting processors.
Sorry, I'm being, my… brain isn't functioning, I'm still not… grasping the difference between up, down, counter. What, like, behaviorally do consumers… does this create a difference to, in the export of them?
I don't count overs the counter.
Liudmila Molkova 00:56:33 I think…
Trask Stalnaker (Microsoft Corporation) 00:56:36 Sorry, not… We're talking about synchronous versus asynchronous.
Liudmila Molkova 00:56:42 Right, so what, what is in the links? It seems that Python reports at once with up, down, counter, add, up below, links to prototypes in the checkbox, in the checklist.
So this friend… Does it just once in a need?
And… Oh, it does even more interesting.
there are even more interesting problems. So this ad, the first one, happens before the SDK is fully set up.
And then… with delta aggregation.
Single ad results in just one expert for this data, and it's not expert again.
Trask Stalnaker (Microsoft Corporation) 00:57:44 Okay, that's what I was… wondering, related to Serkan's question that I didn't know the answer to, of whether… We export on every… Export those metrics on every cycle.
Liudmila Molkova 00:58:06 So the duration we would export Only when it's… When there are measurements, right?
And, uptime, we would export, I think if it's asynchronous on every… Collection.
Trask Stalnaker (Microsoft Corporation) 00:58:29 Under Delta, but not under cumulative.
Liudmila Molkova 00:58:34 Right.
Trask Stalnaker (Microsoft Corporation) 00:58:36 Okay.
Okay, that makes… Kind of sense.
Alright, I… just to refresh my memory on how the, how… That all plays out.
I'm gonna look at that.
Let me make a note… Okay, one minute less, what else? Let's see… Here we have an approval… oh, here… I thought this was a… I thought this was fairly straightforward, Adding, just because it… it's not… an area that we're actively developing, but it is a namespace that already exists. Geo, we have a bunch of attributes under there, and… There's a fairly… standard, geo name format, and, we have an existing prototype for it.
Liudmila Molkova 01:00:01 Yeah, I remember I was looking into this and it just didn't approve for some reason. I'll take another look.
Trask Stalnaker (Microsoft Corporation) 01:00:08 Alright.
We had 9… We hit our time. Thanks, everyone.
Liudmila Molkova 01:00:14 Thank you.
Trask Stalnaker (Microsoft Corporation) 01:00:15 See you next time.
Liudmila Molkova 01:00:15 next time.
Christophe Kamphaus 01:00:16 Thank you, see you.
Serkan Kenar (Microsoft) 01:00:17 Bye.
Armin (Dynatrace) 01:00:18 Bye.
