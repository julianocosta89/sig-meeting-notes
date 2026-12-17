SIG: JavaScript SIG
Date: 2026-12-16
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trent Mick** 01:10 Welcome to the Elastic Only Hotel JSIG.
**David Luna Bistuer** 01:15 Yeah.
**Trent Mick** 01:18 Let's talk about internal secrets.
But wait, it's recorded.
YouTube.
**David Luna Bistuer** 01:26 You sure no one else is going to show up?
**Trent Mick** 01:30 Marc said on the side that his laptop crashed, so he's coming. Jamie said she might be late, so… There will be a party.
Party is delayed.
Wait a second.
Oh, Marc had had a, a question in the draft, but… er, in the agenda, but that was answered separately, so I guess he removed it.
Hello?
**David Luna Bistuer** 02:03 I'm gonna do.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 02:03 Hello.
**Trent Mick** 02:06 Oh, hey, there are people.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 02:17 Everybody ready for the last meeting of the year?
**Trent Mick** 02:23 Yeah… I see they're actively canceled, excellent. I'll be off anyways.
I just stopped singing, because I saw other people running.
**Jamie Danielson** 02:55 Did you get it in the recording, I hope?
**Trent Mick** 02:59 Amazing.
**Jamie Danielson** 03:01 Someone…
**Trent Mick** 03:01 No, I didn'.
**Jamie Danielson** 03:02 It's a repeat of the…
**Trent Mick** 03:03 The video, which is Trent.
**Jamie Danielson** 03:05 Singing didn't.
**Trent Mick** 03:06 completely muted.
Okay.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 03:14 I added on the notes, like, Meetings, just in case somebody shows up in the next two weeks.
**Jamie Danielson** 03:22 Oh, yeah, that's a good idea.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 03:27 Because, yeah, if people just, like, subscribed it and copy, they would not see that it got canceled, but yeah.
**Jamie Danielson** 03:33 Yeah, that's what I do.
Virtually.
**Trent Mick** 03:38 You have a copy too, otherwise… How else do you do it? You have 7,000.
OpenTelemetry things on your calendar, I can't see that, so…
**Jamie Danielson** 03:46 Like, I think you can subscribe to the Google group, which I think will just make the one thing show up, I think.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 03:53 So, I was gonna say… maybe don't try to do this now. We are considering just using the LFX.
Because then on LFX, you can actually subscribe to the meeting, so this way, because we have to keep syncing, like, the Google Calendar and the thing when people keep wanting to switch, so we are considering just using the LFX, so you have to just go to the LFX calendar, subscribe to the meetings that you want to.
**Trent Mick** 04:19 Which is a Google Calendar, or is that a thing exported by the Zoom meeting setups in Office?
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 04:25 You can pick. So, for example, the ones that I'm subscribed with, I'm using Google Calendar.
**Trent Mick** 04:34 Gotcha.
We're broken without you, Marc, so we waited.
**Marc Pichler (Dynatrace)** 04:43 I, About to share my screen, but my laptop is very slow right now, I'm not sure.
**Trent Mick** 04:51 I'll do the… I'll do the sharing, you don't need to…
**Marc Pichler (Dynatrace)** 04:53 Thank you.
**Trent Mick** 04:54 Yeah, huh?
Okay, you'd had the agenda item, but you removed that, I guess, because you guys sorted it out in Slack.
**Marc Pichler (Dynatrace)** 05:03 Yeah, exactly.
**Trent Mick** 05:04 Okay, sounds great. Okay, I… Was playing with a… Oh, here we go.
with a PR to re-implement instrumentation HTTP using diagnostic channels.
It's… So it's… it's incomplete to start there. I… I put XXX comments all over the place when I'm incomplete of something, so it's in draft. So this is not something anyone needs to jump on, but, I did have some questions about it.
that.
I'd like to take some time, and I don't think our agenda's too packed, so we can take a little bit of time looking at it.
So… some background first, so there was an issue opened by Dan, like, in 2020.
3 to consider doing this. Some discussion on their… I can't remember who, someone from… Splunk, they had done a partial usage of diagnostic channels in their own instrumentation. They'd mentioned that it was for performance improvement. I actually was doing some… a little bit of performance comparison, just of a… a toy HTTP server with the existing instrumentation was mine, and I really didn't see any… performance differences, and I wouldn't expect to see performance differences, actually, because diagnostic channels is low overhead, sure, but wrapping a function is pretty low overhead, too, so as long as we're not as long as, like, the instrumentation otherwise is doing basically the same thing, I didn't really expect much performance difference.
And then there is an existing PR… that also does a partial move. So this was before, we changed to the… We did the latest SDK V3, so this was still trying to support earlier versions.
So it had to… do some differences. So there's, you know, one, there's… there's a whole lot more code in there.
I… some of that might be tests, I don't know.
And it wasn't purely diagnostic channels, so what some of these other implementations do is they use a diagnostic channel for when an incoming or outgoing request starts, but then otherwise they patch the request And response objects.
patching or adding listeners, to events on them. So it's not entirely based on diagnostic channels, so that's one reason why, instead of just working on this one, I played. Also, we had, like, a hackathon a few days at work, so this is a thing I could do on the side, even though it's not, like, highest priority.
Okay, so the way that works is there are diagnostic channels from Core HTTP, in Node for both incoming and outgoing that provide enough detail.
To be able to do it. Context can work now with the latest version of the API, because, Marc you added context.attach, so that we can, change… The current context, so… context stuff mostly works. So… First question is, there are some limitations, and braking changes, so I want… I'm curious if anyone considers any of these braking.
Probably the biggest one is that Outgoing requests, where the user uses this header.
the expect 100 continue header. That header exists in HTTP so that, a request… a user making an HTTP request can tell the server, like.
let me know when I can get going, because I expect to be uploading a whole bunch of data. So it's like, if you're doing a streaming upload of a video file or something like that, this is sometimes a use case for that, where the server can say, like.
don't… don't go ahead until you get the expect 100 continue. But otherwise, the request is otherwise kind of normal. The way… Node works with that is it immediately flushes the headers for the request, otherwise it's basically… it's asynchronous sending the headers, because, And in the node internals, this… the flush of the headers is done before it sends that first diagnostic channel message, so we cannot add trace context headers.
For those particular requests.
This is the same limitation that Microtel the work for adding limited OTEL support to Core Node will have. It's the same limitation that the other implementations using diagnostic channels have that are referenced down here.
So… that's probably the biggest one.
I'm inclined, because of the benefits of this whole thing, and this is, like, the core mechanism for doing it, to say that, like, sorry, you know, it's just a limitation, and we move on. And if someone really has a strong need for that, then they can look at creating a separate HPP implementation using the older techniques.
Okay, I'll walk through this. If anyone wants to jump in, please jump in at any point.
Then other minor stuff, so, the one change in using diagnostic channels instead of wrapping, like, http.request.
Is that we are… building telemetry off the created client request object, node core's client request object, instead of… Trying to do processing on all the different request options that you can send to the function.
And that does mean that some processing and normalization has been done by Node before we can do it, so the original URL that the user uses to request the auth information has already been… that 8 options.auth that you pass into an HTTP request has already been set As an authorization header.
And so, the user who doesn't use options.auth, but manually sets the authorization header themselves, both of those look the same, so you can't distinguish. So that means when you're setting the URL.full attribute.
You can't… you can't distinguish between the two, so I'm inclined to not put the redacted colon redacted, which is what we tend to put in when user information. This is fine for SIMCOM. It says you should… put that in if you know that the user's URL included the auth information. The only must there is that you don't actually show the username and password. So, I think that's fine.
We have a whole bunch of hooks and config for the HPP instrumentation. There are two of them that operate on the request options type.
instead of the client request, which is the nodes processed version that comes later. Hopefully this isn't confusing to people, so we need to change those things. The… the existing PR right now tries to fake a request options from the normalized stuff in client requests, so that the Existing hooks that people have, these things.
probably don't need to change, but maybe do, because there's some normalized… oops, sorry, there's some normalized things, like this options.auth stuff going on, so… I'm inclined to not cheat, not do the extra processing, and just… we have a breaking change, and we move to new hooks, I've called them.
Version 2.
We can come up with different names if we wanted to for those.
And then the other thing is, Right now, sometimes when we wrap, and if part of creating a request gets a new socket from the HTTP agent.
If there are DNS requests or, requests at the… in instrumentation net that it would pick up. Sometimes those don't show up as childs, because we haven't created the span in the span context.
Until… a little bit later, when the diagnostic channel message comes after… after this socket has been requested. So, there could be some changes in child behavior there, but I don't think we… we promise any of that kind of stuff, so… But, you know, that could be considered.
Something to write up, at least, or if we consider this too much of a burden, then we… Consider not doing this.
Right. That was probably more time then.
is fair for my baby PR right now, but… One of the big benefits I'm looking forward to is we don't need… for this hackathon, I was looking at starting to rewrite exporters, because we want to… at least I want to nuke our current exporters and redo them, and one of the things I noticed in there is it needs to lazy import HTTP and HTTPS. Well, if we change these diagnostown, we don't have to worry about any of that anymore, and the exporters get a little bit easier there, so that's why I landed on doing this, so… Anyway.
Check.
**Marc Pichler (Dynatrace)** 14:13 I think, I think the, limitations are… acceptable there. I… like, the first one, I wouldn't expect to, Be not disabled to too many people, and then the… The second one is also one of those things where I see that actually as a benefit for us as well, that we don't have to, like, try to redact the whole thing.
Yeah. Anymore.
Because that's also, like, kind of error-prone and can go wrong. So eliminating that is a good thing, I think.
The hooks, I think some people have been kind of, using it against our recommendation to modify some stuff that's… getting in there, that were stopped to work, but we, I think, warn in documentation that they should not do that.
And it's also, like, not in scope for Altair to provide that sort of functionality, so I think that's also fine.
Yeah, and for the last one, I think the, parenting thing, that's… that's also fine. Samcom-wise, I think the… Requirement is that the span starts when the… Request headers are sent, or something like that?
**Trent Mick** 15:48 program.
**Marc Pichler (Dynatrace)** 15:49 Maybe I'm… Misremembering that, but… I guess with this new, with the new timing of when the span starts, we're actually closer to SAMCOM.
And we went before.
**Trent Mick** 16:05 Yep, okay.
Well, yeah, I don't know, but the O should start sometime before the first request by December.
**Marc Pichler (Dynatrace)** 16:12 Okay. Yeah, that's a bit, more broad, so… We're still starting, sometimes.
**Trent Mick** 16:19 This may or may not include connection time, so… so that's fine. So that's… connection time is kind of that socket stuff.
Going on, the net ones, not the DNAS, but yeah, okay.
Okay, cool, thank you.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 16:32 the name, like, yeah, the, just the needs on the name, like, having two, because if I want to use NIC without the one, and with, like, the… with the one and the two, it's like, that is not clear for me why I should be using one or the other. So if, like, your new ones is because they use client requests, add something about that on the name, like, ignore outgoing requests.
from Kylum Crest, with Kylum Crest, I don't know what is the right word here, but put something that makes it why you should be using that one.
**Trent Mick** 17:01 Yep.
Yeah. I definitely wanted new ones, because that allows, us to put deprecated on the old ones and not totally break. The way I had it right now, it'll give a warning if… These old ones are passed in, and we could… Do a migration process there, so people aren't…
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 17:17 Yeah, yeah, okay.
**Trent Mick** 17:18 Cool.
I did have a question, but I'll ask you later, Mark, on that. Right now, I'm using context.attached, but I'm not.
Disposing the token.
Notice in the Microtel implementation, it actually doesn't use the… the async local storage method that's being used by context to attach. They just use with scope, and then it's just, like, at the end of the HTTP request, that's… that local storage goes away anyway, so it doesn't matter.
That, so I'm curious if I'm looking at a memory leak there or not.
**Marc Pichler (Dynatrace)** 17:56 Yeah, I had, briefly looked at it earlier, and I'm also not sure, so you might have to play around with it. Okay.
**Trent Mick** 18:04 Yeah, I was doing… not exactly a torture test, but I was doing a thing where I run it for… like, 30,000 requests, and I didn't see memory climbing crazily, so… but it could be that I just didn't notice, because I haven't done it long enough, but… okay.
**Marc Pichler (Dynatrace)** 18:17 My gut feeling is that it's… probably fine, but I can't tell you for sure.
**Trent Mick** 18:26 Great, thanks.
So I'll keep moving forward on that one. I have to finish metrics.
But otherwise… oh, and then a couple of recent changes broke me, too. There was a… instrumentation HPT change for BUN, that, anyway, it's… its tests broke me, because it's making assumptions on the type of instrumentation.
Okay, Pranav… Can't be here.
But… He was asking for some reviews.
As are a lot of people.
If he has… Oh, this is actually not passing CodeCov.
**Marc Pichler (Dynatrace)** 19:10 I think this is, He mentioned it in the last comment here.
**Trent Mick** 19:23 Yeah, I'm often not worried about failing code cuts, so… yeah, I'm gonna consider that a blocker. And if Jackson's given approval on that one, I think we're good to go as he a code owner?
I thought so.
**Marc Pichler (Dynatrace)** 19:36 I think he's, yeah. He's also an approver, so… Guidance review, Easy enough to get that merged.
**Trent Mick** 19:50 Okay, likewise.
Yeah, it looks like the Gen AI-related instrumentation stuff is, like, getting reviewed from a number of people, so… I'm generally cool on just merging those ones after they've had their reviews in passing, so… Okay.
**Marc Pichler (Dynatrace)** 20:05 I clicked it last.
the last two had, some open comments from either Copilot or… One of the reviewers.
So I wasn't, ready to merge that yet.
**Trent Mick** 20:23 Okay, you'd been looking.
**Marc Pichler (Dynatrace)** 20:25 I have not looked into it too deeply, so once they're approved, I just give it usually a quick look if nothing has been added to the PR that shouldn't be there, and I merge it.
Right, usually the, the comments being reserved helps with that, because then I… I'm sure that everybody's things have been addressed.
**Hector Hernandez** 20:52 Yeah, I can take a look at these 3PRs as well.
To make sure that we have more eyes on it.
**Marc Pichler (Dynatrace)** 20:58 Thank you.
**Trent Mick** 20:59 Okay.
Okay, cool.
Matt, you still here? I saw you here earlier.
**Matt Wear** 21:08 Yeah. I'm hearing.
Yeah, so I've been adding declarative config to, libraries in Contrib, and, Found another thing that we're missing, and, These are structured getters, basically getters for, like, YAML nodes out of, like, a map, or, like, a list of maps.
And, I ran into this in the Winston instrumentation. There's, like, a severity mapping,
**Trent Mick** 21:38 Oh, you're right, yeah.
**Matt Wear** 21:39 Code.
So, so yeah, I added this, I feel like… I'm… I would definitely like feedback on the names. Like, these are… these are the… I went with the Java names, but I feel like they could maybe be better just saying, like, git mapping, git mapping array, maybe, might… be a little more obvious, but, But the functionality we definitely need.
**Trent Mick** 22:13 It's just returning config properties, right? So, like, a mapping from string to unknown?
**Matt Wear** 22:19 Yes.
**Trent Mick** 22:21 Or a setting that… okay.
Sure, I can take a look.
**Matt Wear** 22:32 Cool, and if anybody wants to review any Contrib PRs, I've just been kind of slowly trickling in ones that update,
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 22:39 Yeah, I think I've been reviewing a couple of them, and I think one of them already emerged, but yeah, I think they're looking great.
**Matt Wear** 22:47 Yeah, yeah, I think I reviewed a couple and merged a couple, actually.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 22:50 Yeah.
**Matt Wear** 22:50 So, thank you.
I am.
I put up a few more yesterday.
**Trent Mick** 22:58 Well, I have totally hit.
capacity until the new year, I think, so… Much help on reviewing stuff, yeah, unfortunately.
**Matt Wear** 23:07 It's a… It's all good.
I'm just trying to kind of keep… keep that alive, because there is quite a bit of instrumentation that needs to be updated, but… I understand people have… Have lives, and holidays, and all that, too.
**Trent Mick** 23:24 Oh, APRs. No, it's under 100, though. That's Zoom revenue, right?
Yeah. Closing a lot of stuff.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 23:30 And normally, I also look at the issue, because we have the pull request dashboard for both of them, so I… I try to get to the… The people that have been also waiting the longest.
**Trent Mick** 23:41 Oh, there are two that came in the last two minutes, great.
Oh, man.
If anyone knows any, like, JavaScript GraphQL experts that really would like to spend a lot of time in Hotel, then they would be great to recruit, because… I'm not a GraphQL guy.
Okay, sorry, off topic.
Brilliant.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 24:10 Yeah, just… bug fixes, I'll call. So yeah, I've been putting a bunch in there, so I appreciate the reviews on… Try to keep very, like, contained, too.
small fixes per PR, so it's easy to review.
**Trent Mick** 24:26 Are we gonna do release today, did you think?
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 24:30 whatever, when you guys tell me they're ready, I can merge that one.
**Trent Mick** 24:34 I presume you're… it's the end of your day, Marc, right? So…
**Marc Pichler (Dynatrace)** 24:38 Yeah, it's the end of May, but, yeah, if you could drive it, I would appreciate it. I will check back, later today to, approve things, if things need approval, but, yeah.
**Trent Mick** 24:52 So at least core, but we don't… Have to get a contrib release, right?
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 24:57 Another one is just core.
**Trent Mick** 24:59 Yeah, okay, okay, cool.
**Marc Pichler (Dynatrace)** 25:02 I'm… we should probably try to get a contributor release out as well, because we're gonna do a feature release in the core repo, I guess. We have a bunch of features as well.
Currently on main.
**Trent Mick** 25:19 On contributing, or in… Oh yeah, feature, yeah, okay, I gotcha.
**Marc Pichler (Dynatrace)** 25:23 Yeah, there's some new features, it's the tracer configurator support, and… Trust me, let's pushing that before.
I've not, had time to look into that PR.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 25:43 Yeah, it was just created maybe, like, 1 or 2 hours ago or something?
**Trent Mick** 25:50 I need shit. Oh, is he gonna want… It's too late to rush it in, I guess, right?
The start node SDK wants access to the, T, the Lambda folks were considering wanting access to setting the context manager as well.
Which… Start node SDK.
Intentionally dropped to start from the options that you could pass in.
As opposed to Node SDK, but then immediately, like, days later, they were wanted, which I thought was kind of funny, but anyway.
**Marc Pichler (Dynatrace)** 26:22 Has the, is that actually needed now? I…
**Trent Mick** 26:26 It wasn't clear…
**Marc Pichler (Dynatrace)** 26:27 shoes.
**Trent Mick** 26:28 He said that… he had said that that would work. It wasn't the… so the debate was… so he was trying to support the existing options that existed for Lambda users, and maybe you've read the issue, so you know this already.
And I challenged saying, like, do you actually need it?
Or is it just vestigial?
And he said it could be just historical, but he wasn't. And then he jumped on my offering, saying that we could just plummet through. I mean, we could plummet through, but…
**Marc Pichler (Dynatrace)** 26:56 I can't think so.
One of the nice things that we have with Start Node SDK is we can undo the…
**Trent Mick** 27:04 Things have been lost.
**Marc Pichler (Dynatrace)** 27:05 Made in the past, and if we… like, if there's something that actually doesn't need to be there because it doesn't serve any purpose anymore, I would love to drop it.
**Trent Mick** 27:21 Okay, so I definitely won't rush it in, and then we'll see if… they can Yeah.
This is all about applying pressure, back pressure at the right points, and hoping that things just move on, but yeah, okay.
Okay, cool. So, yeah, Marylia, we could… you and I, we could tag-team a release later? Does that work for you? Okay, cool.
Cool.
Yeah, on that note, are we… I guess we could do some triage.
To see if there are new ones that should get triaged. There is the larger discussion of, like, we're drowning.
And… what are… Like, there's not gonna be a solution, but I don't know if we could… Do better other than… Hey, everyone, spend more time in your day and do this, and, like, we all have jobs, so… We don't necessarily… people have varying amounts of time that they can devote to this.
**Marc Pichler (Dynatrace)** 28:19 like, whatever I'm doing right now is just keeping the number the same, because when I leave work and come back the next day, it will be back at the number that I started with the day before. It's like Groundhog Day.
**Trent Mick** 28:36 I remember the good old days of, like.
6 months ago, when we almost had this down to a single page, so we were just above 25.
And now we're hovering over 100.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 28:49 Yeah, to be fair, because I replied to a bunch of them, if you look at the… use the PR dashboard, the ones that They are waiting on us is around 40-something now, 40 or 50.
Because a lot of them, we're waiting for them to do something.
**Jamie Danielson** 29:05 I wonder if we also want to, like.
If there's ever something that's waiting on an author that seems stalled.
Do we occasionally go through the… again, I'm, like, adding more work to the work that I'm already not doing, right? But, like, do we occasionally go through and offer to, like, pick them up or, you know, take them over to get them over the finish line?
**Marc Pichler (Dynatrace)** 29:27 So, what I've done in the past is… And, like, last I did that in Contrib last week, is there's usually a few PRs that don't need a lot of extra work to be finished, and I just go in and push one commit to, like, get it over the finish line.
Or sometimes there's just a rebase that needs to be done, so a rebase is a proven merge.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 29:53 Yeah, I definitely have done things like that. There's just, like, simple things, and people disappear, you just, like, go in, or… otherwise, if I see that it is too much, I put a comment, like, are you still planning on working on this? And if they don't reply in, like, two weeks, I'm closing it.
**Trent Mick** 30:10 We're taking it over.
Yeah.
Depending on the thing, like, if… Depending.
**Jamie Danielson** 30:15 Yeah.
**Trent Mick** 30:16 If I want the thing.
I'll use the selfish language.
Yeah.
I mean, I, I don't… yeah.
I don't think, like, one… Idea was, if we had… nail down our focus topics. Like, that does tend to help, but, like, it's Christmas. Let's worry about this in the new year, and we just got the release out.
Then that could help focus a little bit, or maybe it could help, like… you know, I would think in ideal, if you had someone whose job it wasn't this, and there were a whole bunch of incoming things, it's a prioritization issue, somewhat. I know that there are outliers, I'm like.
this isn't one of the focus topics, but it's affecting users, so… but whatever. There's, like, a decision tree on whether this is worth my time, but right now, the deluge is enough, at least for me, that I don't even have time to look at these things to go through a decision tree on, do I spend time on this issue, but… Yeah, I don't know.
Ideally, there would be… kind of… Yeah, we see your issue, we've read the first half of it, or just the amount of a lot of time and space that you're allowed to convince me that this is worth.
Some time, and then… Triage that thing, and then if it doesn't get looked at, then sorry, this is… You know, time limited.
**Jamie Danielson** 31:34 That is, like, the hardest thing, I think. Like, I'm thinking, like, there's a few where I'm like, okay, I'm gonna sit down and go through a few PRs, and some of them are relatively straightforward. Maybe you have a suggestion or whatever, and, like, okay, either that's a knit, or once you make this change, then we're probably good.
And then there's some that I'll start reviewing, and once it starts getting a little bit, like, deeper, whether it's, like.
several changes, or if something's, like, wrong, then I… do the not-great thing of, I'll look at this again later, right? And so, in that case, I haven't even acknowledged fully that I started looking at it, and so it seems like it's sitting there, because it is, you know, as far as the other person is concerned.
I wonder if there's… Is that useful, I guess, from someone who's submitted a PR if I… if I'm reviewing it, and I start reviewing it, and I get… sometimes it's, like, obvious, like, hey, here's a few things at a quick glance, and I'll come back to it later.
But if I… don't have… full time at that moment to go into it. Is it still useful for me to say.
hey, I've started reviewing this, here's a few things that I'm… you know, need to look more into. Is that helpful as an end user, or is it the same as me not saying anything? I'm not really sure.
**Trent Mick** 32:53 I don't know. For me, if I… I… I've gotten to the point where I… if I don't know that I'm… If I know I'm probably not going to come back to it, I don't want to start engaging on the thing, because then it feels like the process of this period moving forward will other maintainers coming through, oh, Trent's comment on this one, so Trent's gonna do it, so they don't even look at it, even though they might have been more likely to spend time and see it through. So yeah, I don't know. If I'm not going to see it through, I don't want to engage. Go ahead, Marylia, sorry.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 33:23 I was gonna say, like, it really depends, like, on how is the communication between, like, maintainers, because here it feels like if somebody engaged know what else is looking. I have other repos that sometimes they're, like, really long PRs. So, I sometimes start, and I'm like, oh, I have to stop, and I comment like, this is where I stopped. Sometimes the next maintainer come and continue from there forward. So, we have things happening like this in other repos that are helpful. We just have, like.
the communication is great, like, you'll know that, like, if I upload it, like, I stop it here, I'm open to other people coming and help me out.
**Jamie Danielson** 34:00 That's true. So even if, like, so I don't remember which PR it was yesterday. Yesterday, I was going through one for a little while, and… there was, like, quite a few things that I… had questions on or wanted to change. Maybe it's useful to… Like, maybe put a couple of little comments in there with questions, and then as, like, the main comment.
you know.
I've only reviewed part of this, I've put some questions on there, but open to other maintainers or someone else to come in and take a look, because I haven't finished a review or something like that could be useful.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 34:34 Yeah, like, the message is clear, that is, like, I'm still looking for more feedback on this PR. I think it already gives the contributor, like, hey, at least I got some reply here, someone is starting to look, and things like that.
**Jamie Danielson** 34:47 Yeah, yeah, because I feel like I do know, in general, and I guess it's related to kind of, like, what Trent mentioned there, is I do find it useful if, say you're skimming through a few PRs, seeing whatever the latest status is, like, that's where the PR dashboard is obviously really super helpful, too, but, like, when you're able to open a PR and there's some stuff already going on.
Being able to have some kind of update, whether it's, like, you who's been reviewing it, or as the author.
you know, like… like, there was one, like, the tiny one, for example, that I just did, Marylia, that you had suggestions on, I applied the suggestions, and then I put a comment in there, like, okay, I've applied your suggestions.
even something like that, I think, is useful to you as a reviewer, because you're like, okay, it's ready for another look. Otherwise, you might not know if all the work is done.
But then, I guess, similarly, if we leave suggestions, even… If something's been sitting for a little bit, if we go in and say… you know, there are still some open questions on here, and I'd like someone else to take a look. Just signaling to other people that it's helpful to have more eyes on it.
Communication.
In other words, that's what you're saying.
Yeah.
Otherwise, right now, I think my general focus is, like, how we have in the one list, which is… if it's a focus topic, those are top priorities, along with fixes. If I see, like, a feature PR, that isn't to my knowledge, like, a top priority. I do… Skip over those in favor of fixes, probably.
But even saying that on there might be useful, of, hey, I don't have time to look at this right now.
But it's on the radar.
**Marc Pichler (Dynatrace)** 36:29 One of the… one of the things that I noticed when doing that, because I tried that for a while, is that I ended up on a lot of PRs that I was then expected to actually finish where I ran out of time.
And I've kind of started using the… list of PRs that I posted reviews on that are not merged yet, that's kind of a short list of things to get back to. So… I actually finish things before I start reviewing new stuff.
It's difficult to strike the balance between like, letting everybody know on all the PRs, and actually finishing stuff as well.
**Trent Mick** 37:20 I've tried.
**Jamie Danielson** 37:20 Finding that balance of being helpful without accidentally taking on so much more work yourself than you're able to… Uphold. Sorry, Trent.
**Trent Mick** 37:30 No, I've tried to do the same. Like, I say I have a bandwidth for N things at a time, and so I'm not going to engage with more than n until I close some of those, but… I mean, my system for that is failing, too, when I get busy with other stuff. I don't even look at… I look at zero of those things for a week, so I gotta come back.
Yeah.
Yeah, it's hard.
Okay.
Not gonna get answers here, but some discussion. So let's, see if they're gonna need to triage, and then maybe we'll end at that point.
Oof.
**Marc Pichler (Dynatrace)** 38:07 This, I… I think I had looked at the PR for this, one that's linked here.
**Trent Mick** 38:17 Which one, the open one?
**Marc Pichler (Dynatrace)** 38:19 Yeah, I think that one… Ugh.
**Trent Mick** 38:22 Oh, I…
**Marc Pichler (Dynatrace)** 38:22 It's the require thing?
**Trent Mick** 38:25 We discussed this briefly, right?
**Marc Pichler (Dynatrace)** 38:29 Yeah, I was looking over it, and I tried, Finding a better way to do it.
But I was not able to find a better way,
**Trent Mick** 38:41 This is about the lazy import of… through different…
**Marc Pichler (Dynatrace)** 38:46 I think…
**Trent Mick** 38:47 Yeah, the throw your hands up way is to re-implement.
**Marc Pichler (Dynatrace)** 38:50 Yeah.
**Trent Mick** 38:51 gRPC.js for our usage, so we don't actually use that language.
**Marc Pichler (Dynatrace)** 38:55 is probably not at all gonna add a lot of, attack services if we try to implement gRPC.
book, Yeah.
**Trent Mick** 39:10 We could bundle gRPGRPCJS and use our own private version.
Like, basically namespaced version that…
**Marc Pichler (Dynatrace)** 39:17 Yeah.
**Trent Mick** 39:18 Won't conflict with user usage.
**Marc Pichler (Dynatrace)** 39:20 One of the problems with that is, I think the public API for… the gRPC exporters, since… for a very long time, accepts, gRPC They're, like, pipes from the package.
**Trent Mick** 39:40 TypeScript, though, it's just a shape, so we could have a namespace version.
**Marc Pichler (Dynatrace)** 39:43 Yeah.
**Trent Mick** 39:43 Things, and they'll match.
**Marc Pichler (Dynatrace)** 39:45 It… it is just a shape, but these are actually classes, I think.
Which…
**Trent Mick** 39:54 Which is…
**Marc Pichler (Dynatrace)** 39:54 We're basically…
**Trent Mick** 39:55 Members and stuff, or…
**Marc Pichler (Dynatrace)** 39:57 I haven't checked, but I wouldn't be surprised.
That's a thing that we ran into when we were… we didn't have a caret dependency on gRPC.
Where we would pin the dependency, and then… people would use a newer version of gRPC in their app, and they would try to do something with it, and then it would not be assignable anymore. So now that we have the CAD dependency, it just resorts to the newest one, and it resolves that issue.
If we were to bundle it, we… Might still want to… Keep the other types, but then that also might not work.
I don't know if… There's so many moving parts.
That I am scared of touching this.
**Trent Mick** 40:56 is… Okay.
I'd have to re-look and reload this information. Is there a workaround that we can give for this, and a potential Better answer is… Newly rewritten exporters, if that becomes one of the focus topics, we'll try to avoid.
these issues, if it's possible. I'm not sure about the lazy loading requirement, but maybe about not having exposed types that are the JRPCJS types.
Dunno.
**Marc Pichler (Dynatrace)** 41:29 I wonder if… No, no.
I wonder if we can provide some… configs for the different bundlers to say, use this if you're using, Using Rollup or, whatever you're using.
Because one of the difficulties here is also, like, if we merge this, I don't know if this breaks something else.
They require being there.
If that messes with any of the other… tooling.
**Trent Mick** 42:38 I didn't like the answers either.
Okay, well, I'm not gonna get started.
**Marc Pichler (Dynatrace)** 42:50 that we could… one of the things that we could do is we could go back to that package being, Common shares only.
So only the gRPC exporters are common.js, or the part that actually… lazy requires things, so that would be gRPC exporter base.
**Trent Mick** 43:16 Is that solvent?
**Marc Pichler (Dynatrace)** 43:19 That's what we have.
**Trent Mick** 43:20 Bundlers know what to do when they run into them.
**Marc Pichler (Dynatrace)** 43:24 I think they did… because before, this used to work.
I think this is not something that, was a problem always.
You would have to tell Rollup to also include that, but that was a generally accepted workaround for this sort of thing.
**Trent Mick** 43:45 Right, to manually configure your bundlers for any lazily loaded things that I can't pick up.
**Marc Pichler (Dynatrace)** 43:49 Yeah, it… so, I think with Rollup, what happened was you could… What it would do by default is it would warn you that it just inlined, or, like, that it pulled that package in.
Because it's, like, kind of lazily required somewhere.
And people were worried about that warning, so what they were doing is they would, like, make that library external, and it would make, like, a separate bundle for gRPC, so that you can also actually instrument it later.
Which was another thing, so it would still… it would be two bundles, essentially, one for gRPC and, One for,
**Trent Mick** 44:38 Hotel.
Or the end.
**Marc Pichler (Dynatrace)** 44:39 folder there.
**Trent Mick** 44:50 Okay.
Same problem.
**Marc Pichler (Dynatrace)** 44:54 It's.
**Trent Mick** 44:54 So, the usual process here is remove triage and add a priority?
**Marc Pichler (Dynatrace)** 44:59 Yeah, I would say this is a P1.
Because it actually breaks people's bills.
And probably, blocks them from upgrading to… 3doodle.
**Trent Mick** 45:17 Okay.
And triage, what do you remember?
Or triage… I don't even know these things. Triage accepted.
**Marc Pichler (Dynatrace)** 45:28 This is for future…
**Trent Mick** 45:30 Okay.
**Marc Pichler (Dynatrace)** 45:31 one of the things that I had intended we do at some point.
-Oh.
**Trent Mick** 45:38 Okay.
That was the only one for core.
Trib.
Has anyone ever looked into the internals of Prisma? Scares the Jesus out of me.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 46:16 Oh yeah, there's a PR. I was like, I remember seeing a PR about this, but yeah, there's a PR about this.
**Trent Mick** 46:20 Is that from the same person?
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 46:21 Yeah, because, yeah, I was like, I'll review something, because I remember writing comments on something, so yeah.
**Trent Mick** 46:33 Okay. I mean, I'd have to take a look, but… It's just binding a callback.
Okay, so this is waiting on the user.
From a few days ago.
So, this is… Wait a second, why does this show up?
Oh, because it doesn't have priority, sorry, in the query for triaging.
So this is a P…
**Jamie Danielson** 47:12 A P2?
**Trent Mick** 47:13 2, right?
**Marc Pichler (Dynatrace)** 47:14 Incorrect.
**Trent Mick** 47:15 telemetry.
Right. And so that should be waiting on… Waiting on that. Excellent.
Still waiting for approval.
Is that because they had another… So…
**Jamie Danielson** 47:38 I wonder… this is just… so I thought… I wonder if there's an automation… so right now, we have the automation that has their, like, pull request dashboard, like, as a reminder, so-and-so, this is waiting for you.
It would be nice if that could also, like, automatically add a label, so that you could skim it in a list of… open issue… or open PRs, I mean.
But I don.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 48:01 That is why it's separated, so if you look at the PR dashboard, it does have, like, waiting on alter or waiting on reveal.
That is…
**Jamie Danielson** 48:09 No, I see it on there. I'm more meant, like, if I was just in the repo, but I'm getting more used to the PR dashboard, it's kind of nice.
**Trent Mick** 48:23 Alright.
Whoa.
I think we're good. 10 minutes left.
Anything else someone would like to discuss?
**Jamie Danielson** 48:39 I guess, just a side note, we added in the AgentsMD file, it's super minimal and mostly points to the contributing guide, the, you know, open telemetry AI guidelines, and That's basically it. And there's a SIM link for Claude to agents.
**Marc Pichler (Dynatrace)** 48:59 It makes people write their own PR descriptions, I saw.
**Jamie Danielson** 49:04 Yeah, yeah, basically, read a lot from the collector, the collector's AgentMD file.
And it has in there, like, you know, don't have the co-authored by trailer, because that fails EZCLA, but have a assisted by, so that that still shows up by default, unless you change it.
So we'll see, I guess, how that works with new PRs coming in.
**Marc Pichler (Dynatrace)** 49:32 For me, Claude… for me, Claude always complains when it has to do the, assisted by.
It comes.
**Jamie Danielson** 49:40 plain.
**Marc Pichler (Dynatrace)** 49:41 Yeah, it always goes like, actually, I want to do this, but the instructions say this, and then it puts on the assisted by.
**Jamie Danielson** 49:51 It probably, it's probably in its own, like, system prompt that, you know, always has co-authored by whatever.
**Marc Pichler (Dynatrace)** 49:57 it has it in the system prompt. It refers to it sometimes, is where I found that.
Funny sometimes.
**Jamie Danielson** 50:06 Yeah.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 50:07 Yeah, I'm also working on the more general… I guess, like, communication guideline? I still haven't figured out how to name this, because there are things that are not necessarily… like, AI-related or code of conduct violation, but it's a place that we want to point people, for example, like.
opening an issue, like, PR and immediately tagging maintainers to review. Or, like, people that are using AI to review, but they're kind of, like, almost passing as maintainers, it's happening more frequent in some other repos. So… if you see things that you should think you should be a part also of the guideline, let me know, because then I can add as examples as well.
**Jamie Danielson** 50:47 Have you seen the meme that's going around? That's like, hi, I don't want to be mean, but this is slop? It's like a little emoji.
I don't know.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 50:56 I haven't seen it.
**Jamie Danielson** 50:58 I like it, because that's always been a question in general, too, though, is like, Like, if it's not on…
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 51:05 I saw this one, Matt.
**Jamie Danielson** 51:06 Jesus.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 51:07 Now, the…
**Jamie Danielson** 51:09 contribution.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 51:10 as well, yeah, I saw that one.
Because we already have, like, the GenAI, and I don't know if… I use a lot of the saved replies that I created, because I don't have to keep thinking every time how to be nice and say the same thing 20,000 times, so I just use the save replies, because it has, like, already all the links and stuff.
**Jamie Danielson** 51:30 Yeah, that's useful.
But yeah, like, finding the… I've found it sort of interesting finding the right balance, like, before AI, right? If someone describes something or explains something in a way that you didn't understand.
there's usually more benefit of the doubt of, like, hey, you know, can you help explain it in a different way, or this and that? And then with AI, it gets trickier, because, like, if you know for sure that this was just AI-generated, and, you know, you can comment on it, but… finding the balance between, like, I want to give you the benefit of the doubt if you put effort into this thing, and you did this, and here's the way to do it, but also not take up too much of my own time, and… In addressing it, it gets tricky.
So that sounds really great. A communication guidelines or whatever, that sounds like it'll be really helpful.
**Trent Mick** 52:28 Alright, well, I'm off for a couple of weeks, so… Everyone have a good break, if you're taking time off.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 52:34 Happy holidays, everyone.
Trent, I talked to you in…
**Trent Mick** 52:39 On Slack.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 52:40 Yeah. Oh, yeah.
**Trent Mick** 52:43 Okay.
**Hector Hernandez** 52:44 Thank you.
**Trent Mick** 52:46 Bill.
**Matt Wear** 52:46 spot.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 52:47 Bye everyone.
**Marc Pichler (Dynatrace)** 52:48 True.
