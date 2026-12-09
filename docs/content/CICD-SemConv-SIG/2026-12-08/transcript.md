SIG: CI/CD SemConv SIG
Date: 2026-12-08
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Robert Pająk (Splunk Inc.)** 00:27 Hello!
**Alan Clucas (Pipekit Inc)** 00:31 How are you doing?
**Robert Pająk (Splunk Inc.)** 00:31 the office. And this was strange.
**Alan Clucas (Pipekit Inc)** 00:35 I want to know what your t-shirt says.
Commander data.
Please report
**Robert Pająk (Splunk Inc.)** 00:45 Oh, it's… Have you got, Have you, have you sent any proposals for Capcom Amsterdam, or not?
**Alan Clucas (Pipekit Inc)** 00:58 Yeah, so I sent… I've sent some for ArgoCon, but they don't get announced till next week. I've sent one for the maintainer track, but I didn't realize that they'd moved the date.
So I got… Special dispensation to… deliver it late.
Which meant it's not in session eyes, and I haven't received anything either way on whether it's, approved or not. So, how about you?
**Robert Pająk (Splunk Inc.)** 01:24 I got one talk accepted for the main event.
**Alan Clucas (Pipekit Inc)** 01:27 Oh, nice.
**Robert Pająk (Splunk Inc.)** 01:28 Yeah, so hopefully I'll be there.
Sometimes books… I'm trying to, prepare the… Christophe is already here, or I bring up Adriel.
And I…
**Christophe Kamphaus (jemmic sarl)** 01:44 Hello.
**Robert Pająk (Splunk Inc.)** 01:45 Hello?
**Alan Clucas (Pipekit Inc)** 01:46 I know.
**Robert Pająk (Splunk Inc.)** 01:48 Oh, Lord.
I tried to create the agenda for the day.
Okay, time box… Not sure if we want to keep the same. I just copy-pasted the stuff which was last week. I'm not sure if you want to discuss the same thing, or something different.
For me, I want to continue discussing online.
I had a chance to think about it. What about you, Christophe? Do you want to discuss your, your semantic options for PR, or not, nothing to discuss there?
**Christophe Kamphaus (jemmic sarl)** 02:32 I think we can take a look at it again. I think there's a few new people here that might not have seen it yet.
**Robert Pająk (Splunk Inc.)** 02:40 What about this one? Which I'm not sure if you see… I'm… Christophe, would you want to… Would you want to present?
**Christophe Kamphaus (jemmic sarl)** 02:49 Yeah, sure, I can, I can share my screen. Give me a second.
Can you see my screen?
**Robert Pająk (Splunk Inc.)** 03:10 Yes, we can.
**Christophe Kamphaus (jemmic sarl)** 03:14 Alright, so what this issue is about?
They want to add an, an attribute to have a deterministic Intent ID?
I'm not sure I got it, fully.
Because how do they want to compute it? I don't know.
It seems to be framework dependent.
And so they want to define that, and it seems there has some prototypes for it already.
**Robert Pająk (Splunk Inc.)** 03:52 Any reason why they want to have… In semantic convention, like, in general, or not just their own specific You know, project-specific, is there anything that can be reused with other stuff?
**Christophe Kamphaus (jemmic sarl)** 04:07 It can be… So it… you can use it?
Across languages, across frameworks.
So basically, if CID stays the same, it means the test Asserts the same, behavior.
Yeah, for me, it's fine to add that one.
Do you want to go more in-depth on it, or should I just accept it?
**Robert Pająk (Splunk Inc.)** 05:23 I think that's a rule, also, personally, I think as a rule of attempt, I think it can be accepted, given there are some use cases. It doesn't mean that it seems to be done as described, right? It can still be evolved.
Is this my understanding correct?
**Christophe Kamphaus (jemmic sarl)** 05:38 I'm sorry, you were cutting off.
**Robert Pająk (Splunk Inc.)** 05:41 Sorry, do I understand correctly? Accepting means that.
**Christophe Kamphaus (jemmic sarl)** 05:46 It can,
**Robert Pająk (Splunk Inc.)** 05:47 Use case is valid, you can work on it, doesn't mean that anything is written in install, that we can still.
**Christophe Kamphaus (jemmic sarl)** 05:53 Yeah, yeah, they are free to create a PR, and then we can still review it and, proposed changes.
And it also doesn't mean that we accept it later, but it's implied that if they resent something Worthwhile.
That we would also accept it later.
**Robert Pająk (Splunk Inc.)** 06:19 As for me, it can be accepted.
**Christophe Kamphaus (jemmic sarl)** 06:46 Any questions on this, or should we move on?
White, and my other topic was this one.
I created a prototype for lifecycle events.
What is a lifecycle event? It's basically for long-running spans.
You would send events, so lock records, at the start, And… as a heartbeat every X seconds.
to notify the backend.
That your long-running span is still ongoing.
And the prototype I created is the… A lock to spend connector.
To recreate the span at the end.
**Robert Pająk (Splunk Inc.)** 07:50 I remember there were some… I don't know, questioning regarding doing it to recreate it. Am I correct? I think Trask was asking for it, or someone else, or do me one?
**Christophe Kamphaus (jemmic sarl)** 08:05 Yeah, so basically… If the span finishes normally.
You could just sense that span.
And the backend would take it, and no need for suspension… Created from Z events.
That's true.
But what if… Your controller restarts.
You might lose that one.
Or it might not have… All your attributes, in which case, You could use this one.
And what if you send both? Then, in that case, you would have to… deduplicate C-SPAN in the backend.
The other way around, you could also arc.
What if your collector restarts?
Would you lose… Is this Bonsai?
I, I made the connector… Persistent.
So it does use persistent storage when available to store any events locally.
Until it's ready to send out.
Ce spun.
Yeah, and in spec, I don't know if you remember, there was some pushback on that.
Because… If the collector is persistent.
Then you also need to route the events to the right collector.
Which is not always that easy to do.
**Robert Pająk (Splunk Inc.)** 09:52 So this was… this was the prototype, which you showed just a second ago.
**Christophe Kamphaus (jemmic sarl)** 09:56 That was the collector prototype. It's also linked from my semantic conventions pull request.
**Robert Pająk (Splunk Inc.)** 10:04 Does this semantic convention says if there's an event, is it, like, optional, required, or things like that, or not really?
**Christophe Kamphaus (jemmic sarl)** 10:11 It's opt-in.
And Lyotmilla gave some, feedback on that?
What does an opt-in event mean?
Should it be… Does it make sense to have opt-in events, or would see severity?
The term was an event is opt-in or not.
And I did… Define, that's the ended event.
Would have higher severity if it's an error event.
Okay, so you might have the case that… You would just receive the ended events, which ended in error, and not anything else.
I'm not sure how to think about that one.
Might make sense. You also can have tail…
**Robert Pająk (Splunk Inc.)** 11:09 like…
**Christophe Kamphaus (jemmic sarl)** 11:10 Sampling, where you only keep error spans.
Yeah, you wanted to say?
**Robert Pająk (Splunk Inc.)** 11:25 Yeah, I just wanted to say that, I do not… do not have an answer.
But I think that we have these events.
Yeah, I kind of think that… the severity… and the… You know, it's not easy for something to be defined, because depending on the use case.
You know, how someone… wants to configure it, it may be very… I don't know, depending on the use case, how do people want to use it? If they want to have just starting span, or just the ending one, or all of these.
This is just my thinking. I can imagine scenarios when people want just to use these events, aha, but this is just for the pipelines. This is not the generic one.
**Christophe Kamphaus (jemmic sarl)** 12:16 Yeah, yeah.
**Robert Pająk (Splunk Inc.)** 12:18 For the generic one, I could imagine that some people would just… would like to use this instead of Traces, they may just want to have, you know, an ended event.
It just, you know, they will just use a different signal, they will just even, instead of spans, and they will not even need to have the starting span.
then I could imagine a scenario that they want to have started and ended, just to know when it started and when it ended. Then I can imagine a scenario where they just want to have started, because they just want to make sure that something is pending.
And then some people may also want to have heartbeats. And given this kind of, you know, different expectations, I do not think that it's possible to have good severities to filter out, you know, events only based on the severity.
But for pipelines, yeah, I'm not sure.
You know better.
**Christophe Kamphaus (jemmic sarl)** 13:13 I, here, use different event names.
You could filter on that, tool.
**Robert Pająk (Splunk Inc.)** 13:19 Yes.
**Christophe Kamphaus (jemmic sarl)** 13:19 Keep one Aussie also.
**Robert Pająk (Splunk Inc.)** 13:23 Yes, but is it something, that should be filtered out?
On which level?
Maybe I'm thinking too much of instrumentation.
**Christophe Kamphaus (jemmic sarl)** 13:34 Yeah.
Here in this case.
I thought it makes sense to always have all three events together.
Since, yeah, if you only have started events, you never know when to finish your span.
If you only have under-defense, loose… The heartbeat, see in progress status.
**Alan Clucas (Pipekit Inc)** 13:59 I mean, if you only want ended events, you just emit a span.
**Christophe Kamphaus (jemmic sarl)** 14:03 Yeah, exactly.
**Alan Clucas (Pipekit Inc)** 14:06 So…
**Christophe Kamphaus (jemmic sarl)** 14:06 And, in any case, Using lifecycle events like this.
It's not… it doesn't have the complete span model, so you lose some things, like… spam links.
And, span events, yeah, although those are deprecated.
But yeah, it's not a complete replacement for Spence.
**Alan Clucas (Pipekit Inc)** 14:29 Both of those could be.
Trivially added later if we wanted them.
**Christophe Kamphaus (jemmic sarl)** 14:34 Yeah, but we don't want to now have a separate model how to represent spends.
**Alan Clucas (Pipekit Inc)** 14:41 So, is there a reason why we've picked only certain spam names for this, it seems like?
**Christophe Kamphaus (jemmic sarl)** 14:48 Yeah, yeah, because here it's just… we want to show how it works.
Using CICD spans.
**Alan Clucas (Pipekit Inc)** 14:56 Yeah.
**Christophe Kamphaus (jemmic sarl)** 14:57 I also got some pushback from SPACs that say, do not want to Start by creating a generic model.
So, yeah, so we start with this, and if it works out… It can be generalized.
**Alan Clucas (Pipekit Inc)** 15:14 Okay, because, yeah, it doesn't… Doesn't cover all the things that I'm currently trying to emit.
Long life spans for… I mean, none of them.
conform to the CICD spec anyway at the moment, but even so, there are…
**Christophe Kamphaus (jemmic sarl)** 15:34 Stool.
You want to say that you have other spans that are long-running, where you would want to use something similar.
**Alan Clucas (Pipekit Inc)** 15:42 Yeah, so if I wanted to segment a… let's say I also wanted to… it's… so my controller can restart very frequently, so… I want to emit… Traces… sort of spans for the status of a… task within CICD.
And that would be, like, it might be pending, and it could be pending for hours, in really bad cases. Could be pending for several minutes, in which case the controller would restart in the middle of it.
that's a really likely event to… to happen, and then I can't… so I'm emitting a separate span for… One span that's the parent for the entire life cycle of the task, but then subspans for… I have observed that my worker is pending, and now I have observed that my worker is running. So this is the spans emitted by the observing controller.
Actual running task will omit its own spans as a subspans of that, and those won't restart, so they don't need to be long-lived.
But the controller might restart during either of those things.
**Christophe Kamphaus (jemmic sarl)** 17:01 Yeah, I also thought about how you would handle Who emits, and… That the producer could restart.
So, of course, for that to work, you would need to persist some things, like… the trace ID, span ID, and parent ID, at least.
**Alan Clucas (Pipekit Inc)** 17:23 So these are… in my case, I'm… I've determined… I create them deterministically, so I know what they're going to be, even on a restart.
**Christophe Kamphaus (jemmic sarl)** 17:34 Yeah, in which case, this would work, I think.
**Alan Clucas (Pipekit Inc)** 17:37 Yes, except that there's specific spans that we're basing it on names. That's the only thing that…
**Christophe Kamphaus (jemmic sarl)** 17:44 No.
Yeah, so here it's just for…
**Alan Clucas (Pipekit Inc)** 17:47 too, yeah.
**Christophe Kamphaus (jemmic sarl)** 17:49 Pipeline run, and task run.
Spence.
**Alan Clucas (Pipekit Inc)** 17:53 No.
**Christophe Kamphaus (jemmic sarl)** 17:54 But yeah, take a look, and if you have some feedback, happy to have it.
**Alan Clucas (Pipekit Inc)** 17:58 Thank you. No, that's cool. Thank you for working out.
**Christophe Kamphaus (jemmic sarl)** 18:01 Basically, how it's structured is… I… I split it up into how to emit events.
And how to rebuild it, since that's the two main use cases, and then the fans themselves.
What those look like.
And here… Some attributes were already defined under hotel, so I took those.
But for everything else, which was not yet defined, I used CICD span.
If it's accepted, I would replace that later with hotel.spend something.
**Alan Clucas (Pipekit Inc)** 18:58 Alright, I'll take a look and maybe, if I get a space, attempt to implement it against what I've got and see whether I can make it work.
I'll probably have to budge the car, but that's fine.
**Christophe Kamphaus (jemmic sarl)** 19:09 Not to have it.
And you can also take a look at the collector if you want, the… Connect to NC Collector.
**Alan Clucas (Pipekit Inc)** 19:18 Yeah.
That would be awesome. Thank you.
**Christophe Kamphaus (jemmic sarl)** 19:20 Well, now it also just works with the CICD events, but later it could be generalized as well.
**Alan Clucas (Pipekit Inc)** 19:27 Yeah.
Is the reasoning behind doing it for specific named… Items that we just… we don't want to… generalize yet, basically.
We don't want to just tag that this logged line is a… Start event, in some way.
**Christophe Kamphaus (jemmic sarl)** 19:51 ERNC event name.
**Alan Clucas (Pipekit Inc)** 19:53 Yeah.
**Christophe Kamphaus (jemmic sarl)** 19:53 Which basically is an attribute of the log record.
**Alan Clucas (Pipekit Inc)** 19:58 Yeah.
**Christophe Kamphaus (jemmic sarl)** 19:59 Has Sada's name?
That way, This semantic convention can apply. Otherwise, you never know.
It's just a log record with some arbitrary attributes.
**Alan Clucas (Pipekit Inc)** 20:16 Yeah, I kind of was… Expecting, like, the event name to be… long-runningSpan dot started, if you see what I mean.
**Christophe Kamphaus (jemmic sarl)** 20:26 No, I thought about, something like hotel, span.name, Or, hotel.span.lifecycle event.
**Alan Clucas (Pipekit Inc)** 20:36 Yeah, something like that.
**Christophe Kamphaus (jemmic sarl)** 20:37 Yeah, but then it would be directly official and… Probably would need to be in the spec for that.
**Alan Clucas (Pipekit Inc)** 20:45 Yeah, alright.
Unstern.
**Christophe Kamphaus (jemmic sarl)** 20:48 Alright, I will leave you to take a look.
And, Robert, what did you want to show?
**Robert Pająk (Splunk Inc.)** 21:02 So… Many, Chris, of you are reviewing this, and thanks a lot for reviewing this.
I have been thinking about it literally, for, like, a few days, not constantly, but just going back and forth. And today, I had an opportunity to discuss with other folks that are also working on Java.NET, and Node.js instrumentations.
And, I will say first, what… we together, and also with OB, and we'll say what we think are the safe defaults, because we were thinking about, you know, should it be, should we have the parent as the default instrumentation for the incoming, for the incoming advisors? Should we have, you know, instrumented, the outbound as well?
And what we think is the safest, like, the kind of instrumentation could be enabled by default, but incoming should be disabled by default, because most of the applications are long-running services.
So, for instance, if you instrument it with OB, everything which is a long-running and will be, you know, instrument to Kubernetes something, it may appear that everything will just be as long-running traces.
And also, the portion of, you know, of CLI applications that are, you know, just do one job.
is very small, and also, this is another reason. So, you know, the portion of, applications that really treat the environmental variables as incoming, you know, incoming constantly small, that's one thing. And second.
some applications should be used as linked, because it is just a background process, you just pop, and you have, you know, a synchronous response that you just make. For instance, you just trigger a backup.
as a fork process, and you kind of almost fire and forget, and the parent process… and then it's better as a link, and then you have this, you know, other… that you just, you know, make a Docker build and wait for the result. So we think that it's better to have a conscious decision.
When you instrument an application, to decide if it's a parent or a link.
the context.
Yeah, should I clarify something, or is it kind of clear? Do you want to summarize, Christophe, or… Think what you think?
**Christophe Kamphaus (jemmic sarl)** 23:37 So…
**Robert Pająk (Splunk Inc.)** 23:38 you think?
**Christophe Kamphaus (jemmic sarl)** 23:38 Okay, so what I heard was that by default, you would leave incoming spans off.
**Robert Pająk (Splunk Inc.)** 23:46 Yes.
**Christophe Kamphaus (jemmic sarl)** 23:47 It would be opt-in whether to use parent span.
Or… link span, incoming.
Huh.
And for outgoing, you would always include it.
**Robert Pająk (Splunk Inc.)** 24:06 Yes.
**Christophe Kamphaus (jemmic sarl)** 24:07 In that case, for the outgoing.
which relationship would you set? Would it then be the same As for the original, so, for the parent?
So if the parent was started with Span Link, any children would also use Span Link?
Or would see process?
**Robert Pająk (Splunk Inc.)** 24:29 Nope.
**Christophe Kamphaus (jemmic sarl)** 24:29 slide.
**Robert Pająk (Splunk Inc.)** 24:31 there's… the process later decides. There's… you only send the trace parent. This is a separate concern, what… what the client decides to do with this context. This is just, you know, contact with payload, and whatever the later span decides, it's another API call, another decision. You cannot say when you're sending a trace, the trace context itself doesn't say anything, does not have any decision or flag to say if it's, you know, link file or whatever. But I'm thinking…
**Christophe Kamphaus (jemmic sarl)** 25:01 The environment variable where you configure What's up to you is… Parent, or link?
Would you propagate that to any children? In which case, they would automatically get the same configuration.
**Robert Pająk (Splunk Inc.)** 25:22 Mmm… Not really, because the configuration… the configuration is not via… is not specified.
So, in each language, this configuration to opt into it is not defined here in this PR.
It's not something…
**Alan Clucas (Pipekit Inc)** 25:40 Defined by environment variables.
**Robert Pająk (Splunk Inc.)** 25:42 Yep.
**Alan Clucas (Pipekit Inc)** 25:43 In the usual hotel way, it's not… that's not the thing.
It's instead.
SDK.
**Christophe Kamphaus (jemmic sarl)** 25:54 Okay.
**Alan Clucas (Pipekit Inc)** 25:55 It… this does make a lot of sense, because when we were writing our talk.
for Prague, I was like, oh, I have to actually write all this Python, even though we've done this work. So I appreciate what you're doing here.
Makes a lot of sense that we… Do automat… have a much easier onboarding route for people to be able to.
Pick up this propagation technique.
**Robert Pająk (Splunk Inc.)** 26:23 There's also one reason why it's not enabled by default, is that usually when you have HTTP propagation, if you want to don't want to make it work, you just make a proxy in front on some, you know, application firewall.
For, you know, for propagating, for forking new processes, you do not have any kind of layer, kind of… needs to be implemented. So that's why it's also opt-in. And we are also thinking of having some even more granular configuration.
Should we just propagate trace context?
Or both baggage and trace, con- trace con… and context?
As for now, we felt that At this point of time, to make the specification, and, you know, work faster and get faster feedback. We think that it's better just to bundle up together, like, the whole HTTP instrumentation works the same way, where you have the propagation, it works for every propagator, it is configured, it's always everything, so it propagates both trace context baggage. So we decided that probably for, you know, initial development version, we should probably keep the same behavior.
And if we later get some feedback that we need more general configuration on the, you know, instrumentation agents, SDKs, then we'll just add probably more configuration, should we, you know, just block list the package, or make an allo list for concrete, you know, payloads that we propagate.
**Christophe Kamphaus (jemmic sarl)** 27:58 Yeah, makes sense.
**Robert Pająk (Splunk Inc.)** 28:00 Intentionally left out from here.
**Christophe Kamphaus (jemmic sarl)** 28:07 One question… in a CICD environment.
Would you turn propagation on by default?
Or would you send for every CLI?
Enables the opt-in.
**Alan Clucas (Pipekit Inc)** 28:28 I would… I would always emit… to my children.
And then the CLI has to, ideally.
pick that… CLI tools are picking it up, that's their job.
And ideally, you would say, yes, you do do it, and… So you get full traces with everything.
**Robert Pająk (Splunk Inc.)** 28:53 This is consistent with this proposal, I think.
**Alan Clucas (Pipekit Inc)** 28:56 Yeah.
Because it's… you can always, you know, in most CI tools, you… you've got the option to… manipulate your environment prior to invoking a shell script, and so it's trivial to unset transparent at that point, if you really don't want propagation.
**Christophe Kamphaus (jemmic sarl)** 29:23 Yeah.
**Alan Clucas (Pipekit Inc)** 29:23 Whereas it's much harder to do the opposite. So, I would inject always, and then… When you're… Collector team come along and say.
You're using 20GB a minute, please stop.
**Christophe Kamphaus (jemmic sarl)** 29:39 No, we.
**Alan Clucas (Pipekit Inc)** 29:39 It's a filter.
**Christophe Kamphaus (jemmic sarl)** 29:45 Yeah, makes sense.
**Carlos Alberto Cortez (Dash0)** 29:53 By the way, there is a… Slightly related to, like, called Trace Continuation Strategy.
I don't know if you had a chance to look into that, because it has a similar concept about Dropping the incoming parent context, but that's, like, a general case. And likewise, when you're injecting.
And it has the same situation about in case you want to just accept the propagation.
And then… but instead of using that as a direct parent, you use it as a link.
**Robert Pająk (Splunk Inc.)** 30:32 Paris is already in OTEP, or there's some proposal? Do you think I should double-check into something?
**Carlos Alberto Cortez (Dash0)** 30:37 Yeah, there's another tip. Actually, I would like to mention that in the… I will mention that in… I didn't write that myself. Let me paste the document in the, in your agenda.
But, yeah, it's not a tab, it was opened by the Python maintainer.
And, yeah, you need some… Actually, I say, where's that?
Oh, there you found it.
Sorry, heh.
I'm gonna paste it right below your… there we are.
And I will paste it in the chat here as well.
Right.
**Robert Pająk (Splunk Inc.)** 31:19 I sold this.
**Carlos Alberto Cortez (Dash0)** 31:21 Yeah, I think that the implementation is a little bit different, of course, because it's more general case, let's say.
But maybe, some review from your side would be great. One of the things there, and we don't have to discuss it here because it's not completely related, is that the author wants to add a new method at the tracer level.
to inject, which is kind of, I don't know whether that will work. So basically, new methods at the tracer level called eject, or something like that.
which will wrap up the propagation injection, and all that. I don't… I'm not sure. That's a… will be the way to go. But, yeah, that's the thing, like… what they are trying to do. And of course, the problem is that this is the same situation, but made more general, you know?
In all cases, you guys, yeah.
Get your, your, your eyes on that.
**Robert Pająk (Splunk Inc.)** 32:17 So, I think what is important is to keep, okay, so I will try to check it, and also see if it's conflicting, or anything like that, if I will see that, and probably we should block the stabilization.
of anything, you know, related to the process injection configuration, depend… just wait on the result of this one. But right now, we just need to do something for development, for We can, you know…
**Carlos Alberto Cortez (Dash0)** 32:45 Yeah, yeah, I would say at the very least, probably there's a chance to have some similar semantics, so people, like, you know, having, like, for the general.
**Robert Pająk (Splunk Inc.)** 32:53 Yes.
**Carlos Alberto Cortez (Dash0)** 32:54 And then it's like, yeah.
**Christophe Kamphaus (jemmic sarl)** 32:58 Okay, if I understand this right… It's if you have ingress or egress across a trust boundary, You want to control.
explicitly, whether it's a branch link.
Whether it's parent-children spans, or if it's a span link, linking both traces.
**Carlos Alberto Cortez (Dash0)** 33:21 Yeah, and then there's this concept of something called decider, which is similar to Sampler, but different, because sampler is, like, do I give the span or not? And the decider takes apparent context, or sorry, a propagation context, and then it just decides what to do, you know? And you've got to specify those deciders at configuration time.
**Christophe Kamphaus (jemmic sarl)** 33:43 Woodsy cider needs some additional context?
**Robert Pająk (Splunk Inc.)** 33:46 Yes, trace state. I think I saw you. There's an additional trace state.
So… Because…
**Christophe Kamphaus (jemmic sarl)** 33:54 Yeah, I'm thinking, if you just get the… spend context, how would he decide on no?
whether to create a new trace or continue the previous one.
**Carlos Alberto Cortez (Dash0)** 34:07 Yeah, I think that there are different deciders, in the same way there are different samplers, so there was… there's, like, always, always let it go, which is the default, and there's one called Always Rest of the span, which means that All of your response at this service are configured to not have… to be root level, and one that's say, keep the propagation only as a link, and then you can define your own, which would be custom, which can rely on other checks, like transparent or trace state, for example.
**Christophe Kamphaus (jemmic sarl)** 34:37 Okay, in that case, you could send check for any baggage or any attributes.
**Robert Pająk (Splunk Inc.)** 34:44 That's the problem here, it does not cover baggage, if I remember correctly.
**Christophe Kamphaus (jemmic sarl)** 34:47 Oh.
**Carlos Alberto Cortez (Dash0)** 34:48 Yeah, I think that it is mentioned, but it's left out on purpose, and yeah, so that's one of the other things, yeah.
**Christophe Kamphaus (jemmic sarl)** 35:01 Yeah, it's interesting.
**Carlos Alberto Cortez (Dash0)** 35:03 Anyway, we don't have to discuss that here, but yeah, it would be nice for you to check out eventually. I think there's some potential overlap in semantics.
**Robert Pająk (Splunk Inc.)** 35:14 Yeah, I can see already that there is…
**Christophe Kamphaus (jemmic sarl)** 35:34 Yeah?
Anything else?
**Robert Pająk (Splunk Inc.)** 35:41 So, I will try to… Review this, and just let you know, when it's ready for another round of review.
First, I would like, like, us from CAD to have a first iteration of WorkVyPR, and then make it public.
**Christophe Kamphaus (jemmic sarl)** 36:00 Sounds good.
I see Adriel has also joined.
**Adriel Quinn Perkins (Liatrio)** 36:10 I've been here.
**Christophe Kamphaus (jemmic sarl)** 36:11 Yeah.
**Adriel Quinn Perkins (Liatrio)** 36:11 Just listening.
**Christophe Kamphaus (jemmic sarl)** 36:13 Yeah, I have a question for you.
about the, open telemetry infra for AICD.
I thought about… Just trying out that stuff, sending… using the GitHub receiver.
And sending spans into open search.
Just trying it out on my own.
Infrastructure, to see how to configure it, and so.
Any, any point to how to get started?
**Adriel Quinn Perkins (Liatrio)** 36:52 Are you wanting to do it on your own infrastructure, or are you wanting to do it on the hosted infrastructure?
And are you wanting to do it from the OTEL GitHub org, or your own private?
**Christophe Kamphaus (jemmic sarl)** 37:04 On my private account to start with.
**Adriel Quinn Perkins (Liatrio)** 37:09 Yeah, so my recommendation would definitely be, I mean, you'll need a GitHub app. The GitHub receiver is documented, so, it'll tell you what you need to set up there for traces. Because GitHub is public, you will need to figure out how to make it secure without opening it to the World Wide Web. The best way that I've found to do that is to, when you set up your GitHub app, point it to a public URL, have that public URL be a Cloudflare Zero Trust endpoint. If you have a Cloudflare account, it's usually free. That's… how I've set up the infrastructure on the OpenTelemetry side. But if using their Zero Trust, tunnels, basically it routes to their edge nodes, and then you're able to do, like, an allow list of GitHub runner IP addresses, and then you can set up your secret, and then configure your secret for the receiver so that it still does HMAC validation against all the requests.
That's for the GitHub event side, and then for the GitHub, The runner instrumentation itself, same kind of principle. If you look at the shared workflows repository, sorry for my dogs in the background, they're being psychos right now. I don't know why, But, yeah, if you can figure out, like, if you can, look at the shared workflows repository, and… Look at the actual workflows. It's so it's shared hyphen workflow.
Yeah, it's the top one.
**Christophe Kamphaus (jemmic sarl)** 38:49 Stop.
Nope.
**Adriel Quinn Perkins (Liatrio)** 38:54 Going to GitHub.
Go into… Workflows.
Scroll down to… Pull request dashboard.
Scroll all the way down.
So if you look here, starting on line 75, you'll see that there's various pieces of information here. The headers require a token, so that is just the basic or bearer TokenAuth, extension in the GitHub, or in the, hotel collector, and so I have created a dedicated GH, you know, an OTLP token, essentially, for that authentication mechanism, because it's still going over the wide internet. So, you have two… you have essentially two fundamental protections.
Those are, IP-allowed listing, based off of runner IDs, runner IP, ranges. By the way, it's thousands, it's, like, literally thousands of IP ranges that are huge, right? It's, it's fundamentally, it's, like, all of Azure.
**Christophe Kamphaus (jemmic sarl)** 40:01 Oh, okay.
**Adriel Quinn Perkins (Liatrio)** 40:02 Yeah, like, so you're opening up pretty, pretty, you know, that's why I recommend using Cloudflare Zero Trust and Tunnels, so that it's not directly exposed to the internet, but it has to go through their edge servers with the IP allow listing set up there through their WAF.
And then… secondary mechanism is gonna be for GitHub Receiver, it's gonna be a GitHub app, secret that it does, and then for the OTLP receiver, it's gonna be your own, generated bearer token.
And there's really no other way to do it.
Sadly.
**Christophe Kamphaus (jemmic sarl)** 40:39 Okay.
No problem, I will take a look.
**Adriel Quinn Perkins (Liatrio)** 40:43 If you want to see the config, I can share the config with you, like, on, on, the, the collector config, I mean. Just, I need your information for, GitHub, so that I can add you to the private repository, because it's a private repository that I maintain. Sure. So I can show you the repo directly.
**Christophe Kamphaus (jemmic sarl)** 41:04 I will send it to you on Slack.
**Adriel Quinn Perkins (Liatrio)** 41:09 Okay, sounds good.
**Christophe Kamphaus (jemmic sarl)** 41:12 Yep.
So, basically, I thought about Trying an end-to-end, demonstration of, long-running events.
Trying that out.
And, yeah, I thought what would be needed for that.
Basically, Here, we would also need to… Emmits the long-running You see, span lifecycle Events.
So, a wrapper would probably be needed.
to emit CLOC records.
Similar to the hotel CLI.
And then on the backend side, after the collector, Emit C-SPAN, yeah.
It would also, if I want to show it in progress, I would have to… Improve my connector to also keep pushing spans without eyesore.
As a result, duration, or… Keep emitting the same span, and some… Open search, we need to duplicate some.
And there, I run into other issues, because by default, spans are stored immutable.
In a data stream.
So it would need a separate index to put SOs.
In progress months.
So, yeah.
It's a fun project, though, for Christmas.
**Adriel Quinn Perkins (Liatrio)** 42:43 Cool, have fun. Just send me the… the info, and I'll get you the deets.
**Christophe Kamphaus (jemmic sarl)** 42:47 Will do.
Yeah, that's it from my side.
If there's nothing else, then have a good day, and see you next time, or… Yeah, question. I think… Sometime we will have a break over Christmas. I'm not sure if it's next week already, or the two weeks after.
**Robert Pająk (Splunk Inc.)** 43:26 Give me a sec, I'll trick.
**Christophe Kamphaus (jemmic sarl)** 43:42 From what I see, the calendar has not yet been updated.
**Robert Pająk (Splunk Inc.)** 43:57 Yes, it's not updated yet, yeah.
**Christophe Kamphaus (jemmic sarl)** 44:00 Okay, so I'm… I guess we will see Josa next week.
And, have a good day.
**Robert Pająk (Splunk Inc.)** 44:12 Right?
**Adriel Quinn Perkins (Liatrio)** 44:12 Take care.
**Christophe Kamphaus (jemmic sarl)** 44:14 You too.
