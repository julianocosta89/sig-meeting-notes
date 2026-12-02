SIG: Client SIG
Date: 2026-12-01
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Jason Plumb (Splunk Inc.)** 00:38 Hey, good morning, Jared.
**Jared Freeze (Palo Alto Networks)** 00:39 Hey, how's it going?
I just realized, update, update, was not… Do you usually just copy the whole thing?
**Jason Plumb (Splunk Inc.)** 00:55 Yeah… I do.
**Jared Freeze (Palo Alto Networks)** 00:57 I got it.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:59 Guys.
**Hanson Ho** 01:01 Hello? Everybody's wearing a hat, she got a hat.
So cold inside.
**Jason Plumb (Splunk Inc.)** 01:13 Nowhere 2 for you.
**Hanson Ho** 01:18 How were y'all's Thanksgivings, or at least Thanksgiving week?
**Jared Freeze (Palo Alto Networks)** 01:23 Good.
**Jason Plumb (Splunk Inc.)** 01:25 It's pretty low-key. It's good.
**Jared Freeze (Palo Alto Networks)** 01:30 California's underwater right now, so we're just, like, on high alert, waiting for the fire to go out, basically.
**Jason Plumb (Splunk Inc.)** 01:36 Are you in LA?
How was the quake?
**Jared Freeze (Palo Alto Networks)** 01:42 Just missed it. I was actually at my mom's house, so everyone was like, oh, it's so… It's been, like, the craziest week, and then I landed at midnight last night, and now I wake up and it's flooding, so…
**Jason Plumb (Splunk Inc.)** 01:54 Awesome.
**Jared Freeze (Palo Alto Networks)** 01:54 I imagine the internet will be out shortly.
**Jason Plumb (Splunk Inc.)** 01:58 Hang in there, good luck. That sucks.
**Jared Freeze (Palo Alto Networks)** 02:00 Yeah, thanks.
**Hanson Ho** 02:09 No agenda items so far.
I basically took last week off looking at this stuff, because I was, doing other stuff, so I'm basically back where I was at the end of last week.
I figured.
Thanksgiving is a good time to… Yeah.
**Jared Freeze (Palo Alto Networks)** 02:28 Yeah, I think there was…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 02:29 Yeah, go ahead.
**Jared Freeze (Palo Alto Networks)** 02:32 No, go ahead, Martin.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 02:35 I was just gonna say, I'm just catching up after last week being gone, too.
I guess the one thing that I have on my plate is the browser moving the remaining browser attributes over, And… There is basically just waiting for that PR in the core registry to merge.
I did address some comments today, so… Hopefully. It's got a lot of approvals, I think there's just, like, some blocking comments.
So, should be, hopefully, this week.
Yeah, and I do have one… One topic, but if you have anything you want to talk about first, go ahead.
**Jason Plumb (Splunk Inc.)** 03:20 Martin, was there some chicken and egg thing with your… PRs, like, did… was there somebody from upstream that was, like.
Waiting… waiting for this other one to merge. It was like, it was unclear… to me, it was unclear which one should happen first.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:36 Yeah, I did… I did add a comment on that, so…
**Jason Plumb (Splunk Inc.)** 03:39 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:41 I don't know if it's a big deal, to be honest, because these things happen very, very quickly, next to each other, but… Yeah.
But I guess if you wanted to do it the right way.
the core should be merged first, and then we pin to that commit in RPR.
But…
**Jason Plumb (Splunk Inc.)** 04:00 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:01 Yeah.
**Jason Plumb (Splunk Inc.)** 04:02 Okay.
**Hanson Ho** 04:02 Yeah, we don't need to release publicly, which is kinda… Weird, but okay. It helps with this kind of stuff, but yeah.
Yeah, on my plate this week, it's, it's, to deprecate the, the… the ones that we want to keep, like, on, on the Android or whatever namespaces. Trying to move some of that stuff over, I'm just following what you did, basically, with browser, with the, hopefully all the… all the chicken and the egg stuff, and all the whatever procedural things you would have sorted out, and I can learn from it.
site mover advantage.
**Jason Plumb (Splunk Inc.)** 04:47 Sounds good.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:51 The one thing that I wanted to bring up is I just created an… Issued to, to add… Conventions for frustration signals.
We actually have, an issue in… request in the browser SDK to add instrumentation for this, and… We are in the process of adding that instrumentation from Grafana.
But, yeah, obviously some at conventions is something that needs to be ironed out, so…
**Hanson Ho** 05:30 I want rage taps and things like that.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:34 Yeah, it's a rage click, Let's see, alright, H-click, dead click, and error click.
Yeah.
So, I guess, I don't know, like, does this also apply to mobile? I'm guessing yes, yes.
**Hanson Ho** 05:50 In theory, whether instrumentation will be, has been built, we don't know. But yeah, I would say any form of UI interaction that you could do on a web page, I would assume you can do on a mobile page, and therefore, we should have semantic conventions that would cover both.
Especially if you don't put too much web-specific kind of metadata in there. You know, I think that would be… clear sailings. I'm like, yeah, let's do that.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:22 Yeah.
Yeah, so I did link the issue here.
I guess.
**Jason Plumb (Splunk Inc.)** 06:29 We don't have any instrumentations generating anything like that yet. I mean, we have… we have clicks.
Like, so if someone's, you know, rampage clicking or whatever, we ought to be able to determine that, but we don't have any instrumentation that does it yet.
**Hanson Ho** 06:42 Yeah, the instrumentation would probably use a heuristic or something like that, you know, some sort of, if it clicks in the same area, a number over a certain time, that would log, you know, configurable, da-da-da-da, but the shape will be the same. It's like, hey.
By our definition, this is what we assume the user to be.
**Jason Plumb (Splunk Inc.)** 07:03 But it has to be context-aware, because that could be a video game, right? So, it's like…
**Hanson Ho** 07:07 Exactly, exactly. It's, it's… different interactions, are, are, signs of frustration, or just, you know, typical use.
**Jason Plumb (Splunk Inc.)** 07:16 Yep.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:20 Did you have any requests for adding this to… No.
**Jason Plumb (Splunk Inc.)** 07:24 I, I haven't heard any.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:26 Okay.
**Hanson Ho** 07:28 I think folks are still… catching up to what they can and should record in terms of mold telemetry. So I think the instrumentation, is still very much… driven by, hey, I want this, let's add it, rather than, like, a consensus in the market saying, hey, these are good. I mean, you know, folks embrace, and other folks have ideas of, you know, what we potentially would want, but, as to codifying it in Hotel Android when there's no product manager pushing, you know, hey, customer A wants, you know, this. Really, it's… it's people proposing themselves, or… or… Something, But that shouldn't be a stop to make this, generic, because I do believe people will get to this point certain… in certain points. And therefore, we should have Spanish conventions to preemptively say, hey, I want to create this instrumentation, what should I use? Well, there it is.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:28 Yeah.
Okay.
Well, we have that instrumentation in the Grafana browser, and I saw that David, David Luna are… they have it in Elastic.
So… I don't know if there are other SDKs out there that have this, but…
**Jared Freeze (Palo Alto Networks)** 08:49 Yeah, we have a copy, too.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:50 Okay, there you go.
**Jared Freeze (Palo Alto Networks)** 08:52 So, yeah.
**Hanson Ho** 08:55 The web is a lot farther ahead in that type of stuff than mobile, so… We'll follow your lead.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:03 Come.
**Jared Freeze (Palo Alto Networks)** 09:05 I think one thing we should try to figure out is, at least on web, you know, the thing that we use to figure out what you clicked on is the query selector.
Google has their own version of this, like, they have a helper inside Web Vitals for LCP that reports, like, in a certain format. You know, it's, like, space delimited with carrots and things.
I'm wondering, you know, I know that, Oh, God, I'm not gonna remember. What's the… not XSLT.
What's the other one? The slash, the Limited?
Query selector thing.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:41 Expath?
**Jared Freeze (Palo Alto Networks)** 09:42 Expath, yeah.
**Hanson Ho** 09:43 Oh god, I haven't.
**Jared Freeze (Palo Alto Networks)** 09:46 I'm not saying which he does an expath, but I'm… but I'm saying there are a lot of things in the browser that, like, need an element, so I'm not sure how mobile, like, designates, like, view names.
But we should probably… have consensus on what the browser does, because even if it's super ugly, I think we should have, like, one identifier, like, one string that at least matches, because Well, I'm sure… not sure, but I'm assuming we all sort of do it differently.
You know? Yeah.
**Jason Plumb (Splunk Inc.)** 10:16 Yeah.
**Jared Freeze (Palo Alto Networks)** 10:16 I don't know if that belongs here, or… or not, but…
**Hanson Ho** 10:21 Well, I think we're talking about, a platform-specific type, in terms of, what… what that… what that value would represent. And… and even for mobile, we're not talking… you take one platform, and there are different ways to address the thing we're clicking on. So, this is naturally going to fork. There's not going to be a single encoding format that works for everybody. So, you know, the decision is, do we create multiple events, or we create one event with optional payloads?
that… that identify, what that element click is, given some metadata. And I would much rather the latter, because there's gonna be an explosion of the number of these things, and I don't want an explosion of rage click events.
Differing only by platform type, and platform type will be implementation type, you know, depending on, you know, how they… how you address the path, so… I feel like we can create a standard of, like, this is how we deal with, you know.
data formats that… - differ, then we can use that as a model to go forward, so we don't have to, like, re-litigate this every time.
**Jason Plumb (Splunk Inc.)** 11:44 So just for funsies, I… while you were on… while you all were talking about this, I was thinking about the Compose Click instrumentation, which we have, and how it would identify What thing you clicked on.
Because it's complicated, right? And… We have this widget… Well… Yeah, we have two things. You can click the screen, or you can click a widget, and if you click the widget… The formatting of our README is giving me grief right now, but… If you click a widget.
you're supposed to get something called app.widget.id, and that's one of the conventions that's moving over to client-side, so… we have that, but there's no… I don't think there's any detailed specification about I think it's just opaque, it's just an identifier. So that would work, you know, across platforms. If the content of that opaque identifier happened to be, like, an XPath-style locator, or a dot delimiter, or whatever the platform might use, and I think that that's fine. I do think, in general, we probably would benefit from having some additional Spec around that, but right now it's just opaque.
**Hanson Ho** 12:57 I mean, it would be good to be able to, on the server side, tell what that ID represents, right? If we have, like, another, like, you know.
ID type, or ID format, XPath, or something like that, then the value could have one key, or one attribute, and then something else to identify it as, this is what that is. That might be sufficient, in this case.
Yeah, even the… That's why the… anyway.
Widget and screen. It's the same thing.
Depends how to define it, but… We're not talking about that right now.
**Jason Plumb (Splunk Inc.)** 13:35 Well, that stuff will be brought over soon, I imagine.
**Hanson Ho** 13:39 Yep.
I think it'd be a good goal to move everything over by some point. It is.
**Jason Plumb (Splunk Inc.)** 13:49 It seems weird, though, for me to, like, go to the Semantic Conventions repo and see this stuff marked. I'll just… I'm gonna share, just so we're all on the same page. Like, let me just show you what I did.
What window is this?
This one? Yeah.
So, like, I was… I was in Android… and looking at these events, and I clicked on this, and it takes me over to here, and then it's like, oh, this is deprecated, right? This event and its attributes are all deprecated.
And then it's like, oh, it moved… so I went from Android to Semantic Conventions, now I'm gonna click this and go back to the client side.
And I'm like, okay, where am I gonna find this click event, right? It says it's deprecated, that it moved.
But I don't think it's defined yet.
Right? There's no app in here at all.
So, like, the semconf currently says that it moved.
**Hanson Ho** 14:48 Oh, oh, hey, who did… I was supposed to…
**Jason Plumb (Splunk Inc.)** 14:51 that.
**Hanson Ho** 14:53 Like, that…
**Jason Plumb (Splunk Inc.)** 14:54 It says that it moved, but I can't find it, you know? It's not over here yet.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 14:59 Do we have… do we have a PR that we just haven't merged yet, or…
**Hanson Ho** 15:03 Yeah.
like…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:07 I hear.
**Jason Plumb (Splunk Inc.)** 15:09 one that's good.
**Hanson Ho** 15:10 That's…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:11 Yeah.
**Hanson Ho** 15:12 Preparing to do… oh, this guy's doing it?
**Jason Plumb (Splunk Inc.)** 15:15 It's not small. Yeah, this is the person that had a lot of, opinions about the ordering and stuff, right?
**Hanson Ho** 15:21 Oh, he's doing the stuff I was gonna do. Oh, that's cool, I guess.
**Jason Plumb (Splunk Inc.)** 15:24 Well, let's review it.
**Hanson Ho** 15:27 Let's not do one big one.
**Jason Plumb (Splunk Inc.)** 15:30 Yeah, it's unfortunate that it's both, but I don't know.
**Hanson Ho** 15:34 We're using AI to break down this, this is easy, this is…
**Jason Plumb (Splunk Inc.)** 15:38 So I…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:39 I think this one had to be both, because… Because I think one of those namespaces references the other.
**Jason Plumb (Splunk Inc.)** 15:48 Like, session references and operas. Okay, that makes sense.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:51 Yeah.
**Jason Plumb (Splunk Inc.)** 15:52 Yeah, I think app.
Probably meant, like, references session.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:56 Yeah.
**Hanson Ho** 15:57 Well, why can't we move one… Yeah, you bet.
**Jason Plumb (Splunk Inc.)** 16:00 I'll move the dependent one first.
**Hanson Ho** 16:01 Yeah.
**Jason Plumb (Splunk Inc.)** 16:02 Yeah, yeah.
**Hanson Ho** 16:03 It was just, you'd modify the same file twice, but that's fine.
But, I will… I will review that.
Today.
**Jason Plumb (Splunk Inc.)** 16:11 Yeah, this is probably fine. I mean, I think getting it in would be better than…
**Hanson Ho** 16:17 It should be mechanical, right? Like, we're not changing semantics or value. Well, gotta make sure that we're not doing that first before viewing, but the idea is just mechanically move, so…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 16:33 Once… once we, once we finish all this, all this migration.
Do you have anything on your mind that we should tackle? Like, any… New conventions, or… It, like, changes, any changes that have been on your minds?
**Hanson Ho** 16:52 Yeah, there's always new conventions. It's just a matter of time to actually propose it and refine it to a point where, you know, it's ready to be accepted. I think those will be coming, probably not this year, but, you know, early next year, as we move some of the… some stuff over. But things I'm thinking about doing is moving to shared templates for the REME.
So, I actually have a PR to do that, but I also had to change Weaver to get some of the stuff working.
Because the templates had some issues, and then I got lost when I had to modify 3 repos. And by lost, I mean I got distracted. So I need to submit the Weaver change, and then… so I can take this. But ideally, we should maintain as little infrastructure as possible.
I think I submitted the PR for moving, to use the, the Weaver Action, the one that they published, so we don't have to maintain our own scripts and stuff.
And those are the kind of changes. Like, I want the infra in this repo to be as thin as possible, and for us to kind of use the same, infrastructure as other repos. So, like, Renovate, and, Towncard, all that stuff. So this is just basically a copy and paste, except… not actually copy and paste, but very similar to the other ones.
And we are running ahead, I think, on some of this stuff, compared to, like, Mainframe and Gen AI. But a lot of the stuff they keep moving, someone's working on it. We're not moving as fast after we made the change, so… I think once we get to a certain point, then… the infrastructure changes probably will be fairly minimal. And then… excuse me, and then it's about new conventions and smoothing out the approval process and all that stuff.
**Jared Freeze (Palo Alto Networks)** 18:38 And speaking of new conventions, I don't know where this might live, or even if this is relevant at all, but… E-com has definitely been something we keep getting asked about repeatedly, like, conversion, flow.
Not necessarily ad tech, so I think there's… There are conventions in ad tech for, like, bidding.
like, the price of a customer, like, things like that, that are, like, sort of known. They're sort of Google conventions, but there's not really something for conversion itself. So, like, I'm on step one, total steps, or, you know, something is in a state, like, cart state or something, but those things are… pretty static, like, I don't think there's a lot of revolutionary ideas in e-commerce cart management in general.
So, again, that feels client-y to me. Like, if you were to tell me, hey, there's a way on a server to put something in a cart, I would say, okay, let's talk. But I think that belongs here. As those things come up, I would like to solve that sooner than later. Experiments was the other one.
That definitely feels cross-cutting.
Definitely for us, again, if you told me you could do experiments on a server, I guess I would say okay.
You know, maybe the…
**Jason Plumb (Splunk Inc.)** 19:56 Can you remind me what that is again?
**Jared Freeze (Palo Alto Networks)** 19:58 Experiment, like, A-B tests. Oh, yeah. Just like, hey, I'm in ID1 or ID2.
**Jason Plumb (Splunk Inc.)** 20:02 Sure.
**Jared Freeze (Palo Alto Networks)** 20:03 Whatever.
**Hanson Ho** 20:03 There should be feature flag, semantic conventions, like, I'm confident there are. Whether they're shaped like bars would be, is gonna be a little bit different. I think for client-based testing, you have a bit more metadata, because you are… you're not running inside your data center, so I would probably want to look at that namespace, wherever that lives, maybe put it there. And then… but the e-commerce stuff, I think, definitely belongs here.
whether… I wouldn't put it straight up in the app namespace, it might be a new namespace, I don't know. I wouldn't call it e-commerce either, because things like conversion and flow is fairly generic, but it does… it definitely belongs in this repo, in my opinion.
**Jared Freeze (Palo Alto Networks)** 20:47 You know, and it might be something just like, you know, the Progress API, or, you know, something like that. I don't know how generic we need to be, because conversion means a lot of different things to a lot of different people, but e-commerce specifically, I do think, has Values, dollar values that people really care about, so… I'll spend more time thinking about that, but if you guys think this is the forum for it, I will… Figure it out at work, and then come back with something.
**Hanson Ho** 21:15 I would say this registry definitely is the place for it.
**Jason Plumb (Splunk Inc.)** 21:20 Yeah, so to Martin's question about, like, what are we thinking about, what might come next, It's hard to say with real certainty, but my colleague Santosh is working on… a set of, kind of, internal conventions that he's working on making public. They're not public yet, but I will say what's interesting, or… so some of that is, like, bridging the gap between community conventions and internal conventions, so that exists for that.
But what doesn't exist, I don't think, yet in OTEL are any conventions around session replay.
And we have a bunch of those, so that's maybe an interesting category of… conventions as well.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 22:01 Yeah, you would be interested in that as well.
**Jason Plumb (Splunk Inc.)** 22:04 Yeah.
Cool.
**Hanson Ho** 22:06 we have.
**Jared Freeze (Palo Alto Networks)** 22:07 Maybe a little better.
**Hanson Ho** 22:08 Oh, go ahead.
**Jared Freeze (Palo Alto Networks)** 22:09 I was gonna say, maybe we could reach out to some of the vendors. Like, Full Story sort of, like, revolutionized the space, and I don't think I've seen them on any… contributor list? Maybe I'll troll LinkedIn and see if I can find somebody that cares.
Anyways, sorry.
**Hanson Ho** 22:26 Oh, yeah, I was just saying… I was just saying Embrace has a bunch of internal conventions as well, but I think what we're doing is we want to move into a structured, distributed or federated convention internally, and then basically…
**Jason Plumb (Splunk Inc.)** 22:38 Exactly what we're doing, yeah.
**Hanson Ho** 22:39 carve it in the right shape, and then it's just gonna be, you know, we're gonna take this off and put it there, and we'll see what the proposal is.
**Jason Plumb (Splunk Inc.)** 22:47 I think that's great, though, because I think it really shows that you all took the right initiative in getting the Client Site Convention set up, so these kinds of things can be normalized here, and not have to just have it all in the one basket upstream.
I think it's really smart, because, I mean, we're gonna end up bike-shedding this stuff, but it'll eventually land, and then we have it, you know?
It's good.
It's good, good.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:16 Yeah, and the other… the other thing that is still on my mind, is… Kind of finish going, like, going back to sessions.
**Jason Plumb (Splunk Inc.)** 23:26 Yep.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:27 You know.
Like, I really would like to, define sessions here as entities.
**Jason Plumb (Splunk Inc.)** 23:37 Yep, nope.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:37 But I don't know if we need to have, like, a broader discussion, like we talked about the working group.
**Jason Plumb (Splunk Inc.)** 23:44 I think we need that.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:46 Okay, well…
**Hanson Ho** 23:47 Yeah.
I mean, it would… I mean, we're looking at semantic conventions here, but this is supposed to be the client side, group, right? So we… sessions is definitely within the scope of that, so yeah, for sure.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 24:04 I mean, maybe, maybe if you kind of… don't have a lot of things to discuss on a regular basis. Maybe this group could take it on?
I think it just needs someone to drive it, right?
**Jason Plumb (Splunk Inc.)** 24:16 Yes. Yes.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 24:18 Yeah.
I mean, I can… Maybe in the new year, I can take a stab at it.
**Jason Plumb (Splunk Inc.)** 24:23 You know, I'm like, I haven't been able to commit to it as much as I want to.
It's definitely on the… it's definitely on the first page of, like, my long, growing to-do list. It's still on the first page, it's not been pushed down yet, so…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 24:37 Yeah.
**Jared Freeze (Palo Alto Networks)** 24:37 Is anybody in love with the model?
They have at work for sessions.
**Hanson Ho** 24:44 So… So…
**Jared Freeze (Palo Alto Networks)** 24:46 Because I think ours is, like, extremely complicated, and it has a lot to do with billing. Maybe that's TMI, but, like, our sessions map directly to dollars, and so…
**Hanson Ho** 25:00 Not anymore, not anymore, not anymore, because user sessions are now detached from session parts, and those are what's…
**Jared Freeze (Palo Alto Networks)** 25:07 No, I… but that is exactly my point, is, like, we also subdivide sessions, so that's my point, is that it's… it's complicated, and Webb's actually about to change this, so… I'm just curious if anyone is just like, no, we figured it out, because I feel like ours is still shifting within the group.
So, so…
**Hanson Ho** 25:25 There's a couple things here. I've actually been thinking about metadata and context a lot, and looking at what, The entities actually provide, and the tooling right now doesn't… entity support and mutable resource attributes are not there yet. So, and trying to kind of quantify what things make up a session.
And what metadata should that entity provide? I think it's… we can probably spec it out right now. Let's actually roll it out. I think we need… a lot better support on the SD… along the SDKs for entities. So I think that's… that's one blocker. But it would be nice to kind of figure out a model, where…
**Jason Plumb (Splunk Inc.)** 26:11 blocker to speccing it. I mean, having one… at least one straw man is nice, which, you know, at least in terms of entities, Martin… Martin wrote that, like, nine months ago or something. Like, that Entity Awarety Aware Tracer Provider or whatever it was.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 26:25 Yeah.
**Jason Plumb (Splunk Inc.)** 26:26 Yeah, definitely cool.
And I haven't… Had a chance to get to it yet on Java or Android, but I would like to… I would like to see what that looks like as well.
**Hanson Ho** 26:37 Yeah, I think on web it's even more complicated, what a session means compared to what… on mobile… on mobile at least, it's… I feel like it's more straightforward with your stupid tabs and cookies and…
**Jared Freeze (Palo Alto Networks)** 26:47 Well, you guys are cheating. I mean, brilliant.
**Hanson Ho** 26:49 It goes where it comes.
**Jared Freeze (Palo Alto Networks)** 26:50 down to. You can get one screen, that's not fair. Although, to be fair, I wonder if iPhone Duo does, like, side-by-side tabs.
**Hanson Ho** 26:58 Oh, no, no, we get.
**Jason Plumb (Splunk Inc.)** 26:59 Android app side by side.
**Hanson Ho** 27:00 Yep, Android.
**Jason Plumb (Splunk Inc.)** 27:01 You can split views and stuff.
Imagine a split view where one of them is a web view as well. Ugh.
**Hanson Ho** 27:07 But we're bound to a process, at least, so, we don't…
**Jared Freeze (Palo Alto Networks)** 27:11 Hell is other platforms. I mean…
**Hanson Ho** 27:15 I would take the mobile data model in terms of how to manage sessions and web. Your guys' is, I think, even more complicated. Close a task.
**Jared Freeze (Palo Alto Networks)** 27:26 Well, that's… that's what I'm saying, though, is like, you know, the activity within a tab could very much be browser… browser activity, and then, you know, sessions themselves would be shared across, like, hey, I'm logged in, or I'm the same person doing a group of activity, you know, and then we break it down further, or something like that. Like.
That, that I… Would love to hear, you know, what you guys would think about that later, so…
**Hanson Ho** 27:54 Or about if you close it, and you come back half an hour later, and you're using the same… the form… the page has everything, and, you know, it expired, like, is it… you know, there's.
**Jared Freeze (Palo Alto Networks)** 28:04 Well, this is the psychology, is like, I mean, the psychology of our user has always been, did you lose your train of thought?
And how long does that take?
You know, or if you wait 2 weeks, but it's the same tab, and you have modified a form, the intent is like, no, you're still doing the same work. You didn't really lose your place because there's notes on the page.
I don't know how you model that, because you're like, hey, this session is a month long, but this person really is filling out tax forms, and it really is the same session. For them, not for us. So, like, there's a lot of questions. That's why I'm so curious about what others are doing, because… you know, that feels like a continuation of thought, but, you know, is it starting in the same month? Maybe, so…
**Jason Plumb (Splunk Inc.)** 28:52 Along those lines, I don't know, I use Firefox on Android, and if you get a certain number of tabs open, it just converts the little thing to an infinity sign. It's like, you just basically have infinity tabs.
Just leave.
up at some point. It's like… too many characters to render in the little box or something, so it just puts infinity.
We… I just wanted to, for just housekeeping logistics, we… today's the first, we will meet again on the 8th, and again on the 15th, and then we're done for the year.
I mean, it hasn't been… completely finished yet, but there's this issue… we normally do, like, a shutdown for the last couple of weeks of the year.
I just pasted this issue into the chat.
So I expect us to not meet on the 22nd.
And the 29th, so if those meetings go away from your calendar, don't be surprised.
**Hanson Ho** 29:46 Sounds good. I expected that.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 29:50 Great. Thanks, thanks, Jason, for bringing that up.
**Jason Plumb (Splunk Inc.)** 29:52 Yeah.
**Hanson Ho** 29:54 Cool, great. So…
**Jared Freeze (Palo Alto Networks)** 29:56 Next steps? The entity tracer provider? Is that something we should… What should we do with that? Should that be next?
**Hanson Ho** 30:03 Entity Tracer provider?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 30:06 That was my prototype for… for… Doing the sessions as entities, yeah.
**Hanson Ho** 30:12 Right.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 30:15 Hmm…
**Jason Plumb (Splunk Inc.)** 30:15 I mean, I think it warrants having a dedicated group with a clear charter and a clear time box, like…
**Hanson Ho** 30:21 Yeah.
**Jason Plumb (Splunk Inc.)** 30:22 Like, this group.
6 months, here's what we're gonna… here's what we're gonna define, here's the outcomes, and here's where it will live.
I think until we do that.
It might be a little premature to go into too much detail about the implementations.
**Jared Freeze (Palo Alto Networks)** 30:38 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 30:39 Yeah.
**Hanson Ho** 30:40 Yeah, and it's… who has the time is… is the… always the question, so…
**Jason Plumb (Splunk Inc.)** 30:46 Yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 30:48 But, I mean, this seems pretty, like… Key for us.
**Jason Plumb (Splunk Inc.)** 30:52 It does, yeah, yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 30:54 Hmm, yeah.
**Hanson Ho** 30:57 Yeah, but to work out all the problems to make this, like, something more official, it may be more time than… I mean, it'd be great if someone can step up and kind of lead the charge, but the… there's a lot more moving pieces here than semantic conventions. Like, semantic interventions is, like, I think.
actually very narrow and pretty simple, versus session has implications, especially if we're talking about entities and saying, hey, we need entities, implementations, and prototypes in other SDKs. Maybe not right away, but, you know, if the goal is to create a spec, the next goal is, like, implement the spec, so…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 31:35 Once you have to do something in the spec, you can expect… expect that to take a long time.
**Hanson Ho** 31:40 Pixar.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 31:43 Okay.
**Hanson Ho** 31:43 But…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 31:45 Well, good talking to you.
**Hanson Ho** 31:47 Cool.
**Jared Freeze (Palo Alto Networks)** 31:48 Stay nice, yeah.
**Hanson Ho** 31:49 Take care.
**Jason Plumb (Splunk Inc.)** 31:51 Good luck, Jared!
**Jared Freeze (Palo Alto Networks)** 31:52 Thanks. Appreciate it, yeah.
