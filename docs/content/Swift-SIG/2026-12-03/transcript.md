SIG: Swift SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Vishwan aranha** 03:06 Hey, guys.
**billy** 03:13 Hey, good morning.
**Ben Joseph** 03:14 E.
**Vishwan aranha** 03:15 Morning. Billy, I think we're gonna… you work for Revel?
**billy** 03:20 Yeah, I just, started. Yeah.
**Vishwan aranha** 03:25 Because someone from our team reached out saying that there will be a call scheduled for next week, with the Rebel team.
**billy** 03:33 Fuck that's happening?
Oh, yeah. Yeah, looking forward to seeing you then. Yeah, it's a super coincidence.
I had no idea you guys were, like, even talking.
**Vishwan aranha** 03:44 We had no idea either. We just got an account manager yesterday who reached out and mentioned your name as well, so…
**billy** 03:52 Yeah, it's such a small world.
**Nacho Bonafonte** 04:55 Hello, good morning.
**Ben Joseph** 04:57 Natural. Morning.
**Vishwan aranha** 05:01 Money.
**billy** 05:04 Morning.
**Nacho Bonafonte** 05:17 10… Do we start? Sorry for being late.
Duh.
One week.
I have a meeting just before this, and one every two weeks, I have a meeting just before this.
And I always end a bit late.
Yeah, so the document… Ben is the only who already added his name.
Comrades.
Do you work there first.
Okay, yeah.
Oh, jeez.
Okay, so… From last week… Yeah, it was canceled. I didn't know it had been canceled, because I… I'm not in the calendar, so I joined here. I couldn't join, because the button didn't go, that's why I posted that in the channel.
But, yeah, I… I think the… the… The… the committee or the general maintenance or hotel, just canceled all of them.
But I didn't realize. Okay. But anyway, I don't… I think no one of you was here, because you were celebrating.
So,
**Ben Joseph** 06:48 On that note, I think most people will be out for the last two weeks of December.
So maybe, I don't know, like.
We are on the Android SIG and, like, We've canceled the last two.
Around Christmas, so I don't know if we want to do that. Might have low attendance. Most of us are out.
**Nacho Bonafonte** 07:10 Yep, for me, yeah, probably I will also be out around… At least.
Yeah, I don't know if we can… Maybe we can just, Yeah, definitely on the 24th, I won't be, and the other is 21. Yeah, I… probably, yeah, those are… yeah, these year are very bad days, so yeah, probably, probably, probably we should cancel that, yes, definitely. Okay.
Okay, so, from last… Tweak, which is 2 weeks ago, I created the release for 300 as a pre-release. I don't know if you have been able to test it. The plan was to make it a public release if Enough people had traded and worked, as expected, because… especially because of trades.
That I think that… Can be a bit challenging, or some other breaking things.
I don't know if you have been able to test it, any of you?
Oh, right.
**billy** 08:23 I actually didn't realize it wasn't even, released yet, but I've been developing on top of it, and it looks good.
**Nacho Bonafonte** 08:32 Okay. Yeah, basically the thing is, if it works in your solutions, or in your project, Just, you know, probably there could be bugs that we can solve and have minor releases for bug fixing, but yeah, If… yeah, maybe we can wait.
Do you, do you think we should wait another week, then, for public release?
And make the release on the… On the next meeting.
Or you prefer to release today?
**billy** 09:16 It was it that needed it, I think, like, Apple needed it or something, so maybe we can just ask them.
Right, because it was a… it was an ask, right? From,
**Nacho Bonafonte** 09:33 Release already, you said?
**billy** 09:36 No, like, the, the traits, was a requirement from somebody.
So,
**Nacho Bonafonte** 09:43 Yeah, I mean, the.
**billy** 09:44 Monroe, yeah.
**Nacho Bonafonte** 09:45 Yeah, the thing that it solves for the trades is that Basically, we can now be sure that the Swift Core repository is not needed, and all the users will be able to use.
The trades without the problems of downloading so many, things.
But I don't think there was anyone Asking explicitly for it.
Was it?
**billy** 10:16 Isaac.
**Nacho Bonafonte** 10:16 Maybe I'm not remembering.
**billy** 10:19 If not, then I thought that someone asked for it. Otherwise, I think that's… yeah, it's fine.
**Nacho Bonafonte** 10:26 So then… Okay… Then, Do you think about… we wait one week? So… We wait for more feedback there in the pre-release.
Is it okay for everyone?
No boats, no one speaking?
**Vishwan aranha** 10:57 Sounds good to me.
**billy** 11:00 Yeah, it seems fine.
**Nacho Bonafonte** 11:04 Great.
New topics… Yeah, yeah, this is a good new topic.
Thanks for all your contributions to be… yeah, I wanted to say publicly to a lot of you.
I, I, yeah, many of you have been reviewing.
These weeks, a lot of PRs, contributing with, PRs also.
Especially Billy has been contributing lots of PRs, very big PRs to review, but… so, providing a lot of work for the rest, but yeah, that… Thanks, thanks, you all, for that.
this version wouldn't be like this without your help. I… I think the release notes already say that, but I wanted to say also, publicly here. Yeah.
Especially because, currently, Yeah, the rest of my interners are more or less disappeared.
And yeah, and so the force in this project is basically now, handled by, by you all.
So yeah, thanks for that.
So, yeah, apart from that, any… Other new topic? Should we go and review?
Issues and PRs?
Okay.
**billy** 12:39 I guess we can discuss some of, like, the event types, And new attributions, just, Has anyone had a chance to, like, review any of them?
Or I guess most people did, actually, but, yeah, we can go through, like, some of the event types.
Just to see that, like, just to confirm in person that we're aligned with, like, the schema and the, strategy for, like, collecting these things.
**Nacho Bonafonte** 13:11 Sorry, can you repeat that? My English is very bad, sorry.
**billy** 13:18 Oh, I just meant, like, there's, like, all these new event types that, we want to support.
I guess I just wanted to go over, like, the, shape of these events, like, the specific fields.
And then, like, the method that we are using to, like, collect these events.
So, like, for example, like, I guess, like, Like, Rafona is probably building out their, observability. Just wanted to check, like, they probably really care about, like, which fields are in upstream here.
So, just wanted to get some feedback there.
**Ben Joseph** 14:05 Yeah, I think, from our side, I think, Robert is already reviewing it, like, Yeah, I think, like, most of the new events and attributes, I think he had already, made some comments, so I think, like, we are… we are good from that. And I think you are already comparing this with the Android implementation, right? So, that's… That's what we are building against, and, like.
I think that's… so far, it looks good, so… Yeah. Thank you.
**billy** 14:35 Okay, yeah, no worries.
**Nacho Bonafonte** 14:42 Okay.
So, yeah, we have some issues here opened.
Yeah, many of them are from you, Willie.
Billy, and these were from the community.
I don't… And we have references to this.
item… Remember? But yeah, that… that's… yes, that they want to remove those references. And about these issues, will it billy?
**billy** 15:15 Yeah, I can… I'm on my phone, so I can describe them one by one. So what attribute sampling processors keep, pre-existing attributes?
That's, like, really just, like, a one-line change. The idea is that, like, if attributees already exist, like, then processors, by default, should not override them, they should just, like, let them exist.
The main use case for this is, I think Robert left a comment of, like, like, That, like, some events are, like, you know, events of the past that are, like, you know, collected later.
the only use time we do this right now is, with the crash report. Like, the crash report, when it's collected, it's, like, written to a local file.
And then we, like, collect it later on the next launch.
So, you want to, like, keep the, like… whatever attributes and contacts you had before, you want to make sure you don't override them. So that's from there. I guess now that I'm saying it out loud, like.
This probably also leads to, like, Another thing that I haven't written down, but, we should probably do, like, offer, like, offline first export.
So, like, Datadog is, like, really known for this. They, like, write everything into, like.
I think something called, like, an envelope?
And then, like, not just crash reports, like, everything, and then you, like, you only read and write export from that. So, that could be a cool feature if someone wants to pick that up, I can cut that issue, once I get to my laptop.
But yeah, that's it for this one, and then, I think there's, like, 4 other ones.
**Nacho Bonafonte** 17:02 Yeah, this is another one.
**billy** 17:04 Sorry, I'm, like, struggling to see on my phone.
Okay. Apply log limits… oh yeah, I think, Aran spotted this.
So, in the processors that I was writing, it was bypassing the logs limit configuration, so this is just, you know, a quick issue to make sure we honor that.
Pretty straightforward bug.
**Nacho Bonafonte** 17:29 Okay.
**billy** 17:30 I don't know if it applies to spans as well, I think, but definitely logs.
And then cache tracked attributes for crash reports for the crash. Yeah, this is, like, similar to the one I said, two ago. The tricky thing here is that, like, all of our processors They collect… they add the attributes, like, when we're writing to the exporter.
But, like, if you're doing, like, this offline first thing, obviously the processors don't get them.
So, we need to, like, come up with some strategy to, like, directly get the attributes, or just, like, you know, add a configurable offline strategy.
Which could solve this as well and keep the processors. So, like, you know, there's, like, some, like, tricky thing there that we can figure out architecturally.
Does that make sense?
**Nacho Bonafonte** 18:21 Yeah.
Yeah, that makes sense. I was thinking that, yeah, it was using… grass reporting? For OpenTelemetry.
when I worked at Data, in the… in… and I was using… it was not a case crash, but yeah, it was recovering expans, and it was recreating them.
**billy** 18:43 Oh, cool.
**Nacho Bonafonte** 18:44 And I was thinking, why… I could report them correctly with the… Without… Changing… The IDs, for example.
You mean this is a problem in the session, maybe, you say?
**billy** 19:05 No, no system.
**Nacho Bonafonte** 19:09 values.
I, I…
**billy** 19:11 I know it…
**Nacho Bonafonte** 19:12 I don't… I mean, I don't remember having this problem when doing that in the past.
Just to be…
**billy** 19:21 Yeah, I think you didn't have a problem with this before, because, I think, Datadog maybe just has Like, an offline export strategy?
So, like, the processors pick up the attributes because it just goes through the normal, like.
In the Chaos Crash Report, like, the instrumentation itself is, like, manually.
**Nacho Bonafonte** 19:43 implemented that, I don't really know.
**billy** 19:45 Oh, really? Okay.
**Nacho Bonafonte** 19:46 Oh, okay.
**billy** 19:46 That's really cool that you pointed that.
**Nacho Bonafonte** 19:48 Yeah, I wrote that. Yeah, in fact, we… We were using PL Crowd Reporter, and I… I also implemented the… in PL Crowd Reporter, having user info.
In order.
**billy** 20:01 I have to keep…
**Nacho Bonafonte** 20:02 the span information, the same way that your PR does in KS Cress. Yeah, hmm.
Yeah, just thinking. My memories are very bad. I will take a look, so I can add some value here. Yeah, I will have to review my old code. Yeah, but I have really bad memories.
**billy** 20:28 Oh, that's so cool that you did that, at Datadog, though. Not sure.
**Nacho Bonafonte** 20:33 Yeah, I wrote all that, project in the, in the, in the testing one that… But this functionality, and they reuse some of this for…
**billy** 20:45 Bye.
**Nacho Bonafonte** 20:46 for the RAM product also. So, okay, yeah, next.
**billy** 20:50 Yeah, that's incredible And then these other two are just, just, you know, issues. I… I have, like, some, draft, branches for these features already, but there's already kind of a lot of open PRs, so I just want to just keep this here in case anyone wants to take a look. So, for this one, there's, like, hang, jitter, and A&R.
Hang is, like, pretty obvious. Jitter's, like, Like, if over a period of time, the main thread is busy for, like.
50% of the time, for example, as opposed to being busy the entire time.
And then A&R is, like, a hang that's, like, longer, basically.
And you want to report it while the hang is still going on. So, like, in hang, you report it after it's over. In A&R, it's like, if it's busy for 5 seconds or something, then you want to, like, capture that immediately and save it to disk the same way you would for a crash, because the app is likely to crash. And then you can, then you can pull it back from the local file and offline strategy, like, the next time. So, I was, like, working on this, I'll just PR this after, you know, the dust settles, because there's kind of a lot going on.
**Nacho Bonafonte** 22:03 This is cool.
**billy** 22:05 Cool, thanks.
**Nacho Bonafonte** 22:06 How, how do you… Yeah, if it's hung, how… Are you able to make it?
work. That, that, that, that would be fun to check. Yeah, great, great idea. Also, have you thought about reporting Memory… Notifications from the system, like memory high, that…
**billy** 22:28 on the system?
**Nacho Bonafonte** 22:29 I don't know if we have something like that. Just think that it will be useful, because some… usually the… the… just some killing your app because you are consuming too much memory.
He's… he's… Oh, it's something that… you cannot… easily check, I don't know if the metric It now reports that with a crisis, if it was a memory.
Too high. But… but if not, at least reporting When there is a memory pressure event or notification from the system?
could be also useful. Maybe, I don't know, for… Matches with any of these, but that's also a nice feature.
At least if you…
**billy** 23:13 really cool.
**Nacho Bonafonte** 23:13 If you see that Europe died, or Europe…
**billy** 23:17 Yes.
**Nacho Bonafonte** 23:19 Something happened, at least you know that there was a memory notification that reached to your app.
Maybe you are not fast enough to say that, right?
Maybe you are not, but… Yeah, maybe, or even for putting into the KS crash, maybe?
some that could… If you are fast enough and you don't reserve too much memory too fast, maybe that can be… A clue of something happening.
Yeah.
**billy** 23:50 look into that. Yeah, that's a really good point, because I only added the attributes, which Maybe it's… But it's, like, not as useful, because, like.
You know, yeah, you want to be notified when, you know, these things happen.
And there might not be events, like, yeah. That's a good… okay, I'll think about that.
**Nacho Bonafonte** 24:10 Yeah, there is… But there is, yeah, there is this notification from the system, but there is also, A Darwin thing?
No, there is a source.
like, Do you know from GCD, make sure… something? When you make things that, you know, it, makes… memory source? I don't remember the name of that, but I think it can also notify you when memory's getting very high.
But I don't… I'm not sure if it's exactly the same thing that moves the notification.
But yeah, there is also, like the, yeah, like… Yeah, it's… it's in the ZCC, framework, I think, like.
make, like, the make read source or something like that, but for memory, instead for, sockets, for example. There is something for memory also, which… things there.
**billy** 25:15 Okay, yeah, I'll probably slack you for some of these, details. Yeah, this sounds really interesting. I'd be willing to do this, yeah.
**Nacho Bonafonte** 25:25 Great.
**billy** 25:25 Okay.
**Nacho Bonafonte** 25:27 And the next one…
**billy** 25:30 Yeah, this is, yeah, this is all ref… This is pretty straightforward. Yeah, back off, retrie's jitter. I noticed, like, it was kind of hard to set this up before, so… settings and some convenience things, And if there's, like, other export strategies that you guys are, like, fans of, like.
Like, AWS has, like, their fancy, like, adaptive retry method.
We can… we can add that here as a follow-up.
I don't know, there's, like, other stuff, too. Just, just, like, comment on that thread if you, If you, like, want other stuff, you know, captured.
**Nacho Bonafonte** 26:06 This is your… Yeah, okay, using… oh, you're using Combine for it?
**billy** 26:15 Huh?
**Nacho Bonafonte** 26:15 Okay.
Yeah, so, yeah, this is your peer, okay. Yeah, that, that's, that's… I, I, I was thinking, yeah, just random thinking, again, sorry, with… Maybe there is something in… in… there is an Apple repository, I think it's… the name is Swift Algorithms?
That maybe has… Swift algorithms?
I probably am pronouncing very bad.
**billy** 26:44 Sorry, can you hear that? Write that down. Swift.
**Nacho Bonafonte** 26:50 Yeah, it's, like, some algorithms that… that, yeah, Apple provides in a… in a different repository, because, not… Floating, the standard library. But they have some… Nice algorithms there for… but then maybe they have something for backup, or… or retries, or jittering with… with timing, because they have some events, like… like some… some, methods like that in that library, so maybe there is something there that can help you.
With a proven solution for those things. I don't know. I have not checked specifically for this, but if you have some… Yeah, complex, complex algorithms, like, yeah, standard algorithms that are usually used for Some of these things, like… yeah, like repetition, or the coupling, or things like that, there are many, many there. Maybe… have something useful there. It will imply having another import, but… It's not a very big import, I would say.
**billy** 27:53 Okay, yeah, Swift algorithms, right? Okay, I'm looking at it right now. I'll…
**Nacho Bonafonte** 27:58 Okay, they have some cool algorithms, to be honest, for maybe some of these uses. I don't… maybe not for this, but yeah.
Here's that.
**Vladimir Kukuhkin** 28:09 It is worth also checking not just Swift algorithms, but Swift async algorithms?
Oh, okay. I technically should know, if we have a null greeting for jitter, exponential, backhaul for a trice. I can check what we recommend for the server side. I think that might be very relevant.
**Nacho Bonafonte** 28:31 Okay.
**billy** 28:31 Okay. Great.
Bye, thanks.
**Nacho Bonafonte** 28:33 Yeah, I didn't know you had… you had an async version of the same, like, different repositories, yeah, great.
Yeah, I remember reading something similar to this kind of methods.
Long time ago. So, yeah.
Okay, so… These are all the issues, I think.
That we have open, yeah, this is the last one. And about the PRs… I am… this… these are the peers from the oldest one to the newest one.
So yeah, we have this one… About the, yeah, include trace context, but it's… this is the one that's… Still missing the clap from the… from the creator, and he's not answering.
I think everyone has approved, has commented, but he's not anymore around.
You guys don't know. Maybe… I can repeat this exact message.
I don't know.
Oh, mo… Okay, I don't know. This has been here for a long time already.
Okay, next one, support for metric kit. Yeah, I think that… Yeah, It was quite interesting. There was… there was some feedback that meant that he had to rework some of it.
And it's still in the works.
Right? If you have any other feedback, comments about the PSA moving, yes, please.
talk.
I am just talking randomly here.
Okay, here is the other, yeah, metrics, make metric data and point data in the analyzers public. This has been approved by, Vishwan.
Ben had a comment here, so, I didn't want to merge until then, Give his explicit approval here.
**Ben Joseph** 30:52 I was on there.
**Nacho Bonafonte** 30:54 So, yeah, if… or if you give your approval already, you just forgot I can merge automatically, because it's approved, so… Eve.
**Ben Joseph** 31:04 Yeah, I looked on that, right?
**Nacho Bonafonte** 31:06 Okay, yeah, great.
So I can merge that when it happens.
for the other record navigations, I'll please draw… What's this missing?
This is Billy's PR. It has some feedback, right?
**billy** 31:25 Percy.
**Nacho Bonafonte** 31:25 It was a really interesting one.
**billy** 31:28 Thanks. Robert caught a regression in the last revision, so I have to fix that.
I think there's just one outstanding issue.
Oh, thanks.
**Nacho Bonafonte** 31:43 Yeah.
So, yeah, I think, yeah, I would like to wait for… People who comment, to just feel, okay with it.
In order to merge, but yeah, most of the feedback so far is very good, so, yeah. And being, like, in experimental mode, I think that just… Explains to the users what they can expect.
And… and… So, test it and think if it can be already useful, or just support plugs, which, yeah, I think it's… That's great. Okay, yeah, there was… no, no conflicts. No, there was another with conflicts, I think.
Okay, attributions for the Bite Beta, so from billy, this has… all the approvals already, right? Because this one has approved 3… Late after I… Okay, yes.
I think so.
Yeah, and also, Robert, yeah, great. So I think we can merge this. Oh, no, we cannot merge this because we have a conflict, Billy.
**billy** 33:01 That's okay.
**Nacho Bonafonte** 33:03 Probably something… Maybe the project one?
All these have merge conflicts, probably from a previous PR from you.
Because…
**billy** 33:15 Okay.
**Nacho Bonafonte** 33:15 I think you changed the Hacker's News demo?
And maybe other, yeah, probably something simple. Whenever that's fixed, Whenever that's fixed… I don't know, I will add everything.
Yo.
It will merge, okay.
**billy** 33:41 Okay.
Thank you.
**Nacho Bonafonte** 33:45 For the next one… Yeah, so the app's own telemetry and Hacker News demo.
Yeah, no reviews so far.
Yeah, I, I… I think I asked… God.
To co-pilot, do you… do you… Do you find value in Copilot reviews?
**billy** 34:10 Yeah, it's super helpful. You can just, like, if you have, like, permission, it'd be good to just enable it for, like.
you know, in general as well, I think it's… I think it's useful. I didn't put too much effort into, like, the nitty-ditty, like, gritty, like, the details of, this one, and Copilot helped me, Because it's just, like, the demo app, so, yeah, Copilot found a bunch of stuff that was helpful.
But, for people, like, reviewing this, yeah, I think this PR is super helpful, because, like.
like, you know, once you see the telemetries, and I've been like.
attaching, like, screen recordings captured by, like, Rebel.
So, in the future, like, if we ever update the telemetries.
You can just, like, look at the screen recording, and you can see the telemetry's come in.
In the recordings, like, you know, just so it's easier to review.
**Nacho Bonafonte** 35:05 Okay.
Yeah, you have also conflicts now, I think some of your… I think you are conflicting with yourself.
So… Okay, yeah, another, flag recovered class context and catchy heat.
cache per key? I think that was an issue you opened, right, Billy? In the project?
**billy** 35:29 Yeah, he was, yeah, nice enough to, take a stab at it. I haven't taken too close a look at it. I think it… needs some, rework. I think, the one feedback that I left was, maybe for, like.
recovered events, maybe they should have a different event name, like, it's a little too confusing for people that, like, want to aggregate You know, on, you know, crashes per session, for example, and then some of them, like.
Are in the wrong session, like, it might be better just to fix that at the event level.
Rather than, like, you know, inside the attributes.
That's, that's kind of my only halibule.
Idea.
**Nacho Bonafonte** 36:12 Yeah, there are…
**billy** 36:13 Same, yeah.
**Nacho Bonafonte** 36:14 Yeah, that's some changes here, but yeah, yeah, people is actively reviewing. Thanks for that.
apply log limits to attributes that log record processors. That… this is the… One you mentioned before?
**billy** 36:31 Yeah, it's just, you know, just checks for the, configured, log limit.
Yeah.
**Nacho Bonafonte** 36:41 Okay, yeah, still no reviews.
I will ask, yeah.
Yeah, per… And the last one… Record one terminal exporter metric, outcome per attempt, yeah, this is a new… One… But I think, yeah, this one already approved.
ECs… Okay.
So we were reporting two failures here.
That was the point?
**billy** 37:27 I haven't seen this one yet, but I think Ben reviewed it? Yeah. Aran reviewed it.
**Nacho Bonafonte** 37:33 Yeah, this one, this one, already reviewed, yeah.
Yeah, great.
So, yeah.
I will, yeah, let you review if you want. If not tomorrow morning, with V1 approval, I… I will… I will merge also.
Okay, this was the last… Pierre?
To take a look.
Any other topic? Any other… Thing you want to… And then…
**billy** 38:12 people.
Hey, yeah, just one more thing, like, if anyone needs to use, like, like, quad simulators provided by Rebel, like, I think I can enable it on my fork, and you can use it for free, I… I don't think I can give it to Grafana for free, but, like, if, like, Nacho and Marius and, Vishwan, if you guys need to use them, just let me know.
**Vishwan aranha** 38:38 Sure, sounds good.
**Nacho Bonafonte** 38:46 So, yeah, thanks, thanks for joining.
Any other.
**Marius Ciocanel** 38:49 I'm actually, huh?
Yeah, I have something I want to bring up. I wanted to apply for OpenTelemetry membership, and I need two sponsors. Would anyone be willing to, kind of.
Sponsor me for… for that.
True.
**Nacho Bonafonte** 39:08 True.
**Marius Ciocanel** 39:08 It basically doesn't really mean much, it's just… I'm part of the OpenTelemetry Cool.
**Nacho Bonafonte** 39:16 That's right.
**Marius Ciocanel** 39:17 So…
**Nacho Bonafonte** 39:17 Yeah. I think I need pictures.
Okay, yeah, ping me, and… Yeah, Billy offered also, so yeah, you can ping me and Billy.
Thanks.
**Marius Ciocanel** 39:29 Okay.
Thank you. We'll do that. I'll ping you guys on the slide.
**Nacho Bonafonte** 39:33 Yeah, I think this one is also offering, but you can add as many as you want, probably. Okay.
**Marius Ciocanel** 39:38 Cool, will do, will do. Thank you. Yeah, sorry, I've been super busy this week, and I'll be busy next week, but I'll try to join these.
**Nacho Bonafonte** 39:49 Great.
**Marius Ciocanel** 39:49 And try to contribute a bit more.
When I halftime.
But yeah, thanks. Thanks, guys.
**Nacho Bonafonte** 39:57 Thanks.
A fan.
**billy** 39:59 Indeed.
**Nacho Bonafonte** 40:00 weekend.
**billy** 40:00 Wait, come on.
**Nacho Bonafonte** 40:01 As soon as we talk.
**billy** 40:03 Thank you, bye.
**Marius Ciocanel** 40:06 Take care.
Hey.
**Vladimir Kukuhkin** 40:08 volume.
