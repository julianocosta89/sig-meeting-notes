SIG: Ruby SIG
Date: 2026-12-01
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Robb Kidd (he/him)** 00:28 Hello!
**Kayla Reopelle (New Relic, Inc.)** 00:33 Hello!
**Robb Kidd (he/him)** 00:35 Whoa.
Yeah, I was out last week, too.
**Kayla Reopelle (New Relic, Inc.)** 00:39 Yeah, yeah, not exactly the best week for getting things done.
But boy, did some people, open PRs.
**Robb Kidd (he/him)** 00:50 Yeah.
**Kayla Reopelle (New Relic, Inc.)** 01:00 Give it another minute.
Hey, Matt.
**Matt Wear** 01:24 Whoa.
**Kayla Reopelle (New Relic, Inc.)** 01:28 Alright, so… Here is… The meeting notes. We don't have anything on the agenda right now.
I know there's a lot of open pull requests that I at least need to catch up on, So, I don't know what the best use is of our time today, if it's… going through things, making plans, just merging PRs, I don't know, we can kind of see what feels right, But before… We get into that. Matt, did you go to the Spec SIG today?
**Matt Wear** 02:06 dead.
**Kayla Reopelle (New Relic, Inc.)** 02:07 Do you have any reports you'd like to share? Oh, I can share my screen.
**Matt Wear** 02:18 Sure, yeah. So… Giuliano had a… Trace Verbosity proposal.
**Kayla Reopelle (New Relic, Inc.)** 02:31 Sorry, Okay… Trace verbosity…
**Matt Wear** 02:41 I think if you scroll up, Quite a bit.
**Kayla Reopelle (New Relic, Inc.)** 02:44 Oh, okay, I'm on the wrong date.
**Matt Wear** 02:46 Yeah, it was kind of a short agenda, but… Yeah, so… He had clawed… clawed up this document to help explain the proposal, but the idea is kind of just, like.
You know, how you have… Log verbosities, like, debug info.
worn, etc. You kind of have… Trace Robbosity, and this has been talked about in OTEM, like, a few times, but if you kind of scroll down just a little bit.
On this document, this is kind of, like, an example of… Like, default verbosity.
And if you scroll up a little bit, you can kind of, like, toggle those to, like, minimal details, and it will update the trace.
**Kayla Reopelle (New Relic, Inc.)** 03:34 Interesting.
**Matt Wear** 03:35 But the idea is that, I think you would have to kind of classify spans as to what are… What are the more important ones that show up under, kind of, minimal… So, yeah, it'd be, like, the entry, exit, server, client, producer.
**Kayla Reopelle (New Relic, Inc.)** 03:58 Super.
**Matt Wear** 03:59 spans, and then… So this is different than sampling. This would kind of happen, I think, at, like, the start span level, and the span would not be started at all if, it did not meet your Verbosity setting.
So, like, you don't get into, like, these problems that you get into with sampling, where you, like.
lose your parents, or have to kind of reparent everything. It would just kind of effectively turn them off at the transfer provider level.
So…
**Robb Kidd (he/him)** 04:32 the… And a consequence I could see of that is, that… If the start span… If the span is not started and becomes the, like, so, a detailed span that might get… if the settings are set to minimal. I only want… I want minimal details, but… like, the DB… Basically, if a span isn't started and becomes the current span, any declarations of, set these span attributes Within the instrumentation would have to know No, no, don't do that either, because they would get attributes added to the wrong current span.
**Matt Wear** 05:13 It would, yeah, it would not get set as the current span.
**Robb Kidd (he/him)** 05:18 Well, so… I obviously need to read this, I haven't seen it, but… And, and the… If, if instrumentation… if… whether it's, like, custom instrumentation inside somebody's application, or, like, our auto instrumentation libraries, if a span isn't started to become the current span, the rest of the instrumentation that's Adding attributes to that span.
will be… Unless we can nerf that too, those attributes will get added to whatever the current span is.
**Matt Wear** 05:50 You're saying, just when you grab current stand out of thin air, the thing.
**Robb Kidd (he/him)** 05:55 Yeah.
**Matt Wear** 05:55 it is… isn't the thing that…
**Robb Kidd (he/him)** 05:58 If this new child that's a detailed span and doesn't meet the criteria… the selection criteria of the trace verbosity level.
That span doesn't get started, but the instrumentation still has… there are… it's more than just starting a… instrumentation is more than just starting spans. You're adding attributes to it, and span events, and logs.
All that stuff's gonna get associated with whatever… The current span was left as.
**Matt Wear** 06:27 It depends on the instrumentation. If you actually, like, have a handle on the span that you started, if you can do that, then,
**Robb Kidd (he/him)** 06:35 Well, yes, so supporting this would mean, like, instrumentation would have to…
**Kayla Reopelle (New Relic, Inc.)** 06:41 Sweden.
**Robb Kidd (he/him)** 06:42 get updated to… not assume that the current span is the one that you just started. It's… And you'll have to keep a reference to it, and… conditionally add the… or… I guess you… if you're only adding it to a reference to the span you thought you started.
Then, adding attributes to it.
Isn't a problem.
But that it would be an update to all instrumentation, to, like, Stop annotating the current span.
**Matt Wear** 07:13 Yeah, and I would say, in general, if you can have a handle to your span in the instrumentation and keep it, that's probably better than just grabbing the current span, because that can break for a lot of reasons. Sure. And, yeah, I think…
**Robb Kidd (he/him)** 07:27 But it… if… were we to implement this, I think it's a… that's an audit that would need to go and… Yeah.
Online.
**Matt Wear** 07:34 For sure, I think it's, like, a definite, like, good call-out that this is, like, one of the gotchas with this whole plan, is to make sure that, that there's a good plan for that, and…
**Robb Kidd (he/him)** 07:45 Yeah.
**Matt Wear** 07:47 And yeah, like, I kind of feel like…
**Robb Kidd (he/him)** 07:51 I mean, I like this idea as a way to… all those DB spans, instead of turning the… DB span… the DB instrumentation off.
you can now… instrumentation can now declare that certain DV spans are of a more detailed level than others.
And… Yeah.
**Matt Wear** 08:09 Yeah, I feel like one of the APIs that we kind of… that would be very nice to have. I understand probably why we don't have it would be… Find Sven?
So that you're not just, like, grabbing the current span blindly, and you can, like.
Put, like, a, you know, name and or attribute kind of selector on it, and it would kind of walk up the trace and try to find it.
But, generally, going up the trace is a bad idea, I think is, like, my… my two sides about everything.
**Robb Kidd (he/him)** 08:42 I've had times that I want it. It's, again, in that category of stuff of, like, I understand why we want that.
**Matt Wear** 08:47 People always.
**Robb Kidd (he/him)** 08:48 However…
**Matt Wear** 08:48 And we're kind of, like, working around that, right? Where we, like.
stash the rack span somewhere, you know?
**Robb Kidd (he/him)** 08:56 Yep.
**Matt Wear** 08:56 But, yeah, like, it makes your tracing system, like, extremely complicated, and…
**Robb Kidd (he/him)** 09:02 Well, you have a little… you have a mini… you have a mini storage and query system inside your application now, and… Yeah.
Not free compute.
**Matt Wear** 09:11 Yeah, and as you go up the tree, there's no guarantee that that span is still active, or hasn't been, you know, finished and flushed, and It's no longer…
**Robb Kidd (he/him)** 09:22 Async is a thing.
**Matt Wear** 09:23 useful.
**Robb Kidd (he/him)** 09:24 So the… is the goal here, to reduce The emission of spans.
**Matt Wear** 09:32 I think so, and
**Robb Kidd (he/him)** 09:35 So that… so that it's not something that needs to get edited, whether it's sampled or dropped or… And then stitched back together later. It's something that could happen.
at runtime.
**Matt Wear** 09:49 Yeah, and I think…
**Robb Kidd (he/him)** 09:50 Okay.
**Matt Wear** 09:50 Maybe you would even want to adjust your, adjust your verbosity at runtime, like, everything is going on, just keep it at minimal, and then problem occurs, like, crank it up to detailed, and then…
**Robb Kidd (he/him)** 10:06 it's a knob that could get chained… it's a knob that could get turned during runtime without a restart, is, I imagine, another desire.
**Matt Wear** 10:16 Yeah, it wasn't explicitly stated, it might be in this document, but…
**Robb Kidd (he/him)** 10:21 If it's not in this document, I imagine it's a very fast follow, and we might as well talk about it.
**Matt Wear** 10:26 Yeah, so I think, I think Giuliano was going to… start an OTEP on this. And he did… maybe… yeah, there's a Prior Discussions tab there.
Where he does kind of go over… this has been talked about, like, a lot through the history of hotel, and it has… Died for various reasons, so, like… Bum.
I think… whoever opens an OTEP, Is brave, and best of luck.
to any OTEP openers in this Yeah, in this area, just given that history, but I do think it's… I think we need it, to be honest, and eventually it would be a good thing to see, so I… Boom.
**Robb Kidd (he/him)** 11:17 There's also…
**Matt Wear** 11:18 seed.
**Robb Kidd (he/him)** 11:19 The, in the theme of adjusting behavior without restarts, we would, as that gets talked about more, we would need to start rewiring… instrumentat- at least instrumentation, if not also SDK initialization.
**Matt Wear** 11:38 As opposed to that.
Oh, yeah, there's a lot of cans of worms around.
**Robb Kidd (he/him)** 11:42 Yeah.
**Matt Wear** 11:42 all of that,
**Robb Kidd (he/him)** 11:43 Yeah.
Like, some of this is, like, should this span actually start, or be sampled, is… A thing that we could support with changes, but we'd have to make changes to, like.
Once you initialize an instrumentation, the instrumentation would know that, like, this configuration isn't frozen.
And would have to do more runtime lookups rather than Be very fast by… by storing the startup config and rely on that forever, which is performant, but… inflexible.
**Matt Wear** 12:21 Yes.
**Robb Kidd (he/him)** 12:21 Okay.
So… Interesting.
**Matt Wear** 12:24 So yeah, so that was the most interesting thing.
The other thing that was mildly interesting was Trask's issue. Add an SDK metric leader uptime signal. So basically, the, the situation is… people want to know if their metrics SDK is, like.
is alive, but you just haven't recorded anything in the app, so there… so there's nothing to send, you know, on… on a read, or if… If it has actually just silently died on you.
So, the…
**Robb Kidd (he/him)** 13:01 It's almost like a… the metric is like a heartbeat type of thing, like, I'm still alive.
**Matt Wear** 13:06 Exactly. So you would just kind of send, like, an up metric with each kind of, like, With each read, regardless of whether anything else reported, so you would always have, kind of, something there, more or less.
And again, this is something that has been talked about before, too.
It doesn't seem complicated, but I feel like… It was complicated enough that I got… struck down previously, but I think people are open to it.
**Kayla Reopelle (New Relic, Inc.)** 13:39 Yeah, that does seem helpful.
And possibly just, like, a… Every signal uptime metric would be interesting, too.
Okay, nice. I'll copy these…
**Robb Kidd (he/him)** 13:58 Looking at that, looking at that hotel SDK Metric Reader namespace for that gauge.
Would there be?
I guess this was… was the conversation pictured, would there be a gauge, an uptime for every instance of a metric reader, if there were more than… because I know that there's, like.
This maybe is a question of ignorance, since I'm not thoroughly familiar with metrics. Can you have more than one metric reader instance?
in a SDK instance?
I'm thinking, like, tracer provider, and if we had… this was sort of a follow-up to Kayla's suggestion of a signal uptime. If we… We have multiple tracers.
And it's possible to have multiple tracer providers.
**Kayla Reopelle (New Relic, Inc.)** 14:50 Yeah, I feel like the metric reader… M… Might be wrong, so please correct me if anyone else knows, is maybe more akin to, like, the… the span processor? Like, it's something that's kind of, like, batching up the metrics to prepare them for export.
**Robb Kidd (he/him)** 15:08 metric reader.
**Kayla Reopelle (New Relic, Inc.)** 15:09 Versus on me.
**Robb Kidd (he/him)** 15:09 You'd have multiple.
**Kayla Reopelle (New Relic, Inc.)** 15:10 Yeah, the meter…
**Robb Kidd (he/him)** 15:11 provider.
**Kayla Reopelle (New Relic, Inc.)** 15:12 Tracer, yep.
**Robb Kidd (he/him)** 15:13 This is the reader re… okay, yeah, yeah.
Okay.
**Kayla Reopelle (New Relic, Inc.)** 15:26 Yeah, those are… those are interesting ideas.
Alright, cool, we have some things on the agenda.
**Robb Kidd (he/him)** 15:37 And I went ahead and put your PR on that. On the core list.
I was out last week, so I'll review this week.
**Hannah** 15:44 Nice, thank you.
**Kayla Reopelle (New Relic, Inc.)** 15:46 Nice, so we already have two reviews, so that's exciting.
**Robb Kidd (he/him)** 15:50 My review's even needed. Nice.
**Kayla Reopelle (New Relic, Inc.)** 15:52 It would be. I think that would be helpful, especially since you worked on it with her.
I can also review the screen.
**Matt Wear** 16:01 Yeah, I will also try to get some eyes on that.
**Robb Kidd (he/him)** 16:06 Very exciting.
**Hannah** 16:07 Thanks, guys.
**Kayla Reopelle (New Relic, Inc.)** 16:08 And then it unblocks…
**Matt Wear** 16:14 this, yeah, this PR is failing, and, there's two reasons. One is just a simple, well, the first one, yeah, the one that you clicked is the harder one.
this… this one is partly simple Cove's problem, and partly, Jay Ruby's problem, and I think both of them got bumped in this PR.
And, ultimately, the fix ended up being that… 2517 PR, and… It's in the… I mean… there's a fix that we can do on our side. I think we're hitting an edge case that is exposing some issues in JRuby, which then exposes an issue in SimpleCov, but mainly we're defining this function inside of an it.
And… For some reason, JRuby adds that function to the singleton class, whereas CRUBY adds it to the, to the specs class.
And then I think SimpleCov tries to do, like, a… toss.gsub, and then by the singleton class, you get, like, a nil.
for the class name, and then you call GSub on nil.
But if you just pull that out of the, of the it, everything works.
So… So that's that one, and then the other one is just, like, a… It's actually a bad link on the README, But… Markdown lint got bumped, and for some reason, the newer MarkdownLint finds this, This missing link of this kind, whereas the other versions did not.
So, they're pretty straightforward, but… I think that would get that one green, at least.
**Kayla Reopelle (New Relic, Inc.)** 18:21 Sounds good. Yeah.
**Robb Kidd (he/him)** 18:23 Merge those two, and then update 2483.
**Matt Wear** 18:27 Yeah, that's kind of the idea.
**Robb Kidd (he/him)** 18:29 Coop.
**Kayla Reopelle (New Relic, Inc.)** 18:31 Sounds good.
Alright, anything else in CORE before we move on?
**Matt Wear** 18:46 I'm just saying that I just need to get caught up. I got very busy with stuff at… outside of hotel at work, but I think that has.
**Kayla Reopelle (New Relic, Inc.)** 18:54 Yeah.
**Matt Wear** 18:55 Calmed down, and… Yeah, I'm really interested in getting Xuan's metrics, PRs.
across the line, they've been up there a little while, some of them went stale, and I had to remove the stale label, so… I feel bad that… that they better out long enough to get stale, so…
**Kayla Reopelle (New Relic, Inc.)** 19:16 I'm… Ditto to all of that.
Okay, on contrib… We've had some new community members open pull requests, kind of related to the things that we opened for ContribFest, which is kind of exciting. There's a lot of dependencies that need to be updated. We have some new metrics PRs and documentations PRs.
I've… yeah.
like Matt said, been pulled away with other projects, but I think I should have more time to work on all of this this week.
Is there anything anyone's aware of that is urgent? I know, James posted about some CI failures and a blocking PR there.
I'm trying to remember which one it is right now.
**Robb Kidd (he/him)** 20:14 2537.
**Kayla Reopelle (New Relic, Inc.)** 20:18 Yeah.
Which… It seems… like, that should work. I know it's a pretty difficult thing to chase, having no… CI breaks for… Any kind of minor dependency bump, that's something we've struggled with for a while.
**Robb Kidd (he/him)** 20:40 The question that I have is whether, and this is my, inexperience with Renovate, is… that… This becomes dependent on the… By… by using equals instead of the pessimistic We're dependent on the point releases listed in the array above the appraise block, and I don't know if Renovate… now we would need our dependency updater, Renovate, to go and update those version numbers.
to get To test new ver- new patch releases.
**Kayla Reopelle (New Relic, Inc.)** 21:15 Yeah, I believe that's what it does.
Don't… maybe it's in the update test dependencies… That would be at the minor level.
**Robb Kidd (he/him)** 21:32 Oh, yeah, alright.
**Kayla Reopelle (New Relic, Inc.)** 21:34 So it does it at the minor level, for sure. I don't remember if there's also a renovate for the patch level.
**Robb Kidd (he/him)** 21:43 I think that's my only comment. By going to an equal, we are not… Finding out… we won't find out when new patches release and there's a problem.
**Kayla Reopelle (New Relic, Inc.)** 21:54 Yeah.
**Robb Kidd (he/him)** 21:55 Which is what the pessimists… buying us today, but… But what we get with that purchase is a CI that occasionally goes red, and… Then we have to deal with it.
**Kayla Reopelle (New Relic, Inc.)** 22:08 the other thing, which I guess… Depending on how Renovate is set up right now, may or may not be an issue, but it does just mean committing to more renovate PRs and needing to review those and merge those in, rather than Responding to the occasional CI failure.
**Robb Kidd (he/him)** 22:27 Yeah.
It means more tedious routine work that's probably easy, because they'll probably be green, but…
**Kayla Reopelle (New Relic, Inc.)** 22:36 Mmm…
**Robb Kidd (he/him)** 22:36 It then means that we don't have to do a fire drill whenever.
CI brakes, because we ride the lightning.
**Kayla Reopelle (New Relic, Inc.)** 22:44 Yeah.
**Robb Kidd (he/him)** 22:45 Probably… probably where that…
**Kayla Reopelle (New Relic, Inc.)** 22:51 Nice.
Yeah, I'm… Time to keep experimenting with this and seeing how this works.
**Robb Kidd (he/him)** 23:00 I might, a comment following up on this PR, or in the thread with, James about, we'd need to ensure that Renovate's configured to bump patches, or… Basically, the tiniest of…
**Kayla Reopelle (New Relic, Inc.)** 23:15 Right.
**Robb Kidd (he/him)** 23:17 versions.
**Kayla Reopelle (New Relic, Inc.)** 23:18 teeny tiny, I can't see… oh, Renovates and GitHub, maybe?
**Robb Kidd (he/him)** 23:23 Yep.
I find these hard to read.
**Kayla Reopelle (New Relic, Inc.)** 23:28 Me too.
Infront miner… Test dependencies, miners, so I think we only have… Test dependencies at Minor right now.
I don't think we have them at patch.
But yeah, James would probably know best. So yeah, I think that would be a good comment. I'll hold off on approving until you do that, and we can get a look at it.
That's the only one on Contrib that I think has been brought up specifically.
Anything else there?
Great, and then, auto-instrumentation. Anything here we want to discuss today?
Oh, I see this new one. Take a look at that.
**Xuan Cao** 24:46 Yeah, so, that Zimor, Zimor, disabled the cache, which makes all the risk fail, Yeah, so basically just install everything. I hope… hopefully it works, but I'm not sure if it can work or not.
**Kayla Reopelle (New Relic, Inc.)** 25:06 Okay, nice. Sounds good.
All right, well, anything else that we want to talk about today? I think I could use the time for reviewing PRs for sure, but I want to make sure if there's anything to talk about that we do cover that, too.
All right, we'll take the silence as we're good. Thanks everyone for coming today.
Thanks for being…
**Robb Kidd (he/him)** 25:41 in here.
**Kayla Reopelle (New Relic, Inc.)** 25:46 Alright, talk to you guys later.
**Robb Kidd (he/him)** 25:48 Alright.
