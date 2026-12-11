SIG: Go SIG
Date: 2026-12-10
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Tyler Yahn (Splunk)** 01:19 Hey, Puneet.
**Puneet Singh** 01:22 Hang.
Am I eligible?
**Tyler Yahn (Splunk)** 01:26 Yeah, yeah. Hey, how's it going?
**Puneet Singh** 01:30 Not bad, actually.
**Tyler Yahn (Splunk)** 01:38 Yeah, how's the vacation looking for the end of the year? Got any plans?
**Puneet Singh** 01:43 A bit changed, actually. I might be… I mean, definitely a bit more busy, but… But, yeah.
might be available until last week of December, actually. So, yeah, a bit of change in plans.
**Tyler Yahn (Splunk)** 02:01 Nice.
Yeah, I'm out next week, so I'm not… I'm a…
**Puneet Singh** 02:06 It's the right thing to do.
**Tyler Yahn (Splunk)** 02:10 Right? Yeah.
**Robert Pająk (Splunk Inc.)** 02:12 Hello.
**Tyler Yahn (Splunk)** 02:13 Hey!
**Robert Pająk (Splunk Inc.)** 02:16 what's the right thing to do? Break?
Time off, or something else?
**Puneet Singh** 02:20 Yes.
**Tyler Yahn (Splunk)** 02:21 Yeah, exactly.
**Puneet Singh** 02:21 Casey.
**Tyler Yahn (Splunk)** 02:33 Cool, I'm looking at the schedule, or the agenda.
It's not really… Robert has one thing we want to talk about, so we can jump in here.
Excuse me.
Start sharing my, screen here in just a second.
**Puneet Singh** 02:49 No, so Tony.
**Robert Pająk (Splunk Inc.)** 02:51 This is also a topic, Tyler, that I think you can drive, you're even more familiar with than me. I was also discussing with Mike on Slack on this one.
Both, yeah.
**Tyler Yahn (Splunk)** 03:05 I'm… Sorry, I don't know what you're talking about.
**Robert Pająk (Splunk Inc.)** 03:07 sharing.
**Tyler Yahn (Splunk)** 03:24 Hmm. Oh, this issue.
**Robert Pająk (Splunk Inc.)** 03:26 Yep.
I thought that mention here, that it sends more eyes, maybe, Taylor, I don't know, maybe you have some thoughts that maybe you want to discuss here.
**Tyler Yahn (Splunk)** 03:38 No, all my thoughts are literally in this issue.
**Robert Pająk (Splunk Inc.)** 03:41 Okay.
**Tyler Yahn (Splunk)** 03:44 Yep.
Shared it yesterday at the OB SIG as well, so yeah, just waiting on feedback.
**Robert Pająk (Splunk Inc.)** 03:50 Awesome.
Awesome.
**Puneet Singh** 03:54 So, it's… it's going for option one, which is mudging with Core module, is it?
**Tyler Yahn (Splunk)** 04:03 Should I say that one more time?
**Puneet Singh** 04:07 Is it, like, settling on the option one, which is… merging of Auto SDK within the core module.
**Tyler Yahn (Splunk)** 04:17 That's where we're at currently, is that, like, it's just a package in the top level. This isn't… it's not resolved. There's people that have expressed their desire to go in one way. I've got opinions as well, but it's more asking, like.
For your opinion, if you want to keep it where it is. Then… like, if you have no opinion, that's also fine, but if you want to keep it where it is, like, then you can… yeah, option one would be to keep it where it is. There's a bunch of other options here, though, on, like, where to store this package, or keep it as a module.
Yeah, and it just goes through all of those things. So, if you have opinions about where this should live.
Or suggestions that aren't included here.
I think it's just looking for… For a review.
**Robert Pająk (Splunk Inc.)** 05:10 Thank you.
**Puneet Singh** 05:11 gutted.
Sorry, Brahan, go ahead. I'm just, stating why I won't be able to contribute.
**Robert Pająk (Splunk Inc.)** 05:19 My thought, like, was option one, but at the same time, unexporting everything.
which, you know, disables having this kind of explicit Auto SDK.
I discussed with Mike, and he says that some people are using this, but… and he were also checking the usages, but these were looking like some pet projects, etc, and he thought that it's… it's not really… a lot helping, you know, comparing to just enabling OB doesn't, in his opinion, give him a lot of advantages.
And I think if we just go with option 1 and not export anything, then it's easier in future to go to any other option, you know, and exporting and reviving the repo or whatever, or even reviving the original module, that was my thought. I'm not sure if I expressed it well or not.
I thought that it may be the safest option. You know, let's go with one, but without exporting, with, you know, unexporting the stuff.
**Tyler Yahn (Splunk)** 06:27 How do you use it, then.
**Robert Pająk (Splunk Inc.)** 06:30 like, so, you do not really use the Auto SDK, is it just about keeping the features?
Because if I remember correctly, maybe I remember it wrong, I think the Auto SDK was also used in the OB when it was not explicitly enabled.
I think there were some hooks to OB, that it was, you know, it was still referencing the Auto SDK, the, you know, our code repository. I think it was… I may be right now wrong, but I think there were some scenarios.
**Tyler Yahn (Splunk)** 07:03 No, Obi doesn't… Who doesn't use this at all. Auto Instrumentation never used it either. It instrumented it.
It's…
**Robert Pająk (Splunk Inc.)** 07:09 Yes.
**Tyler Yahn (Splunk)** 07:10 It's our API.
**Robert Pająk (Splunk Inc.)** 07:11 No, no, I'm literally odd.
AutelGo, I think, was using it. For some reason, it was referencing it, right?
**Tyler Yahn (Splunk)** 07:18 Yeah.
So how do you… how does OTELGO use it?
**Robert Pająk (Splunk Inc.)** 07:24 Yeah, I do not… yeah, I'll need to double-check it again, and read it again.
**Tyler Yahn (Splunk)** 07:29 Yeah, I mean, that's… It's… that's what uses it. It's… It's the API is backed by this.
And then it's instrumental.
via…
**Robert Pająk (Splunk Inc.)** 07:40 Totally.
So if the… yeah, so if the AP is backed by it, It can be internal, right?
That's…
**Tyler Yahn (Splunk)** 07:51 Yeah, I mean, yeah, it absolutely can.
like… Yeah, we can instrument something that's internal. That's also an option.
Anybody who was using the old.
**Robert Pająk (Splunk Inc.)** 08:03 Yes.
**Tyler Yahn (Splunk)** 08:04 they… Like, can't anymore.
**Robert Pająk (Splunk Inc.)** 08:09 Correct.
**Tyler Yahn (Splunk)** 08:11 Yeah.
So are you gonna post that as a suggestion in the issue, Robert?
**Robert Pająk (Splunk Inc.)** 08:22 I think that's what I did in my latest, my, latest command.
Maybe I should… maybe I should just rephrase it as a separate option, like a variant of option 1?
**Tyler Yahn (Splunk)** 08:39 I don't know if it's a variant of option 1. I think you're literally saying move it to internal.
Yeah.
**Robert Pająk (Splunk Inc.)** 08:44 Yeah, you're right. So I maybe rephrased it as a separate option to.
**Tyler Yahn (Splunk)** 08:48 Yeah.
**Robert Pająk (Splunk Inc.)** 08:49 Yeah. I will do it.
**Tyler Yahn (Splunk)** 08:50 Okay, yeah, that makes sense.
I mean, I'm not… What were the… what were the packages that were actually using this?
**Robert Pająk (Splunk Inc.)** 09:05 I think the only package will be the… I don't know of, or the default one.
I'm not really sure. I would need to probably… I will just probably need to double-check.
I know, I think… Yeah, I think, there was this switch to false, right? This boolean, which is instrumented by Obi.
There was a Boolean, and I think when you set it to true, this is when the API changes the tracer provider, if I'm not mistaken, to use the Auto SDK.
But I'm right now talking from my memory.
**Tyler Yahn (Splunk)** 09:49 Yeah, that's what I'm saying, as well. That is what is what happens, yeah. But it needs to use it, so it needs to use the auto SDK as a thing.
**Robert Pająk (Splunk Inc.)** 09:57 Yes, yes, so I'll just move it somewhere internal.
Internal API.
Yes.
**Tyler Yahn (Splunk)** 10:14 Is this, like, a real thing, or is it just private?
**Robert Pająk (Splunk Inc.)** 10:18 updates as well.
It seems to be private or removed, one or the other.
Algo de la Braza.
**Tyler Yahn (Splunk)** 10:29 Okay.
**Robert Pająk (Splunk Inc.)** 10:41 I think in my… if… I think if you go to the… to my… to my comment…
**Tyler Yahn (Splunk)** 10:45 That's also another good point, is I can't ins… Yeah, I actually need it to make offsets.
I guess. I didn't think of that.
Yeah… huh.
**Robert Pająk (Splunk Inc.)** 11:02 I think I was checking this, and I was, at least Codex told me that it's also… that Offsets could also do it for internal stuff, it doesn't have to be public.
**Tyler Yahn (Splunk)** 11:15 No.
I don't…
**Robert Pająk (Splunk Inc.)** 11:17 Nope.
It's gonna be users rescue.
**Tyler Yahn (Splunk)** 11:21 Well, I don't… I don't… no, I don't trust them, but I'm telling you that no, like, not, like… I'm telling you that, like, how does… this is… this is the program that literally needs to run. Like, see main here? And it needs to exercise code paths that we're going to instrument, or we're going to get offsets from.
And if those cops aren't exercised, then they literally don't show up in the binary, so I can't get the offsets.
So… if there's a way I can run, like, the… the… like, the Go APIs?
There's a way I can run the Go APIs and, like, have it run the auto SDK, then yeah, but I would need to… switch that private variable to be true, and I can't do that.
**Robert Pająk (Splunk Inc.)** 12:10 Goldsmith.
**Tyler Yahn (Splunk)** 12:11 So, no, like, I need something public here.
to actually…
**Robert Pająk (Splunk Inc.)** 12:16 instrument.
**Tyler Yahn (Splunk)** 12:20 Yeah.
I mean, unless…
**Robert Pająk (Splunk Inc.)** 12:31 We instrumented with Obi and then make obsessions, I didn't shirts.
Bye-bye.
**Tyler Yahn (Splunk)** 12:38 There are… there is, like… There is ways… I think… that you can set that variable, or that… is it…
**Robert Pająk (Splunk Inc.)** 12:54 Zoom.
**Tyler Yahn (Splunk)** 12:55 No, like, with the compiler?
At compile time, but I think it still needs to be public, actually. I don't think you can do that with private things.
Yeah, I don't… I don't know. I mean, I… that's the other thing, is, like, maybe there is a way, like… I mean, I'm… We're gonna see too much to know that, like, there's ways that you can, like.
set flags pre-compiling, right? And, like, we could do it that way, but, like, I don't know how to do it in Go.
Yeah, I don't know if that would work.
I think Robert jumped off.
And buffers.
**Robert Pająk (Splunk Inc.)** 13:42 Oh, this isn't.
**Tyler Yahn (Splunk)** 13:48 Yeah, I mean, I guess… I guess, yeah, maybe there is a… I think to check there to see if, like, you can run that… piece of code that I just showed you for the inspection.
And… and have it exercise that auto SDK from an internal.
Because if you could do that, then yeah, then we could just put it internal. But,
**Robert Pająk (Splunk Inc.)** 14:08 We need to verify it.
And not to have a theory, just exercise.
I see.
**Tyler Yahn (Splunk)** 14:14 Yeah, I really don't think that's possible, but… But yeah, if it is, then I'm up for it.
Yeah, okay.
But yeah, anything else you wanted to talk about with that issue, Robert?
**Robert Pająk (Splunk Inc.)** 14:31 No.
**Tyler Yahn (Splunk)** 14:38 Okay, cool. Next up, Puneet, you wanted to talk about conflicting experimental meter types?
**Puneet Singh** 14:44 Yeah, this is just for bookkeeping. Previously I had written a gate… To reject to experimental… Options only on meter.
But, by the time we have… as we have added experimental features over meter, we have also added tests, which… Try to combine two experimental features, and it's kind of a signal that There's a bit of code in the test which tries to support at least some integration of two experimental features, and there has been no complaint from the user, so I was thinking this may not be needed, and I thought it would be okay to close it rather than apply it. Does that make sense?
**Tyler Yahn (Splunk)** 15:29 Yeah. I mean, that… Yeah, I think you're thinking about it the right way. Like, if there's no… if there's no complaints from a user, then… Don't waste your time, I think is the right approach. Yeah. Yeah. Yeah.
**Puneet Singh** 15:42 Alright.
Yeah, I think the… yeah, the other option… the other item is the… Related to… can you open the other issue?
**Tyler Yahn (Splunk)** 15:55 Sorry, this one? Yeah.
Kindness.
**Puneet Singh** 16:01 Yeah, so this has been pending for some time. I mean, not the issue, but the issue itself as a follow-up work of the previous Well done.
So this is about… Providing a new interface for only client handler, not the server handler. So that, there are these two specific, requests from… I think… Someone filed these two issues, but it is about… Keeping server, host, and port.
From what the user provides, rather than collecting them from the… gRPC response, and it aligns more with the specification, but it is optional, not a, like, must have.
But yeah, that's the, The… the change needs an interceptor, a very lightweight interceptor, which just seats the context with these values.
But… The overall idea is, while we, evaluate and merge this.
The existing interface doesn't need to be put under duplication until we are sufficiently confident that the Our new interface is good and is underused, and people have no complaints, so it will be evaluated next year, which… I think should be okay, but any opinions on that?
**Tyler Yahn (Splunk)** 17:34 Yeah, I was thinking about this, For a little while. I'm not exactly sure about the right approach here.
I think… I think this is good, I'm just not 100% on it yet. I think, looks like David also commented on it.
Yeah, I…
**Puneet Singh** 17:55 I mean, I'm not in rush to get this merged, I mean… I mean, you can… or everyone can take their time, come back in the new year and see, you know, evaluate this.
Whether it's… it's good enough or ready to be… to be, you know, go forward or not.
**Tyler Yahn (Splunk)** 18:12 I think… I think it's worth going forward on it, yeah.
I, I just… I hate writing new API.
But I think this is a good point that you're making, and, like, I think this is justified, is what I'm saying. And so, like, I think it's right. I just don't know if it's, like, if there's a better way to do it, but I don't think there is that, honestly. Like I said, I was thinking about it for a little while, but I don't… Seeing interceptors come back is a little frustrating, but it is just what it is, you know.
I'm not… like, this is what I'm saying, like, I don't think there's actually a better way to do this This is where this originally came from, was why we were having these interceptors, so… Yeah, did you look at performance, when you started adding these in?
**Puneet Singh** 19:03 No, but… but I can check that, I can run the benchmarks and see how much the difference is. That is certainly I haven't done. But I'm not sure, you know.
I mean, I'm not adding a very… heavy kind of competition in interceptors, which has…
**Tyler Yahn (Splunk)** 19:21 Yeah, interceptors themselves… this is why we've moved to Stas Handlers, just because, like, they're pretty heavy, they get run every single time.
I say it, though, because I'm, like, I'm not exactly sure that… If the answer is, like.
I don't know, they're twice as slow, like, are we gonna not do this? I'm not 100% sure that's even gonna happen.
Because I don't know how to do this other way.
**Puneet Singh** 19:45 Cub.
**Tyler Yahn (Splunk)** 19:46 Is the problem.
Yeah.
**Puneet Singh** 19:48 But it's a good point, you know, at least worth having a look at it, rather than, you know, going… I mean, it's a good counterpoint of whether to go ahead with this or not, actually, so… Yeah, I mean, yeah, I would be happy to follow up on that, just to see where numbers stand, actually.
**Tyler Yahn (Splunk)** 20:07 Yeah, I mean, yeah, alright, sure, it shouldn't take too much to get numbers. Yeah, that sounds like a good idea. Let's get some numbers, I'll think about it.
I'll probably get back to you by the, beginning of next year.
Yeah, but if other folks are… are interested and want to merge it, like, don't… don't block on me.
Yeah.
Yeah, cool, thanks for putting that up, though, that's definitely… that's a good one. It's definitely one that I think we're seeing a lot more… Those attributes have been a topic of discussion recently in, like, 3 different SIGs, so… Yeah, cool thing. Okay, cool.
Alright, that's the end of the written agenda. Any other topics folks had they wanted to talk about?
**Robert Pająk (Splunk Inc.)** 20:58 Anyone has proposed talks for KubeCon?
There are already some, accept… there are already some, like.
There are already results, those were approved, declined, or waitlisted, at least for the main one. I'm not sure if the co-located have been presented yet.
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 21:26 Bryan, I'm not sure if you're talking.
**Tyler Yahn (Splunk)** 21:29 Did you say something?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 21:31 Oh, just that I got a talk accepted at KubeCon, but not about OpenTelemetry.
**Tyler Yahn (Splunk)** 21:36 Oh, nice.
**Robert Pająk (Splunk Inc.)** 21:37 Okay.
**Tyler Yahn (Splunk)** 21:38 gonna be at Barcelona.
**Robert Pająk (Splunk Inc.)** 21:39 I got accepted.
Yeah, me too.
**Tyler Yahn (Splunk)** 21:43 Nice.
**Puneet Singh** 21:45 What's the topic?
**Robert Pająk (Splunk Inc.)** 21:49 Mmm, what?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 21:50 Cool.
**Robert Pająk (Splunk Inc.)** 21:52 Go on, Bryan, you're first.
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 21:54 Oh, mine, it's basically… if you try… if you hit S3, and you think all your connections are gonna go to, like, 100 different hosts.
Then you're in for a surprise.
Because they're actually going to go to one post.
And I believe I can fill 25 minutes, or whatever it is, with the mystery of… Exactly why this is.
But interestingly, JRPC works around all this shit.
But, you know, it's… this… it goes wrong if you use HTTP.
**Puneet Singh** 22:33 On-term customer, yeah.
What…
**Robert Pająk (Splunk Inc.)** 22:40 Mine is just about adding complex attributes to open telemetry, semispaces, gotchas, and things like that.
when to use them, when to avoid them, why they are added, why they are on all signals, etc. So, yeah, probably it will be covered by some AI examples, but yeah.
We will see.
Right now, we have mostly a description, like, an idea.
And then we figured out.
What will be the exact outcome?
**Puneet Singh** 23:16 Yeah, I mean, it could develop into a proper guidance, actually, so… I'm sure it will come out, you know, once it is, like, fully ready for the presentation.
Cool.
**Tyler Yahn (Splunk)** 23:34 Cool.
Awesome. Well, I think we could probably end the meeting early here, if there's no other topics folks wanted to talk about.
Awesome. Well, I will see you all in the new year, and, yeah, look forward to… look forward to all the new stuff.
Alright, until then.
