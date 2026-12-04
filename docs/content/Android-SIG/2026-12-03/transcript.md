SIG: Android SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Vishwan aranha 00:02:38 Hey, David.
Hey, guys.
Jason Plumb (Splunk Inc.) 00:03:14 Hello? Yeah, sorry, the time got away from me a little bit here.
Vishwan aranha 00:03:21 It's all good, like, it's just 2 minutes over, so…
Jason Plumb (Splunk Inc.) 00:03:25 I mean, I still don't like it.
Vishwan aranha 00:03:32 Time is flying, because it's the holidays, I guess. Before I knew it, it was already 11.
Jason Plumb (Splunk Inc.) 00:03:38 I can't believe it's December already, it's crazy.
Right.
Vishwan aranha 00:03:45 Didn't.
I wonder if there was a meeting last week, or it was canceled? Seems like it was canceled.
Jason Plumb (Splunk Inc.) 00:03:54 Yeah, I think… I… you know, I think there was an opportunity to meet for… because there's a lot of folks not in the US, but, like.
That's fine.
Ben Joseph 00:04:05 I think somebody canceled the meeting.
I think Trask canceled the invite.
Jason Plumb (Splunk Inc.) 00:04:12 So, to that point, let's see… There is… likely to be a shutdown these last two weeks for OpenTelemetry, which means that we will meet next week, we'll meet the following week, and then we will probably not meet these two weeks.
Vishwan aranha 00:04:38 That's perfect, I'll be out. I think we're.
Ben Joseph 00:04:41 We will…
Vishwan aranha 00:04:42 Cool.
Jason Plumb (Splunk Inc.) 00:04:43 Yeah. I think there's a lot of that going around, so just as a heads up to everyone.
Ben Joseph 00:04:48 hype.
Jason Plumb (Splunk Inc.) 00:04:49 Yeah, it seems like these… these 24th and the 31st will probably cancel.
And then we'll be back at it on the 7th.
Ben Joseph 00:04:59 Perfect.
Jason Plumb (Splunk Inc.) 00:05:00 Cool.
Alright, well, that's probably sufficient time. It's funny, I had just put this… So I had just put this into the thing, and then I saw his message in Slack, which was like, I'm on PTO, so we're not gonna talk about this, at least not in the depth that I hoped that he could present it, but he has a nice stack of PRs set up.
to generate metadata for instrumentation, and they're fairly beefy, you know, this is one of four, and it's already, you know, 600 lines, and I wasn't… Like, the more I look at these, the clearer picture I'm getting, but it'd be nice, I think, to have him maybe walk us through it.
there's tooling, that will… do semantic conventions, but also he's got a test harness, like, if I can find that one, let's see.
Yeah, there's a test harness that will capture telemetry and then be able to generate metadata.
in, I think, a YAML format that then describes what telemetry has generated. The end goal of all of this is to be able to… I think he's been stewing on this for, like, a few months, but it's awesome. So, the idea is to be able to generate these docs, right? Because right now, these are all manually handcrafted by us, and it's easy for these to fall out of sync with the actual code, and to be incorrect, so… Having some… and we don't have any real, kind of, metadata format for telemetry yet.
And I think that stack is what's adding those. So maybe next time, when he's back, we can get a walkthrough.
But, yeah, it's funny, I put that in there, and I was like, oh, he's on PTO, we'll do it some other time.
But feel free to get ahead on reviewing those, like, this shouldn't hold reviews up, I just… I thought it would help reviewers to get a walkthrough.
Hanson Ho 00:06:58 I wonder if we can…
Jason Plumb (Splunk Inc.) 00:06:59 Go ahead, Hanson.
Hanson Ho 00:07:00 I wonder if we can leverage Weaver. I took a look at the review briefly, or the PR briefly. I wonder if we can leverage Weaver for some of this stuff, which I think he's… there's a lot of hand-rolling there, but I'll comment on the… on the review.
Jason Plumb (Splunk Inc.) 00:07:14 Cool, yeah, I'm sure that if there's, yeah, if there's opportunity to do that, we should definitely give it some consideration.
Cool, and I forget, was it Vishwan? I forget who was asking about Hotel Unplugged.
Ben Joseph 00:07:29 That was me.
Jason Plumb (Splunk Inc.) 00:07:30 That was you? Okay.
Are you going?
Ben Joseph 00:07:35 I… I just wanted to see if anybody from the mobile space is coming.
Firstly, before I…
Jason Plumb (Splunk Inc.) 00:07:42 Is it in the Czech Republic? Where is it again? Is it Belgium?
Ben Joseph 00:07:45 In essence.
Jason Plumb (Splunk Inc.) 00:07:46 Yeah, okay.
Ben Joseph 00:07:46 Yeah.
Hanson Ho 00:07:48 I'm… thinking about it, because I might be able to cram a couple things in there, but there's a new process here about who can attend what and all that stuff, so I'm gonna have to figure it out. I wouldn't fly all the way to Belgium for a day, but if I'm already kind of over in that area of the world, maybe I can just hop over and do that, because it sounded interesting. It's just… A lot of travel for a day.
Ben Joseph 00:08:15 Yeah, yeah. I… we have an off-site there the previous week, so that's why.
Jason Plumb (Splunk Inc.) 00:08:23 Yeah, that's great.
Ben Joseph 00:08:27 I think that's the older one, sorry.
Jason Plumb (Splunk Inc.) 00:08:30 Oh, yeah.
Ben Joseph 00:08:31 So it's a 27. I think that was the second link in the Google search result.
Jason Plumb (Splunk Inc.) 00:08:36 Do you think that this'll work?
Like, guessing anywhere else is never a problem.
Hanson Ho 00:08:40 I'm gonna say no.
Ben Joseph 00:08:42 No.
Jason Plumb (Splunk Inc.) 00:08:44 Okay, so is this one.
Ben Joseph 00:08:45 Yeah.
Jason Plumb (Splunk Inc.) 00:08:47 Thanks for the correction.
Hanson Ho 00:08:50 27, jeez.
Jason Plumb (Splunk Inc.) 00:08:53 I know.
Yeah, and then, so it's also challenging, because in… I think KubeCon is in March.
And so, that would be a fair amount of back and forth for those of us on the West Coast of the U.S.
Hanson Ho 00:09:11 Can you scroll back up to that logo? I don't know if anybody got that joke, other than maybe, Jason and me.
Jason Plumb (Splunk Inc.) 00:09:19 Which joke?
Hanson Ho 00:09:21 It looks like the MTV,
Jason Plumb (Splunk Inc.) 00:09:22 Oh yeah, this one's Yeah, let's see.
I think I have.
Hanson Ho 00:09:28 I'm so old.
Jason Plumb (Splunk Inc.) 00:09:31 it's somewhere.
Hanson Ho 00:09:32 the… Oh, is that… is that… The new iteration of the… the… the merch? The… The swag logo?
Is that what you're bringing?
Jason Plumb (Splunk Inc.) 00:09:45 I have this… I have this, wait, I can't see myself, hold on. Okay, here.
Yeah.
Hanson Ho 00:09:52 Okay.
Jason Plumb (Splunk Inc.) 00:09:53 It's blurry. There we go.
Hanson Ho 00:09:56 Nice.
Jason Plumb (Splunk Inc.) 00:09:57 That was the f- so I think this was the second one… Where they gave these out, not the first one, but I don't… I don't remember.
Okay, there we go.
Ben Joseph 00:10:09 Nice.
So, I'm just curious, like, what, where does, like, like, specifically for hotel, and mobile, like, what are the best conferences, or, like, where do we have most attendance? I know, like, a lot of these like, generally, Autel is more about, like, application, or… All that stuff, like, not, not strictly mobile or client-side, that's where the focus is, but, like, any, any, anything that focuses on mobile or client?
Or, like, have a good representation, at least.
Hanson Ho 00:10:47 I would say observability Day, for… and the two coupons are your best bet. There sometimes is something in May, I don't know if they're gonna do it this year, but it's… it's like… observability, day, or… I don't know what it's called, but it's, like, another one-day event, where… where OTEL has a… or rather… well, yeah, OTEL has a… has a… Has a set schedule and presentations and stuff.
Mobile representation and client representation in general is generally pretty sparse. Usually, for mobile, if I don't speak, there's no mobile session. Jason might mention some stuff about it, or, or, you know, there's a couple web sessions. But it's, it's, it, you know, it's niche, but I think If you submit proposals, like, I've been on the committee most of the time to select, I always Rate those higher, or, you know, So, I would encourage you to, to present, because, it is an area that lacks exposure. People didn't… don't know that.
hey, use OTEM clients. Yeah, guess what? In places where things are chaotic, and you don't know what the fuck is happening, it's good to have telemetry. So it's… and people are beginning to kind of take notice. But, I would say… I've never been to… I've never been to this, so I don't know how, hotel or mobile it… it is, but I would… I would suspect it's gonna be like all the other ones. The closest you'll get is observability Day, at KubeCon. Not the actual KubeCon itself.
Ben Joseph 00:12:29 That's true.
Hanson Ho 00:12:29 early day.
Ben Joseph 00:12:31 Okay.
Jason Plumb (Splunk Inc.) 00:12:33 Yeah, I will say… I will say even within OTEL, I think the client-side telemetry is often… In the backseat, pretty uncool, pretty uncool and irrelevant to most of what the project is concerned with, but we're holding on.
Yeah, I think Hanson makes a good point. Like, I… I spoke about Android, you know, what was it, last month, at Salt Lake City, and it was on the main track, it wasn't Observability Day for some reason.
Hanson Ho 00:13:02 Oh, wow, nice!
Jason Plumb (Splunk Inc.) 00:13:03 selected for KubeCon, it was very poorly attended. I will say that KubeCon in general was poorly attended, but my talk was also poorly attended. And I can explain to you all the reasons maybe why, there's some guesswork and speculation there, but, Yeah, it's an Android talk at a conference about Kubernetes, you know, it's like…
Ben Joseph 00:13:24 Yeah. Yeah.
Jason Plumb (Splunk Inc.) 00:13:25 Well, there's the first reason. The second reason is… this industry is just firing everyone, so there's no one to show up, right?
That's a big part of it, and then it was in, like, this back room at, like, 4PM, so…
Hanson Ho 00:13:38 God.
Jason Plumb (Splunk Inc.) 00:13:38 Like, you had to walk a long ways to get there, it wasn't… you didn't just, like, oh yeah, this talk, this near me seems cool. It wasn't… you could never do that. It was, like, in the neighboring hotel.
So…
Ben Joseph 00:13:48 Hold on.
Jason Plumb (Splunk Inc.) 00:13:49 Whatever. You can watch it. I don't know if it's published yet.
Hanson Ho 00:13:53 I would say Observability Day is much tighter, so, all the presentations I've given are fairly well attended, especially the one in London. It's pretty full.
And I got really good questions, in the one I did, last time in, I think, Atlanta, I talked about the life of, life of Molly, mobile observability. It's a span, like, how SPAN's life is different when it's outside the data center. It got some chuckles, it got some good feedback, But that wasn't packed, but the people who were there were interested. That's actually available, posted somewhere for watching. You know, I think it's worth it. It's one of those things where you don't get a lot of people who know it, but there are people who really want to talk about it. It might be 5-10%, but they really want to talk about it, they really want to talk about it. So, it's cool. If… if you can get the budget, or you can get the approval to submit a proposal, well, this is too late for Barcelona, but, next year, New Orleans, I think you said, Jason?
Jason Plumb (Splunk Inc.) 00:14:57 Yeah, if in the US it'll be New Orleans, yeah.
Hanson Ho 00:14:59 That might be a… that might be a good one to put in the calendar. New Orleans, well, yeah.
Jason Plumb (Splunk Inc.) 00:15:04 And Ben, if you make it to Unplugged, I mean, it is an unconference, so you can definitely feel empowered to, like, bootstrap a session, or try and gather up any, you know, people who work in the client space. Ted is a good ally there, and Ted is helping, I think, organize unplugged. So, yeah, he'll be a good person to network with, and maybe… Do you have some ideas as well.
Ben Joseph 00:15:30 Yeah, I think Martin is also gonna be there from…
Jason Plumb (Splunk Inc.) 00:15:33 Cool.
Ben Joseph 00:15:33 But…
Jason Plumb (Splunk Inc.) 00:15:34 Oh yeah, nice. So yeah, you two should definitely form… an alliance and see what kind of, interest you can stir up. I think that'd be awesome.
Ben Joseph 00:15:44 We'll try that, yep.
Jason Plumb (Splunk Inc.) 00:15:47 Yeah, good.
Unplugged is awesome because it feels super organic, like, it feels like… It feels like hackers getting together and talking about something they really enjoy, and that aspect of it is really appealing to me.
It doesn't have some of the corporate feel that… I mean, it's Fossum, of course, right? But, like, it doesn't have some of the corporate, vibes that something like KubeCon kind of has.
Hanson Ho 00:16:13 the best part about those conferences are actually not the presentations, they're actually fairly secondary. It's meeting all the people who we've seen on pull requests and on Slack, and, you know, talking to them about certain things that come back up a year later, kind of thing. You know, we talked about entities a couple years ago, and… Federated semantic conventions, like, over a year ago, and seeds were planted, discussions were had.
it's really hard to justify saying, hey, I want to go and have hallway conversations, fly to another country. But really, that's where the value is, so to get there, you probably have to do something like, oh, I'm going to do a presentation, or help with the booth, or something like that, but the network aspect of it is really nice.
Ben Joseph 00:16:58 Absolutely. Yeah, that was my focus, too. That's why I was, like, seeing if any of you guys are showing up.
Yeah.
Hanson Ho 00:17:07 Thinking about it.
Jason Plumb (Splunk Inc.) 00:17:08 Probably not the cards for me this time.
Ben Joseph 00:17:10 Alright.
Fuck.
Jason Plumb (Splunk Inc.) 00:17:19 Okay, let's move on to the next topic, which is talking about the next release. I don't know who put this in here.
Vishwan aranha 00:17:26 I put this in here, I just wanted to know, like, if there's gonna be a next release soon.
Jason Plumb (Splunk Inc.) 00:17:33 Okay, so we did a 190 two weeks ago, and it looks like that is based on the same… the current upstream release, for instrumentation, which is kind of our main thing that we depend on, because it's the top of the dependency tree.
Normally, we would release, you know, in another 2 weeks, so it'd be about a monthly cadence, but we definitely have been following the releases of upstream Java instrumentation, which is on the cusp, by the way, of a 3.0 release.
So, that was go… that was going to happen in July, it's been obviously pushed back, but I think it's… I think we'll get it as a Christmas present.
It's… it's very close, so… I don't think it's gonna have much impact on us. The way that we use upstream is pretty minimal. We have a couple of instrumentations that use the instrumentation API.
We definitely use Core, but Core is not doing a major version bump, so that shouldn't be a huge impact.
So I guess the answer is, yeah, should we try and get another release out before the end of the year, is kind of what I'm thinking. And… Is there… do you have any features or specific PRs that you want to see in a release, Vishwan, or are you just curious?
Vishwan aranha 00:18:52 Just the session stuff that I've worked on, I think all the PR… I will check if it made it to the last release, but I think my PR swimmer's, like, a month ago, so it might be there, but just, just wanted to see if everything is in there.
Jason Plumb (Splunk Inc.) 00:19:06 Yeah, so you think there's a chance it could have made it into this release?
Vishwan aranha 00:19:10 Yeah, I did not check the release notes on this one, so I missed this one. So I'll check this one.
Jason Plumb (Splunk Inc.) 00:19:15 Yeah, so it looks like… yes, I think your pet… your pet features are in here, I think, if I'm reading this correctly.
Yeah, and… So I think we would probably not rush or force another release.
Especially given just the timeline.
Vishwan aranha 00:19:37 Yeah.
Jason Plumb (Splunk Inc.) 00:19:38 Like, 2 weeks from today is gonna put us pretty close to the end of the actual, like, working cycle for the year.
I'm not against it, I just… I don't… I don't anticipate us necessarily doing that.
And what I'm maybe more interested in, and I think you all probably talked about it, last time, is… but, like, what's our plans for a 2.0 release?
And I know this is something that Jamie's been talking or thinking a lot about, And did you all talk about it, like, in a previous SIG that I missed?
Hanson Ho 00:20:13 Briefly, we talked about… oh, go ahead.
Jamie Lynch (Palo Alto Networks) 00:20:17 Yeah, I think we just touched on it briefly, and then I added a few of my thoughts to the milestone, but I don't think we've really discussed it beyond that. But a bunch of people have tried to pick it up.
Jason Plumb (Splunk Inc.) 00:20:29 Yeah, so there's a good… there's a good list in here. We've… this milestone's been around for a while, obviously, like… It's got stuff in there from a while ago.
We hit 1.0 this Jan… like, January 2026 is when we released 1.0.
It might make sense for us to try and approximately do a major version every year-ish?
We don't have that written down anywhere, it hasn't been in agreement, and… I don't think we're ready to do a major version pump in January, but maybe in the first quarter, that could be feasible.
This list is big, though.
Hanson Ho 00:21:09 Yeah, there's some… some… pretty major changes, like, Kotlin API, which I think should be in 2.0.
Jason Plumb (Splunk Inc.) 00:21:19 You like this one.
Hanson Ho 00:21:22 Yeah.
Jason Plumb (Splunk Inc.) 00:21:23 Yeah.
Hanson Ho 00:21:27 So, these aren't.
Jamie Lynch (Palo Alto Networks) 00:21:28 Yeah. I guess there's also a distinction between stuff that's… that could be delivered as internal changes, and… things that would break current users of the library. Like, a doming mess would… Require any external change.
Jason Plumb (Splunk Inc.) 00:21:46 So what does the Kotlin API for instrumentation look like? Is that something that already exists?
Jamie Lynch (Palo Alto Networks) 00:21:53 There is a…
Hanson Ho 00:21:53 an equivalent. We're talking about, like, the instrumentation API that's not the core API, right?
Jamie Lynch (Palo Alto Networks) 00:22:00 So, it would be migrating the instrumentation within OpenTelemetry Android to use the core Kotlin API.
Hanson Ho 00:22:09 without the instrumentation API.
Jamie Lynch (Palo Alto Networks) 00:22:11 Yeah.
It's a bit confusingly worded.
Jason Plumb (Splunk Inc.) 00:22:16 Yeah, I'm still… Probably… not awake enough to follow this. Can we just… can we talk through an example?
Jamie Lynch (Palo Alto Networks) 00:22:26 Sure.
Jason Plumb (Splunk Inc.) 00:22:26 Like, I don't know, I'm just picking one here.
Hanson Ho 00:22:30 I don't know.
Jason Plumb (Splunk Inc.) 00:22:31 This is the instrumentation module, right?
And this is the main interface that all of these, implement. This is our internal… interface, so we own that. Are you talking more about the telemetry creation? Like, the event emission, and the.
Jamie Lynch (Palo Alto Networks) 00:22:52 Yeah.
Jason Plumb (Splunk Inc.) 00:22:52 And…
Jamie Lynch (Palo Alto Networks) 00:22:53 Yeah, so… I think… I didn't actually enter this issue, but my assumption is that we would just want to be calling.
Jason Plumb (Splunk Inc.) 00:23:02 Yeah, you did!
Jamie Lynch (Palo Alto Networks) 00:23:05 Oh, I did.
Hanson Ho 00:23:09 Jamie's fighting sleep deprivation.
Jason Plumb (Splunk Inc.) 00:23:11 Oh, yeah, you have a good excuse, too.
Jamie Lynch (Palo Alto Networks) 00:23:13 Okay.
So… Yeah, I think it was just, basically, instead of calling OpenTelemetry Java's API to, like, get a tracer or a logger, it would be calling Kotlin's, version of that.
Jason Plumb (Splunk Inc.) 00:23:33 Yep. So, I'm trying to find, like, where we actually do this, so process crash, like, this stuff. Yeah. Right? This event builder, this logger for… so the logger… is from the Logs Bridge Log Builder. It's this shit that you're talking about, yeah. Okay. This is… this is good. I don't think it's that much work.
I mean, there's a lot of instrumentation, so it does end up being a lot of work, but I think the amount of effort involved is fairly minimal, with two exceptions, and those are… This kind of, like… this begs another question, is should we continue using the instrumenters from the instrumentation repo? Because that is the… that might be the only thing that couples us to the instrumentation repo at all, and I think they provide very little benefit to us today.
Hanson's nodding like you've thought about this.
Hanson Ho 00:24:30 That's what I thought this was actually about. I thought it was about removing the extended instrumentation API, from… because that, there's no Java Kotlin equivalent. I don't think there needs to be one, because they are syntactic sugar that I don't think even apply to a lot of this stuff, like, a lot of our instrumentation. And ripping that out, I think, could be done before we do the big migration, to Kotlin, and that… well, big. And if that's possible, I mean, it should be possible. I don't know why it wouldn't be possible. It's just rewriting it a certain way. And then the move to change, from using the Java API to the Kotlin API should be fairly smooth, because they are fairly equivalent, or at least they have equivalent ways of doing the same thing. Versus the instrument, or there is no… One-to-one, you know, abstraction mapping.
And I don't even know how many of our instrumentation actually uses the instrumenter. I mean, one way to do it is.
Jason Plumb (Splunk Inc.) 00:25:32 I think it's, like, 2 or 3, it's not many.
Hanson Ho 00:25:35 Yeah. I think we could remove that. I think that could be done.
Jason Plumb (Splunk Inc.) 00:25:40 Yeah, let's try and find where those happen. So, I think it's this… I think it's usages of this class.
That will tell us where these are.
Hanson Ho 00:25:48 Yeah, or that package even, like,
Jason Plumb (Splunk Inc.) 00:25:51 Yeah.
Hanson Ho 00:25:52 ZoomTition API.
Jason Plumb (Splunk Inc.) 00:25:56 So we start out with a noop one, and then on install, we'll configure, because we're in the singletons.
Because we're following the pattern that's established by Upstream, which is not really necessary for us.
I mean, the reason why singletons exist in upstream is because of the way that bytecode weaving happens, and we don't have that same problem. Okay, hand-waving around the Byte Buddy stuff, which I don't want to diminish. It's super important, but… I don't know that we necessarily need a singletons class for this, but here's where that happens, Instrumenter Builder. So what it's providing is… A way to sort of encapsulate the extracting of span statuses.
And a way to encapsulate extracting attributes.
And I have no idea what this is.
I think this is, like, internal operation or something.
Hanson Ho 00:26:50 No, this is the new stuff that… well, it's not new anymore, but Serbia added a bunch of options…
Jason Plumb (Splunk Inc.) 00:26:55 setup, TLS, like, it's all that stuff.
It's, like, connection duration, TLS handshake, it's, like, all that early, low-level stuff, I think.
Hanson Ho 00:27:05 maybe? I thought there was, like, some literal hotel metrics involved that we said we're never going to turn on for mobile, but I could have conflated, yeah, the TLS stuff with this, because I don't remember where that stuff landed, in terms of.
Jason Plumb (Splunk Inc.) 00:27:21 Yeah.
Hanson Ho 00:27:22 books, so…
Jason Plumb (Splunk Inc.) 00:27:24 I mean, I guess we should ask ourselves, how much… how much work was it… how much work would it be to sever our dependency on the Java instrumentation?
Like, the agent repo. And… I think that's worthy of an experiment, so I will open a separate issue for that, because I've been thinking about this.
And it sounds like you all have too, and I appreciate that.
Hanson Ho 00:27:51 untether ourselves from other dependencies that required Java API.
That might be the only one.
Jason Plumb (Splunk Inc.) 00:28:04 And, I mean, I don't want to reinvent the wheel. If it's… if it's… if we end up trying this and it ends up sucking, like, it's really hard, and, like, we have to basically copy or duplicate a bunch of stuff, then we have to reconsider it, but… I think when the project was younger, it made more sense, it made us feel like more of an OpenTelemetry project, but especially now that we have… an explicit goal of, like, removing core Java dependencies, I think Probably doesn't make sense for us to continue.
Hanson Ho 00:28:32 the one big one is, is, well, I mean, two big ones, the disk persistence stuff.
And, the OKHTTP instrumentation. I think the OKHTP instrumentation is actually probably the easier one to solve, because I feel like we can rewrite that pretty easily. The disk persistence one, I don't know it well enough to know what it actually uses, but I would imagine most of it is not really tied to OTEL, Or rather, the internals shouldn't be tied to hotel, it's the input-output that may be, so perhaps…
Jason Plumb (Splunk Inc.) 00:29:11 Yeah.
Hanson Ho 00:29:11 Easier than I thought.
Jason Plumb (Splunk Inc.) 00:29:13 We only have 10 references to the word instrumenter, and, you know, several of these are gonna be in tests, so…
Hanson Ho 00:29:19 It's all OKHTTP, or HTTRL connection.
Jason Plumb (Splunk Inc.) 00:29:22 It's HTV, yeah, it's HTV URL connection, and okay. That's it, I think.
Hanson Ho 00:29:28 Oh man, we should… No, well, yeah.
Is she here, our connection is… Interesting.
The level of support.
Jason Plumb (Splunk Inc.) 00:29:40 Yeah, so let's… let's talk about this in the context of 2.0, but let's, let's come back to this and look at that, milestone list again, I think.
Do y'all like that idea?
Jamie Lynch (Palo Alto Networks) 00:29:50 Yeah, I think it'd be good to talk.
the higher level of, like, How we want to… like… Do these changes, so, like, what counts as internal, where we stage?
breaking changes, like, whether we have a separate branch, or whether we just leave the PRs open.
Jason Plumb (Splunk Inc.) 00:30:13 Does anybody know what this icon represents?
Jamie Lynch (Palo Alto Networks) 00:30:20 Someone's been assigned to it?
Hanson Ho 00:30:22 It looks like a partial done?
Jason Plumb (Splunk Inc.) 00:30:26 Yeah.
But it might be… there's an assignee, maybe?
Hanson Ho 00:30:30 It's a to-do. It's… I guess it's a status? You mark it as a to-do?
Jason Plumb (Splunk Inc.) 00:30:41 I don't know.
Hanson Ho 00:30:43 That's what it says on the thing, the big green thing that says to-do, I don't know.
Jason Plumb (Splunk Inc.) 00:30:48 Where'd.
Ben Joseph 00:30:48 Doesn't finish.
Hanson Ho 00:30:49 If you go to the…
Jason Plumb (Splunk Inc.) 00:30:51 here.
Hanson Ho 00:30:52 Yeah.
Jason Plumb (Splunk Inc.) 00:30:53 What… what is this?
Ben Joseph 00:30:54 Back in.
Hanson Ho 00:30:55 to do in your progress.
Jason Plumb (Splunk Inc.) 00:30:59 Is this new?
Does every issue have that?
Hanson Ho 00:31:04 I had no issues, yeah.
Jason Plumb (Splunk Inc.) 00:31:09 Huh.
Jamie Lynch (Palo Alto Networks) 00:31:10 Yeah, so it says it's in preview.
Hanson Ho 00:31:15 Right.
Jason Plumb (Splunk Inc.) 00:31:16 Weird.
I don't like it. It's in the backlog.
I don't know, like, are we trying to be Jira here? Come on, there's a reason I like GitHub.
Hanson Ho 00:31:27 Yeah.
Jason Plumb (Splunk Inc.) 00:31:28 Oh, that's crazy. I mean, whatever, it's fine.
First time I had seen that. Okay, yeah, let's talk about… let's talk about min versions first, and then let's come back and talk about 2.0 stuff, because I think we'll fill up the rest of the half an hour with 2.0 stuff.
Is my… my guess.
Jamie Lynch (Palo Alto Networks) 00:31:47 So, yeah, I just spotted, there was a… dependency update PR for Kotlin 2.5, and it broke because 2.0 is dropped from, being a supported version.
Jason Plumb (Splunk Inc.) 00:32:05 So, we know that, minor versions of Kotlin are not minor versions.
Right?
they… they're pretty beefy. Do we want to allow Renovate to do these kinds of things so that we know about them? Is it better to have it and have it be broken and know about it? Or should we just tell it not to submit these?
I kind of like having them, because then we know. It puts it in our face, as far as what's broken.
Hanson Ho 00:32:34 Yeah, having them make sense. I mean, they're not minor in the sense that they break everything, but we also… it pushes it to our face, so I like keeping whatever there is, but likely, we're not actually ever going to use Renovate to bump a Kotlin minor version. It's going to be a much bigger and involved change, but it's so good to know without us having to, oh yeah, hey, they pushed it.
Jason Plumb (Splunk Inc.) 00:33:02 Okay, so my question when I read this is, is 2.0 considered deprecated now?
Hanson Ho 00:33:11 Yeah.
Jason Plumb (Splunk Inc.) 00:33:14 And that's what we're still targeting.
Hanson Ho 00:33:18 Yeah, minimum.
So, anybody running 2.02, or, yeah, whatever it is, could run this. But after this change, we either pick supporting runtime of 2.0 or runtime of 2.5, because runtime of 2.5 will not work for things that are compiled to 2.0. So I think this proposal, or this PR, bumps it to 2.2, so we're one ahead.
Which I think is smart, since, I don't… I don't think it buys us very much in terms of versioning if we just bump it to 2.1, right?
Jason Plumb (Splunk Inc.) 00:33:59 Well, Jamie's suggesting 2-2.
Hanson Ho 00:34:01 Yeah, exactly.
like, we, we, we… bumping 2.2 requires us to, to push, to move, AGP and Gradle and, Min SDK as well, and, saying we support 2.1 doesn't really reduce the bumping. We still have to bump, probably even, maybe even to the same level, so we might as well go all the way to 2.2, so… 2.6 is not gonna break us in the same way. We're gonna wait till 2.7 to break us in the same way. And I think the AGP versions, and also, Mint SDK24 is reasonable, given that I don't think Google Play, supports, Anything lower now, anyway, so…
Jason Plumb (Splunk Inc.) 00:34:51 So we would change to a min… you're saying change to a min of 2-1.
That's not through the Kotlin dependency version at all, that's just through a Gradle statement somewhere?
Hanson Ho 00:35:03 2.2, I think, we're compiling, with 2.5, down to the spec of 2.2. So anything, using the 2.2 runtime, would work. Jamie, you should talk about this. It's your PR, sorry.
Jason Plumb (Splunk Inc.) 00:35:19 That's what this says, yeah.
Jamie Lynch (Palo Alto Networks) 00:35:20 It basically summarizes it. Buses.
Yeah, basically, build with 2.5, target down to 2.2 for compatibility with older users, drop support for 2.1 and 2.0.
Jason Plumb (Splunk Inc.) 00:35:39 So… I follow that, and I think that's great. What I don't know that we can do is to do it in a minor version?
of Android, OTEL Android, because if someone has an app that's built using an older version, and they're compiling to 2.0, and we do this change, then they… that's a comp… that's a breaking change for them, right?
Like, they would have to bump the version of… Kotlin that they're using as well, and there's probably a reason they haven't done that yet.
Jamie Lynch (Palo Alto Networks) 00:36:13 Yeah.
That's fair. I think it's a valid question about whether we want to do a minor version bump, or a major version bump.
As part of this, it depends on… how strictly we want to stick to set, placement versioning.
Jason Plumb (Splunk Inc.) 00:36:28 Yeah.
Hanson Ho 00:36:29 So, the alternative, if we don't do this, is that when 2.5 is released, this automatically doesn't work for people who bump to 2.5, and, a lot of people, observability is an afterthought, so they're not gonna… they're gonna probably not use this, or… Do something else, rather than, rather than hold off the,
Jason Plumb (Splunk Inc.) 00:36:52 Yeah.
Hanson Ho 00:36:53 the bump from the SDK… from the app itself.
So, while I agreed, you know, by the letter of SEMBER, this should be a major version bump, there are times when our third-party dependencies, force us to do things. Like any min SDK, I think we might even have actually said this, like, min SDK and, other versions that are, that are, effectively breaking changes, we sometimes have to bump it within a minor version.
And that's just the way it is, just because there are a handful of things that will force us to do this, and we can't really cut a major version. I mean, we can, but then it kind of… it makes major versions… it will make major versions a lot more common, which is not a bad thing. But, if we're holding off on all the breaking stuff, and following, you know, kind of hotel conventions, it's… We almost have to pick one, adhere to hotel conventions of what major means, and adhere to what, Semver, you know, the letter of Semver means.
Jason Plumb (Splunk Inc.) 00:38:06 Yep, and we have talked about this before, which is why it's written down now, and here we say a major version bump, right?
When… and we will… it says we can bump these minimum versions, this list here, when… play drops support, or Kotlin drops support, or whenever we feel like it. But it's still a major version bump, right?
Hanson Ho 00:38:31 Oh, we did say major version?
Jason Plumb (Splunk Inc.) 00:38:32 We do.
Hanson Ho 00:38:37 How we carved it out.
Dammit.
Jason Plumb (Splunk Inc.) 00:38:40 Yeah, so maybe we're inclined to do, you know, this 2.0 release sooner rather than later, and maybe we reduce the scope a little bit if we think it's too much to not get done in the next couple months, but… Yeah, I think… I think that we need to do that. It's funny, because if 2.5 targets 2.2, then it violates this as well. We were being hopeful that it would be 4 versions, but it looks like it's 3 in the latest in… with 2.5, Kotlin 2.5.
Hanson Ho 00:39:08 No, it's a 4… No, so 5 supports 5, 4, 3, 2.
Jason Plumb (Splunk Inc.) 00:39:14 5, 4, 3, 2… I guess if you include 5 supporting 5, yes, I guess you're right. That seems kind of built in.
Hanson Ho 00:39:22 So 2.1 breaks? No, that doesn't make sense.
2.1 shouldn't break.
Jamie Lynch (Palo Alto Networks) 00:39:29 I believe it's marked as deprecated.
Hanson Ho 00:39:32 Right.
Also, 2.0 was probably deprecated when 2.4 was released, right?
it just still kind of worked? Is that, is that, is that, is that it? Okay.
Jamie Lynch (Palo Alto Networks) 00:39:44 Yeah, I think so.
Hanson Ho 00:39:45 Okay.
Alright.
So we probably should have done this earlier, because we'd be… we were compiling to a deprecated version for the last, I don't know, 6 months or whatever.
Jason Plumb (Splunk Inc.) 00:40:00 I think you're right, yeah.
Hanson Ho 00:40:04 So this forces us to do major version basically every year. And if we don't bump it high enough, it forces us to do a major version every 6 years, or sorry, 6 months.
Jason Plumb (Splunk Inc.) 00:40:13 Is Kotlin also on a yearly schedule for…
Hanson Ho 00:40:15 semi-annual, I think. Like, they do two…
Jason Plumb (Splunk Inc.) 00:40:20 Yeah, so 2-3 was… a year ago.
Hanson Ho 00:40:23 Yeah.
Jason Plumb (Splunk Inc.) 00:40:24 2-4 was 6 months ago, yeah, so it's every 6 months.
Hanson Ho 00:40:29 I'm okay with cutting scope and releasing 2.0,
Jason Plumb (Splunk Inc.) 00:40:37 I am too, so I think… I think it's time that we do that, and if we can… if we can get it done in January, that'd be killer. Given how much time is left in the year, it's a little ambitious, but we can shed scope.
the problem is it's a good opportunity to get stuff that's breaking in, right? If we have stuff that we really want to change, so that… that's why it kind of does… warrant a little consideration, and maybe we do push it to, like, February, but I still think it's definitely worth doing. Although I don't want to ignore your point, Hanson. Your point about application developers switching to Kotlin 2.5 pretty rapidly is… I mean, I think I believe that.
So, I'm inclined to stay fresh, then… Stay compatible.
Hanson Ho 00:41:21 So… so I think my… my thinking is we release 2.0 as soon as we can, with whatever we can break right now, and basically do a 3.0 in March, or something like that, with some of these breaking stuff that we want to do.
So.
Jason Plumb (Splunk Inc.) 00:41:36 Let's talk about that. So, first thing I want to do is I want to put this in the 2-0 milestone.
Before I forget, so bam.
Okay?
Hanson Ho 00:41:44 Yeah.
Jason Plumb (Splunk Inc.) 00:41:45 And then, from that milestone, I think… We can go like this… So we have 20 tickets already. We should consider which of these we think are critical, and if there's anything else that we are aware of that we want to get.
Hanson Ho 00:42:04 Oh, you just… Muted yourself for the last 5… okay, you're back.
Jason Plumb (Splunk Inc.) 00:42:08 Yeah, sorry if that cut off, I was coughing.
Hanson Ho 00:42:13 I think anything that's about removing, deprecated stuff.
Or… or trivial changes, we should probably do, but I think anything that requires bigger changes, we should probably punt to 3-0.
Jason Plumb (Splunk Inc.) 00:42:32 So this is a big one, that I have started chipping away at.
at least in the OTRB, Which we don't expect to have, like, yes, it's a… it's a public API, we know it's a large surface, there are likely to still be people using it, but we want them to use the agent instead, but they're… I don't know, they're… There might still be some users of this, but I've been chipping away at a bunch of these. There's some more here that I haven't touched yet, like span data modifier.
Yeah, sorry, I jumped right into this, because it's…
Hanson Ho 00:43:11 That's right away.
Jason Plumb (Splunk Inc.) 00:43:12 But for those who haven't seen this, the idea is to remove Java functional types, because we have things like predicate.
and, I don't know, consumer and those Java functional things in, our nice, shiny Kotlin API surface. And so, it's mixing two things that probably don't want to be mixed.
So, I did… just kind of a quick audit of where that's happening in public APIs, and I've been kind of chipping away at it with these PRs.
So I think this is a good one if people want to take any of these up. I think it's, you know, leading toward a nice outcome.
I… so… I'll just… I'll pick on one of these since we're talking about it. I have started this pattern of, like.
Marking stuff as what version it will be removed in?
So I think this is a good pattern to establish, like, what ver… if you're adding a new API surface, like, when you're adding it, and then also, this will be removed in what version?
So, if you're a Java user, and you're currently calling addTracerProviderCustomizer with a Java by function.
you can at least get a deprecation for one release that says, hey, you have another release until we break this. And that's because this is not a stable interface.
Like, this is not a stable API.
So we're allowed to break these, but we want to be nice about it and give people time to migrate, which is why it's, like, one release padded out.
So anyway, I'm just calling that out in case people want to kind of adopt that same pattern of noting when something's deprecated and when it will be removed, because then these are pretty findable.
Hanson Ho 00:44:57 I mean, it wasn't… I guess it wasn't removed in 1.111.
Jason Plumb (Splunk Inc.) 00:45:01 We haven't really… we haven't released that yet.
Hanson Ho 00:45:03 Oh, okay.
Jason Plumb (Splunk Inc.) 00:45:04 Yeah, this is… this will be… so the… the next release will be 110.
Hanson Ho 00:45:08 Oh, okay.
Jason Plumb (Splunk Inc.) 00:45:09 The following release will be 111. Now, this is barring any 2.0 work.
So, this is expecting the main line to continue for a little bit, but…
Hanson Ho 00:45:20 So, do we want to release a 110 first, so we can get some of this deprecation stuff out, and then in two weeks, remove it?
Jason Plumb (Splunk Inc.) 00:45:28 Maybe, yeah, that doesn't seem like a terrible idea.
Yeah, I think it'll be a little bit light, but I think that's also not a bad idea. Okay, let's continue on this list, right? So… I think that maybe we also consider talking about this… maybe we just front-load next week's session to this as well.
And… we can decide, you know, because this is a big surface, and I don't think that we'll get through all of this if we want to release in the first quarter of next year.
That's mine.
Hanson Ho 00:46:01 I think we should do 2-0 this year. Like, a very, very trim down of 2-0.
With the version bump.
Jason Plumb (Splunk Inc.) 00:46:11 Because you want to get the Kotlin dependencies in?
Hanson Ho 00:46:13 Yeah, like… Right.
Jason Plumb (Splunk Inc.) 00:46:16 What that implies, though, I think, is that most of these things that we've identified as 2-0, we're gonna have to bump those to 3.0.
Hanson Ho 00:46:23 Yeah, sorry, not the column dependencies, but the version bumped. Like, I think getting the minimum version bump out as soon as possible, is… is… what… I think is the most important, so it's not gonna cause friction with, folks upgrading to 2.5.
Kotlin. Everything… I mean, and this would require a major version, so yes, it's gonna be 2.0, which is why I'm thinking, it's gonna be a minor major version, if anything, if that makes sense. And then the real major version is 3.0, where we do… All of these.
Or the rest of these that we don't do in 2.0.
Which is what I was saying, saying, do we adhere to SEMVR or OTEL in terms of what a major version implies?
Jason Plumb (Splunk Inc.) 00:47:14 I mean, I think we have to stick to what we wrote in our versioning doc.
Which means I think we have to bump a major version if we're increasing the Kotlin version.
In a breaking way.
Hanson Ho 00:47:26 Which is so…
Jason Plumb (Splunk Inc.) 00:47:27 Cool.
Hanson Ho 00:47:28 It's just a version number, so I'm okay if 2.0 is actually quite thin, and then we don't even do a 2.1, and then we just go 3.0 right after that.
That's… my… view, so…
Jason Plumb (Splunk Inc.) 00:47:45 So we don't… we probably don't have a lot of words written about the life of… what the life of 1.0 looks like after a 2-0, but at least given my experience in OTEL with other projects doing major versions.
If there's defects that are found, or if there's vulnerabilities that are found, we want to patch them for a few months.
And do… do releases in both… both lines for a little while. That's not fun to maintain.
And… it's been kind of on demand, but we have to be prepared to do it if and when something comes up, right? So if there's a critical vulnerability that gets found the day after we release 2.0, and it's in OKHTTP, we're probably going to have to release 1.11, or 1.10, or whatever.
Hanson Ho 00:48:33 Yeah, sure, I mean, I think whether 2.0 is a real one or a thin one, we're gonna have to do that. And if 2.0 is so thin that it's effectively just, 1 with, with, with a version bump, then hopefully, you know, cherry-picking to both branches and releasing it.
Jason Plumb (Splunk Inc.) 00:48:53 Yeah, yeah, yeah.
Hanson Ho 00:48:54 0.1, and yeah, it would be… will be fun… not.
Jason Plumb (Splunk Inc.) 00:48:58 I mean, once we release 2, we're fine to just, like, plow ahead and keep doing releases on 2 for whatever. I just don't want us to miss an opportunity to get some kind of spicy changes into 2-0, because that's our chance to do that. Like, when we bump the major, it's like… A lot of people will stay on one, like, they will for a little while.
Because they're like, oh, major version bump, that's scary, let's see what's in there.
And… we have to… I don't know, I don't want us to miss an opportunity and be in the same boat in a year where we're like, oh, we had all this stuff we wanted to change, and now we're backing up this, like, big backlog of stuff, right?
Hanson Ho 00:49:35 Which is why I'm proposing 3.0 in spring, basically. Like, the 2 line is going to be a new line for a couple of months, maybe 3 months, just until we can actually get the real changes we want in the major version breaking.
Because that means that folks, if we only bump the major version, sorry, only bump the version, the min version in 2.0, migrating from 1 to 2, other than, like, the cognitive, oh, no, major version, the actual practical change is not going to be that bad, which is why, like.
not… doing other deprecation, in there, and then doing it… deprecation removal, and doing that in 3, make… basically making 2.0 effectively 1.11, except with the breaking changes, for… for the min version.
in practice, that will get us what we want. But again, you know, there is meaning for folks, what major means in hotel.
Jason Plumb (Splunk Inc.) 00:50:40 There is, and the flip… the flip side… the risk… one of the risks in releasing another major too quickly is that people will think there's thrash. They're like, oh, this thing changes, like, there's major version bumps, like, every few months, and I can't keep up with it, and so…
Hanson Ho 00:50:53 Goodbye.
we can write a blog post explaining this, because this is, like, we are… we are effectively choosing whether we support, whether this next version is a minor or major, because of SEMVR, versus giving practical customer value, which is, you know, supporting, you know, runtime 2.5.
So, we're choosing to basically go with what we stated previously, which is correct.
And, but we could explain this. I'm hoping. I'm hoping.
Jason Plumb (Splunk Inc.) 00:51:27 Okay. I think we… I think we also should continue some of this when Cesar is here, just to get his take on it as well.
I… so, from this list.
I mean, Hanson, I do appreciate that perspective, so I just… I want to say that out loud. I do appreciate it. It seems… Maybe I don't like to hear these words coming out of my mouth, but it seems a little maybe more aggressive than I'm comfortable with, but I appreciate where you're coming from.
as far as this, like, some stuff on this list is now just not relevant, in my opinion. Like, supporting multiple independent instances, I haven't heard that come up in a while. I think it would be fine to, like.
remove 2.0 from this?
Jamie Lynch (Palo Alto Networks) 00:52:14 I think those… that one in particular, I just added it in so that we can document for decision.
Jason Plumb (Splunk Inc.) 00:52:21 Oh, yeah, okay.
Jamie Lynch (Palo Alto Networks) 00:52:21 I'm not arguing for that. I think we should just say we're not going to support that.
Jason Plumb (Splunk Inc.) 00:52:27 In… in 2.0, yeah, maybe we… maybe we revisit this in the future, but yeah, I'm… I think I'm okay with that, so I'm gonna remove it.
And that's not a critique on you at all, Jamie. I didn't realize you had just added that. It would not have surprised me if that had been in there for a long time.
Hanson Ho 00:52:46 Isn't that what… scope is for?
Jason Plumb (Splunk Inc.) 00:52:52 What do you mean?
Hanson Ho 00:52:56 Nevermind, I don't want to rattle on this, because we're not going to do this, there's so many… yeah, whatever.
Jason Plumb (Splunk Inc.) 00:53:05 Alright, so this is rela- this is similar to your other one, Jamie, that… It was somewhere. This one.
These are similar, right?
Jamie Lynch (Palo Alto Networks) 00:53:16 Yes.
Jason Plumb (Splunk Inc.) 00:53:18 So this one is min SDK, AGP, and Kotlin, and this one's mostly talking about Kotlin.
Jamie Lynch (Palo Alto Networks) 00:53:24 Yeah, I'd say these are… we could drop one of these.
Jason Plumb (Splunk Inc.) 00:53:27 Will you take that as an action item, and close the one, and keep your favorite, and link them together?
So fun, man, people just, like… Jump on stuff. It's awesome.
Except it's less awesome when they may not have the full context of what we're discussing right now.
Hanson Ho 00:53:49 Yeah… Sometimes a change is changing 3 lines in a Gradle file, but the implications are…
Jason Plumb (Splunk Inc.) 00:53:56 correctly.
Ben Joseph 00:53:59 He's on the call, I guess.
Jason Plumb (Splunk Inc.) 00:54:02 Oh, yeah. Yash? I forgot about that. Yash, hey, hey.
Yash Raghubanshi 00:54:05 Hi, hi, hi, sir, hello.
Jason Plumb (Splunk Inc.) 00:54:09 I also didn't… I didn't see your name up here, but I did see you in the attendance list, so yeah, welcome. Please feel free to, like, add yourself to this attendees list, and if you have… Yeah.
Hanson Ho 00:54:18 Oh, the enthusiasm's great, we should… I know. We should, we should, in the description, maybe, clarify that a bit, but it's… It's hard to know the context, I guess.
Yash Raghubanshi 00:54:31 Okay, I add.
Jason Plumb (Splunk Inc.) 00:54:34 Yeah, so the singletons thing, I think, is also wrapped up in that services thing, this thing.
Which I almost put on the agenda for today. This is getting complicated.
And… I think there was some discussion that I missed, maybe in a SIG call, but, This is kind of going back on adding services to the instrumentation interface, because of reasons.
And…
Hanson Ho 00:55:04 we have an API for instrumentation. Instrumentation can't be independent from that API.
That's kind of the way we have it, right?
Jason Plumb (Splunk Inc.) 00:55:18 I mean, they're not introducing a braking change, I don't think.
But it's still introducing a dependency on services that wasn't there before.
That we went through some effort to remove previously.
Services is a bit… of a thorn in our side at this point, I think, and it's one of the remaining… we got here because it's one of the remaining, like, global singletons, right?
And this thing we can probably delete, but not… I don't even want to think about it right now.
Jamie Lynch (Palo Alto Networks) 00:55:53 I guess, from a perspective of… a major version bump, I'm fine removing anything, but… Doesn't actually require a braking change from this milestone.
Jason Plumb (Splunk Inc.) 00:56:06 Okay.
Jamie Lynch (Palo Alto Networks) 00:56:07 That's cool. That's cool.
Jason Plumb (Splunk Inc.) 00:56:09 So, I also think then, so, I appreciate that, maybe what we do… Is we make a 3.0 milestone.
Hanson Ho 00:56:18 Yeah.
Jason Plumb (Splunk Inc.) 00:56:20 And that'll just be, like, a future target.
Can I… can I make it from here?
Yeah…
Hanson Ho 00:56:32 Yeah, 3.0… the real 2.0.
Jason Plumb (Splunk Inc.) 00:56:38 The next 2.0.
It's 2.0.0.
Hanson Ho 00:56:45 2, 2.0, 2 Furious.
Jason Plumb (Splunk Inc.) 00:56:51 Even more faster and furious-er.
Yeah, I like this idea of, like, removing anything that doesn't require a breaking change is, like, probably a good… Business…
Hanson Ho 00:57:03 Anything that says, discuss, or…
Jason Plumb (Splunk Inc.) 00:57:06 This is close, I think.
Hanson Ho 00:57:12 Mmm, yup.
Jason Plumb (Splunk Inc.) 00:57:14 Did I review this? Yeah, yeah.
Cool, yeah, I think we'll land this one, that's great.
What else?
This is probably contentious, Jamie.
Jamie Lynch (Palo Alto Networks) 00:57:34 Yeah, I think… That feels like… We'd probably aim for 3… 3.0.
If we wanted to go down that route.
Okay, I…
Jason Plumb (Splunk Inc.) 00:57:51 I'm… I'm doing it.
Hanson Ho 00:57:55 Probably just a syntax change, but it's probably a big enough syntax change that people will be like, So, fair enough.
Jason Plumb (Splunk Inc.) 00:58:02 I mean, I think… I think… Completely… Nerfing core is gonna be a challenge.
But I know we've been working toward that, but I think that really pulling that band-aid off is gonna be a little trickier? I don't know.
That's my instinct.
Hanson Ho 00:58:21 Okay, I didn't… I didn't notice that it was nerfing the other. I thought it was just replacing the… the RUM builder with the DSLs, But, doesn't matter. Yeah, either way, I think it's too big to do in the next couple weeks, or even next month.
Jason Plumb (Splunk Inc.) 00:58:40 We are out of time. I just noticed that we're… yeah, we're past our 55 mark.
I guess let's leave… let's leave, this call with a request for everyone to review the 2-0 milestone, and come prepared to talk about it for next time.
Cool. And Ben snuck an issue in, and I'm sorry I didn't notice this until right now.
Ben Joseph 00:59:01 Yeah, just curious, like, if you have any numbers on this. I'm really curious, like.
If anybody is actually using this in production, or, like, at what scale?
like, none of… you guys don't depend on the actual open source version. I understand, like, every company has their own distribution.
Which probably uses the same semantic convention, but, like, do we… is there any usage of this directly, or, like, dependency on this?
Jason Plumb (Splunk Inc.) 00:59:31 So, Hanson and Severin were working on a thing from Google that should help us to understand this, but I think it stalled out, right?
Hanson Ho 00:59:39 No, we… well, I thought I… did I report this back? They required a certain volume, so we… everything we needed, to actually register it, but it needed to reach a certain volume for it to actually be, to be… the stats to be.
Ben Joseph 00:59:54 Lister.
Hanson Ho 00:59:55 Yeah, so it's…
Ben Joseph 00:59:56 Some 100 million usages or something. Yeah.
Hanson Ho 00:59:59 So, so we probably know that it's below that number, but we don't know, but at the same time, I don't know if… like, what type of usage would be counted? Like, if someone were to fork this, or someone were to include it in the distribution, I don't know how Google will count that, because they look at the, the package name of the library, so if you pull down the package name, that Splunk something.
that may not be included, and I don't know if it's, like, an indirect dependency. So there's a bunch of things that we don't know, but we don't have a place to send this data to. There's no place to call back home and say, hey, you know, I started this, or… I think the closest thing we can get is maybe, if there are some raw download numbers from Maven or something like that. But even then, there's, like, other places, other repos you can download from, right? So, That'd be nice.
Ben Joseph 01:00:50 And even also, I could not find numbers. There is ranking, but it does not give raw numbers.
Jason Plumb (Splunk Inc.) 01:01:00 Yeah, I… I don't know how to get those numbers. I would also like to know this… the answer to this.
Yeah, obviously I'm pessimistic, but I think it's worth knowing, and having data to back it up one way or the other would be great.
Hanson Ho 01:01:14 How do other SDKs or other projects track this?
GitHub likes? Like, is there a proxy they use?
Jason Plumb (Splunk Inc.) 01:01:24 Yeah, it's… yeah, it's like Star… Repo Stars, and… you know, you can kind of use, like, some of the Maven statistics. Like, if you have a Sonatype account, you can go in there and see… Some poll numbers, but… I don't…
Ben Joseph 01:01:43 That is an option. Is that, like, OpenTelemetry org, some admin…
Jason Plumb (Splunk Inc.) 01:01:51 Yeah, I think I think I can still log into that org in Sonotype, so let me see if I can find numbers from that.
Jamie Lynch (Palo Alto Networks) 01:01:58 There's also a couple of Third-part quality solutions, where you can see what APKs have installed particular libraries, Yeah, I don't know whether that shows up.
Ben Joseph 01:02:11 Yeah.
Jason Plumb (Splunk Inc.) 01:02:12 Cool. Well, I gotta play Time Cop. Thanks everyone for joining.
Ben Joseph 01:02:16 Thank you.
Jason Plumb (Splunk Inc.) 01:02:16 And we'll see you in a week. We'll see you in the issues.
Yash Raghubanshi 01:02:22 Thank you, thank you, Mark.
