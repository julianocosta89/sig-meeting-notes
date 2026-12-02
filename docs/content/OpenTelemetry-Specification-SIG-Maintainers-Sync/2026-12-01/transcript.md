SIG: OpenTelemetry Specification SIG + Maintainers Sync
Date: 2026-12-01
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Robert Pająk (Splunk Inc.)** 01:37 Hello, hello, can you hear me?
**Juliano Costa (Dash0)** 01:41 Hello, hello! Yes!
**Robert Pająk (Splunk Inc.)** 01:45 Nice. We will wait at least 3 minutes.
I'll be moderating this meeting, as you can re… Three agenda items.
So, first of all, welcome everyone. If anyone has any topics, please add them to the agenda, and I also encourage anyone, everyone to add yourself to the attendees, please.
I'll just add myself.
anything?
Hello, hello.
Okay.
I see.
We have already a bunch of people.
So, I'll start sharing my screen.
Okay, so hello everyone. We have 3 topics for today, right now, but if there's anything that you want to discuss, you can feel free to add anything to the agenda items, even during the call, if anything will feel to you important.
I will just maybe start with mine, because it's very quick, quick stuff. I gave 3 minutes just, in case there's any conversations, but, Maybe not. So I, I was just, I just got a notification from GitHub that one of the issues is getting stale, and I just saw that, actually, this issue was kind of real… Kind of, maybe.
important, maybe not important, but it was accurate. So one of the issues was kind of pointing out that the usage of the producer and consumer spans was unclear if it's also considering kind of in-memory queues, like, kind of in-memory, like, communication, or also exter… only external, like Kafka and message queues and stuff like that. So there was already a lot of prior conversations, that was leaning towards that it's also about, in-memory process consumers, that's, and this PR just wanted to capture if it's really… I just wanted to have a decision here, because there was a lot of conversations And, in different PRs, I used… I used AI to find a lot… some PRs, because it occurred that it was… there were a lot of conversations, there were six which were asking if they can, use… if they should use internal spans for for this kind of, communication, or should they use, producer and consumer? So I just thought that let's try to… to codify it, to make it clear.
And, I'm mostly asking Ludomua to take a look, because she had some pure art and a lot of conversations. I think that Ludomua is not on the call today, unless she joined… No, she's not here. But if you have any, if you have any, you know, kind of experience here, just take a look and review, and yeah.
Any questions?
Alright, so let's… Move to more interesting.
agent items.
Riano, do you want to share your screen?
**Juliano Costa (Dash0)** 06:37 Yeah, I can do that, but let's lower the expectations here, please. Pledge is yours.
Cook, let me… Let me share… Cool. So, Claude helped me out, putting together the page.
But the proposal part is mine, but I want to show a couple of things before. So basically, we have verbosity for… For logs, since logs exist.
we have verbosity, for metrics, even though they are not, like, defined in the… in the spec as of today. Like, in the… in the collector, we have metrics Detailed, or, are not. Like, you can define the metric level on the collector as of today, and there are some metrics that are only Emitted if you set as the telemetry level is detailed.
But we do not have anything for… for traces or expense.
So the… the proposal here is, like, we already had this proposal before, just, so everyone knows, like, there are a couple of things that I… I added here, some were pretty cool, like this one from Severine. It got, like, 30 thumbs up. I think it's the one that had the most, upvotes.
And, I think we never agreed on a solution, but I did like the idea from Brad here, where he proposed, like, hotel-traced verbosity, and he did propose, like, quiet, minimal, normal, and detailed.
So for my, proposal here, what I… I did, I… I used, kind of, known, which would be, like, the same as SDK disable, so nothing is emitted. Minimal would just keep server, client, producer, consumer.
And root spans, so, like, even if the root is internal for some reason, then we would have, the root span.
Then the default that… This would be kind of an opinionated way of us, hotel maintainers.
Saying what should be… Emitted by default, and here would have some, middleware hubs in the middle, and then if for any reason the person wants everything that the SDK, or everything that the instrumentation can emit, then we would have the, an extra level called detailed, where we would have all the TCP lookup, DNS, lookup, TCP connect, and whatever.
So, like, This is, kind of the… how the spend would change.
So what is cool about this is that, depending on what we… what the user chooses.
the… the spend is… so, like.
if I go for, let's say here, for, minimal. So, this offVerify is the active, active spend, so whenever select orders is being created.
the child, like, select orders would be a child of this one, so this middleware here wouldn't even be created, so we wouldn't lose the relationship, the hierarchy of the trace.
And then, if the user chooses the full, then the active span is middleware, then select orders is a child of the middleware hub.
router here. I have an example here with environment variable configuration, and also for declarative config.
I think this already exists today, where we can disable instrumentations, and then we would add something like this verbosity here. I'm hoping for the naming and stuff, I think that we can agree, but the main point is that Concept and the idea of having a trace verbosity.
Yeah, basically that's it. The page is on the, SIG Meeting notes, so you can take a look. I have a bunch of links with, history.
I think one of the main problems that we have as of today is that, as we do not have anything defined in the spec.
each, SDK is implemented in a different way. So, like, we have something already in Java, where with the Java 3.0, some internal instrumentations are already disabled.
For JavaScript, we have a couple of different ways of doing, depending on the… on the framework that you are using, and the library that you are using. We have Python.NET, Ruby, PHP, And, well, the collector is, like, this service telemetraces level, which is just basic and known today, but, like, I think the collector is not meaningful for what we are discussing, here. But, like, if you… the main point is, if you want to read more.
We have content here, and also some… Some opinions that… Were already raised, and people that were aligned, and people that raised concerns, throughout this Couple of years where this was already discussed.
Questions.
**David Ashpole (Google LLC)** 12:58 Can you go back to the, yeah, there, the example trace? I think one of the things here that has been a, like, a, I guess an engineering challenge… so actually.
I'll step back. I actually discussed this problem last… last week or the week before at the sampling SIG as well.
And I think that's a great place for this conversation to… Yeah, so you can see the meeting notes from last week as well. So we're actually… I think there's a bunch of people, or at least… at least me, who's interested in this problem.
And I think the sampling SIG is a good place to work out some of the details. I think the most useful thing, maybe, to point out here is that In order to get the ability to turn off Spans, but keep the tree intact.
We need the spans to actually be either suppressed in the SDK, meaning You continue the existing context.
Or we need the start span call never to be made in the first place in the instrumentation layer.
Because today, if you… once you call start span.
The span either gets filtered out, which breaks your trace tree, or… you sample it, right? So, I think that's one of the, like, building blocks that's missing for something like this to become a reality.
I… I would generally say that In past discussions, there's been fairly broad support for the idea of Like… high-level SDK config and levels for controlling telemetry, though. So I… I think there's probably… I won't speak for others, but I feel like that's probably something that most people think is a reasonable idea.
Jack.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 14:39 So you mentioned that we need, we need, like, a mechanism to be able to… to be able to do this, where the trace is unbroken.
In my head, we have a little lever, we just need the spec to be able to reference this language, and the lever is the, you know, what a no-op span does, and we leverage that with this, tracer-disabled feature, and that's what allows you to selectively disable scopes without breaking traces, and so, you know, I think if we were going to write language about verbosity and, And, you know, what happens when the config, specifies that spans should be turned off based on their verbosity? We would just have to, like, leverage that same, That same language.
**Juliano Costa (Dash0)** 15:29 Yeah, I think that that's the path that we should go. David, going back to what you said, I don't think sampling is the right place to discuss this, because, simple… is something that we do after day spend is created, and after day spend is created, this would be… too cost… too costly, because then we would produce this pen, and then… Like, drop it, and then re-parent the spans, so that would be, like, too much work to do within the application, and we want to be, less overhead as possible within the application, so ideally, we wouldn't even create this spend, so we… we would go in the approach that you say, hey, we're not even call, we start spend if this, XYZ verbosity level is set.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 16:35 Bye.
I think we're fine, actually. So this is all happening at the tracer level, right? So this is a tracer level config you've proposed, and right now, the spec has language that specifies what happens when a tracer is disabled.
And when a tracer is disabled, you know, the implementations are supposed to substitute a no-op tracer. And, you know, there's still a start span, there's still an end span, you know, operations, you know, attached to a no-op tracer, and those just, like, silently pretend that the span was never there.
And such that, like, children are properly linked to the original parent. And so, I think this would just function in the same way. Like, you know, if you decide that a tracer is disabled based on the verbosity settings from the user, then, you know, that tracer just acts like a no-op tracer, the same way as if it was disabled.
**David Ashpole (Google LLC)** 17:28 Yep, I actually think… yeah, you're right, Chuck.
**Juliano Costa (Dash0)** 17:31 Cool. That's nice. One thing, though, that I haven't documented here, and it is a concern for me, is, making sure that we are able to differentiate, internal expense from manual expense. So sometimes people create, Manual response.
And usually they are internal.
So, if they suppress internal expense, and we have, like, let's say a rule that we're gonna suppress all the internal expense.
We should have something that would suppress internal expense from instrumentations, but not internal expense from manual instrumentation. So, it's tricky, but maybe something to discuss.
Throughout this journey.
**David Ashpole (Google LLC)** 18:24 I would maybe prefer to see something less opinionated, at least as the initial proposal, like, In the API, there would be a way to pass verbosity, And then… in the SDK config, there would be a way to set minimum verbosity.
Similar to logs.
But I haven't… I haven't thought too much about Client, server, producer, like…
**Robert Pająk (Splunk Inc.)** 18:50 Jack, do I remember correctly that the enable-disabled is also, like, selected, like, there's a select for the scope name, or something like that? Yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 19:02 Yeah, that's what you see here on the screen right there. So he's indicating that the I.O. OpenTelemetry FS scope is disabled, so… Yeah.
**Robert Pająk (Splunk Inc.)** 19:14 So this should work for Manuel, kind of.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 19:19 Yeah, as long as the manual instrumentation has a separate scope, yeah, and of course it would, so, Yeah.
So I linked a different PR in the notes, and it's to David's OTEP about adding instrumentation stability, and I think… I think whatever we do here, these problems are intersecting too much to have two different mechanisms. They're just too closely related.
You know, both of them tried to, provide, like, a new API where you indicate, some sort of an innumerable expression of, of, like, its verbosity, of its stability, you know, like, sometimes one concept leads into the other, and then you have the SDK controls to be able to turn things on and turn things off.
based on those, the, you know, that information that was specified at the API level. And so, like, the stability, API, the stability level API that David proposed, I think it's nice, and I see Liudmila's on this call because, it integrates nicely with what we're… what we do in semantic conventions. You know, in semantic conventions, we can say, hey, like, this… This semantic convention could, you know, it should be… it should be under this stability level, and you know, you express that in your instrumentation, and all the controls just kind of work off that. But, yeah, like, whatever we do here, let's, we're only going to do one thing. At least, that's the stance that I'm taking. So, let's make sure that we consider all the use cases of instrumentation stability as well in this, and, like, you know, we pick the right solution.
**David Ashpole (Google LLC)** 21:05 I would like them to look similar, If we can.
But I think that they are describing two orthogonal things about a piece of telemetry.
Like, I… I guess I don't…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 21:17 I think they're orthogonal enough that, like, you couldn't, like, handle your verbosity problems with a stability level, or vice versa?
**David Ashpole (Google LLC)** 21:24 It's like… Y-yeah, I, I… I think they're orthogonal enough. Like, when something becomes more stable, it doesn't become more important. I think it makes the discussion of graduating things kind of complicated, because you're like, okay, here we have this debug.
Trace, but, like, now we're graduating it, so, like, do we… do we need to promote it to info now, or… But if it's If we have two orthogonal things, which are… oh, this is a… Like, an error event.
but it's in development right now, then the process of, like, defining things and graduating things, I think.
Stays, like, simple and reasonable, and we can more easily describe what our policies are.
around things.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:14 But I think.
**David Ashpole (Google LLC)** 22:14 We have them.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:17 So I think, like, you said a good thing in there, though, that, like, they should… they should look similar in shape. The APIs should look similar, the control mechanisms should look similar, and, you know, I think… maybe in both cases, the thing that you're specifying for that value in the API, whether it's stability level or verbosity, it comes directly from semantic conventions.
**David Ashpole (Google LLC)** 22:38 100%.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:39 Right? So, they're just, like, two different fields that Semantic Inventions has an opinion about.
**Juliano Costa (Dash0)** 22:51 Oh, I appreciate the time and the discussion.
It's my first time here, so… Thank you.
**David Ashpole (Google LLC)** 22:59 Yeah, brave.
**Juliano Costa (Dash0)** 23:03 So, that's a good question. What is the next step here?
So, like, should I, based on what we discussed, come up with a proposal, raise an OTAP or something, or… I come back next week with a refined version, and we keep discussing…
**David Ashpole (Google LLC)** 23:26 I would be open… I would be happy to review an OTEP. I'm not sure about others, if we feel like we need more discussion.
**Liudmila Molkova** 23:35 Avada Surbhi and Adapt.
**David Ashpole (Google LLC)** 23:40 Yes, thank you for bringing us.
**Juliano Costa (Dash0)** 23:43 Thank you.
**Robert Pająk (Splunk Inc.)** 23:47 Okay, then I think we can move to the next topic.
Trask, do you want to share your screen?
Okay.
We cannot hear you unless you're not speaking.
Yet.
No, we cannot hear you.
**Trask Stalnaker (Microsoft Corporation)** 24:13 How about now?
**Robert Pająk (Splunk Inc.)** 24:15 It's working, we can hear you.
Awesome.
So she's your heart.
**Trask Stalnaker (Microsoft Corporation)** 24:20 All right, so this was brought, by Serkan, yesterday in the semantic invention SIG, but I think this… See, for SDK health metrics.
I think this group of folks probably has more, ownership, and so wanted to bring it here to get… feedback.
It's… kind of looking for, right, some kind of uptime signal to, basically your pipeline health, your SDK health, very basic. And there was some discussion here, and, A couple of interesting findings here, That wanted to get more feedback on, because there was a recommendation to use this for that sort of uptime metric.
So… in Java, So, it is… The only kind of gap there is it's not reported on the very first interval, because it's, the first collection time is collected from the first collection, so it's only reported at the second collection.
And the other, maybe bigger thing I wanted… I was curious about is, in Go, So it's… reported via the global, meter provider, and I was kind of… I'm not sure what, actually, Java is doing around that.
And certainly there's some part of that that makes sense, that, right, the SDK health could go to a separate Place, or separate signal.
But there's also something nice about it.
being in, like, having whatever, your current, reporting is to, say, a collector, to a backend pipeline for that, to always have some kind of basic health metric or uptime signal. So, I was curious if… Either of those had been discussed, or, if anybody has thoughts here.
**David Ashpole (Google LLC)** 27:16 Yeah, I could see arguments for both, like… One thing I think some people might… whoops.
Sorry.
One thing I think might be, like, a pattern would be to take your self-observability metrics and, like, stick them on a Prometheus endpoint or something.
Where it doesn't depend on the OTEL SDK as much.
So I can… I can see wanting to separate them, and I can also see Having them be in the same one be kind of valuable.
Yeah, for the record, goes, not accepting a separate meter provider is just because it's not stable yet, so we can't add the API. But we, I think, fully intend to.
**Trask Stalnaker (Microsoft Corporation)** 28:03 Would the default be to the global still, or… like, as a… so I guess one kind of question is, say you have multiple meter providers registered in your app.
Do each one of them send… Their own metric.
To their own endpoint.
by default, I guess kind of looking at what's the default behavior.
And… what, Jack, do you know what, offhand, what Java does in that regard?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:39 Yeah, Java, for any internal metrics about the metrics SDK, it uses the, like, the… the self-meter provider. So, like.
You know, if… for the… for a periodic metric reader registered to a particular meter provider, that periodic metric reader is gonna create metrics against the meter provider that it was associated with.
And so, you know, apply to your.
**Trask Stalnaker (Microsoft Corporation)** 29:09 So if you have multiple meetings.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 29:10 providers, they go to… each one has a separate, you know, self-instrumentation going to whatever endpoint the telemetry is configured to be exported to.
**Trask Stalnaker (Microsoft Corporation)** 29:26 Should we… is that something that, I mean, I feel like the… Whatever the behavior is would be good to have it consistent across SDKs, languages…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 29:41 Yeah, and I… I would say that… Like, this is actually, probably… like, off the top of my head, it seems like a strictly better solution to, register metrics against the meter provider that a metric reader is associated with, because think about what's happening if there's multiple metric readers that are producing metrics against a global.
They're gonna create the same scope.
the same instrument name and record the same telemetry, and then, like, what happens? I think, like, that… those… those measurements are… are… are part of the same series, and so I think the data gets corrupted.
**David Ashpole (Google LLC)** 30:20 I…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:20 But I… it depends on the…
**David Ashpole (Google LLC)** 30:21 voted.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:22 Type it.
**David Ashpole (Google LLC)** 30:23 I think we have component IDs on everything, right?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:27 Component IDs, and are those… those are global, then, to ensure that they're part of separate series?
**David Ashpole (Google LLC)** 30:34 the… I don't remember what the spec language is. In Go, we have, like, an atomic… Counter or something that gets incremented when you create new stuff.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:44 Yeah.
**David Ashpole (Google LLC)** 30:44 There was a proposal for component names, and then you could intentionally make them collide, maybe, but, yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:55 So that avoids that level of… Problem, but… You still end up with, All of your… your… your telemetry for the meter providers going to global rather than to… Whatever endpoint is associated with that meter provider.
Yeah, Trask, I think we should… I think we should spec this, like… That's all.
**Trask Stalnaker (Microsoft Corporation)** 31:29 Yeah, Serkan, thanks for joining the, Let us know what I missed.
**Serkan Kenar (Microsoft)** 31:38 Thank you so much, Trask. First time here, Serkan Kenar. I'm the one, like, proposing this one, actually.
Just to be clear, like, my initial proposal was actually adding a new metric, like, whether that makes sense or not, and then the comment was, like, maybe we can utilize the collection.duration.
But the main idea is, like, to understand the… The health of the pipeline itself.
So, like, multiple meter providers, multiple metric readers should get their own Like, uptime signals, so that we can understand that this pipeline is actually working, even though the application itself is idle.
So that's the main idea, main focus, actually.
if you see this is, like, a duplicate, or there's, like, quite an overlap with the duration, then I would suggest, like, as Trask is also asking, maybe we should make it more… consistent across all the SDK implementations.
So, I want to get your…
**Trask Stalnaker (Microsoft Corporation)** 32:43 the, the…
**Serkan Kenar (Microsoft)** 32:44 Like, a canary metric sort of idea.
**Trask Stalnaker (Microsoft Corporation)** 32:49 The other thought there would be, Oh, after the fir- like, if we want to kind of bless this as the uptime metric, we could report it… oh, you can't really report it. Can you report a histogram with zero… Yeah, you can. The count is 0, total zero, count is zero.
**David Ashpole (Google LLC)** 33:16 Yep.
I don't know if it gets sent?
**Trask Stalnaker (Microsoft Corporation)** 33:20 Oh, if that does.
**David Ashpole (Google LLC)** 33:21 It wouldn't get sent for deltas. Yeah. It might get sent for cumulatives if you intentionally recorded zero.
But probably depends on the SDK, maybe.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 33:31 But the zero that you're recording is still a measurement that contributes to one of the buckets.
**David Ashpole (Google LLC)** 33:40 Oh yeah, oh yeah, you're right.
**Serkan Kenar (Microsoft)** 33:46 In terms of, like, the Kenarry, the problem is if the pipeline is not healthy, the metrics are not getting published.
Then this uptime signal or the duration is also not getting published.
So the only signal that we're getting is, like, in the case of, like, a healthy scenario, like, the happy scenario.
Otherwise, if there's a lack of information, lack of signal, then we assume that this particular… Instance is not healthy.
**Joshua MacDonald (Microsoft)** 34:24 I put a link in the issue to some older discussions about this same topic. There was an OTEP a few years back. There is a specification issue filed on the.
**Serkan Kenar (Microsoft)** 34:33 I agree.
**Joshua MacDonald (Microsoft)** 34:33 topic.
From a very.
**Serkan Kenar (Microsoft)** 34:35 I've collected these things, like, Joshua, thank you very much. Like, maybe some of the previous work links must be pointing to that one.
**Joshua MacDonald (Microsoft)** 34:42 Yeah.
**Serkan Kenar (Microsoft)** 34:42 What's your suggestion about, like, Taking the, like, the diff… difference…
**Joshua MacDonald (Microsoft)** 34:48 Yeah, for one thing I was gonna say, it's nice, like, when you look at Prometheus, it has a very well-defined up metric, and it's not something that you can report yourself. You need to have an external health signal to make that measurement up. But when you're pushing your own deltas, it's nice to think about the derivative of uptime matching the up metric that Prometheus would compute.
In that sense, it kind of makes… An ideal case is to make this metric special, because you have timestamps on your On your measurement that need to match the derivative should be 1. When time passes, you are up, and your up derivative is 1. So that these are not sort of ordinary metric observations, these are, like, self-health reported metric observations through the reader. I'd support that idea, for sure.
this seems to be separate from the question of how you get your meter provider, and I would, like, for me, the answer would be put it in the reader, it's special, because we want the derivative to be 1 with time.
And thank you.
**Serkan Kenar (Microsoft)** 35:58 So my understanding is, like, yes, we do need some sort of, like, an uptime signal or Kenarry signal that shows the health of the…
**Joshua MacDonald (Microsoft)** 36:10 I would support that.
**Serkan Kenar (Microsoft)** 36:11 Okay.
Thank you.
**Trask Stalnaker (Microsoft Corporation)** 36:18 It feels like often enough requested thing, and a fairly cheap enough thing, even if it's… Slightly duplicative of… You know, reusing something existing.
That it would be… could be valuable.
Especially if it has some special properties, as Josh was mentioning.
**Serkan Kenar (Microsoft)** 36:48 Okay, let me, like, update my proposal and, like, pursue on this one, like, prepare a PR for that one.
A design, and maybe we can have the design discussion later.
Thank you.
Thank you for the feedback.
**Trask Stalnaker (Microsoft Corporation)** 37:06 Yeah, thanks for joining. Any other thoughts on that one?
Otherwise, back to you, Robert.
**Robert Pająk (Splunk Inc.)** 37:20 Okay, so this is the end of the written agenda.
Are there any other topics that people want to bring up that are not in the agenda?
Some announcements, you know, forced them.
It's coming. This one that comes to my mind.
Alright, then thank you everyone for joining. It was nice having you here and having all the discussions.
And have a nice day, see you later, guys!
**Serkan Kenar (Microsoft)** 37:47 Thank you, bye.
**Trask Stalnaker (Microsoft Corporation)** 37:48 Bye.
**Liudmila Molkova** 37:49 Thanks.
