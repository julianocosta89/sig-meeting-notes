SIG: Client SIG
Date: 2026-12-08
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Jared Freeze (Palo Alto Networks)** 00:49 Come on.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:50 Fair enough.
How are you?
**Jared Freeze (Palo Alto Networks)** 00:54 Is it?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:57 How's the flood going?
**Jared Freeze (Palo Alto Networks)** 01:00 Oh, you know, honestly, that was pretty short-lived.
So, yeah, but that was… I mean, I'm, like, in town. That was up the hill, so…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:11 Okay.
**Jared Freeze (Palo Alto Networks)** 01:11 there.
But yeah, thanks for asking. No, we're okay down here.
Hanson.
**Hanson Ho** 01:18 Hello!
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:19 Hanson.
**Jared Freeze (Palo Alto Networks)** 01:20 I'll put you on the list. Are you still going by any Ray Sanson?
**Hanson Ho** 01:24 I am.
I can wrestle that out of my cold, dead hands. Or, you know, it's helped me too.
**Jared Freeze (Palo Alto Networks)** 01:34 We're, we're changing the repo name soon, so it may be confusing.
**Hanson Ho** 01:38 It's… Yeah, long talk about… Rebranding and all that fun stuff, Code should not have brands, because that's confusing.
Makes SEO hard as well, but whatever. Neither here nor there.
So, new Weaver out, I think? Should probably upgrade if it hasn't flagged it already.
**Jason Plumb (Splunk Inc.)** 02:20 Might have been for a different repo, but I… I thought I approved one.
**Hanson Ho** 02:29 I'm seeing what's in this version. Ugh… See, Jason's still Splunk, and not, not a, Cisco.
**Jason Plumb (Splunk Inc.)** 02:51 There we go, there's my real company that I work for.
**Hanson Ho** 02:53 Oh.
Seriously? Oh, right, right!
**Jason Plumb (Splunk Inc.)** 02:57 I mean, not according to the actual org chart, but in practice, I spend… Considerable portion of my workday thinking and dealing with that company.
**Jared Freeze (Palo Alto Networks)** 03:09 I mean, to be fair, ours is called… Cortex Explorer.
**Jason Plumb (Splunk Inc.)** 03:15 Oh, awesome, yeah.
**Jared Freeze (Palo Alto Networks)** 03:22 Rain tank.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:25 Same thing, yeah.
**Hanson Ho** 03:27 Did Grafana buy Raintank?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:31 It actually started as Raintank.
**Hanson Ho** 03:33 Oh, okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:34 And somehow, like, on… The legal paperwork, like, it stayed, But I think it's finally going away, like, officially.
**Hanson Ho** 03:47 Nice.
Splunk… a, AppDynamics division.
**Jason Plumb (Splunk Inc.)** 03:53 A Cisco company.
**Jared Freeze (Palo Alto Networks)** 03:55 I think we've made this joke before, but it's Embrace by Brennosphere, by Cortex, X, or by fellow… I don't know what's technical.
**Jason Plumb (Splunk Inc.)** 04:05 There's Chronosphere involved?
**Hanson Ho** 04:08 Yeah,
**Jared Freeze (Palo Alto Networks)** 04:10 Yeah.
**Hanson Ho** 04:10 Palo Alto bought Chronosphere. Right.
**Jason Plumb (Splunk Inc.)** 04:13 Right, right.
**Hanson Ho** 04:13 And then we are technically we rolled into, like, the chronosphere.
**Jason Plumb (Splunk Inc.)** 04:17 Okay.
**Hanson Ho** 04:18 you know.
**Jason Plumb (Splunk Inc.)** 04:19 Yeah, this is all sounding very familiar, just with different names, yeah.
**Hanson Ho** 04:26 That's how big tech goes. They swallow, and they swallow, and sometimes they spit out, and sometimes they graph, and sometimes they combine.
And then a rebrand.
**Jared Freeze (Palo Alto Networks)** 04:41 I can go ahead and open this first link, hmm.
So, this was… Obviously, I didn't write this by hand.
But it was pulled in… changes… Broward Moon.
something I saw upstream.
**Hanson Ho** 05:00 Yeah.
**Jared Freeze (Palo Alto Networks)** 05:01 You can see what it does. Ignore this.
to match… this registry folder that I think I saw… Marlia did with Python.
Maybe? I think I dug it out of somewhere. Anyways… If you guys want to look this out, it's got just different structure. I mean, all the content's the same, but…
**Hanson Ho** 05:30 Yeah, I wanted to… actually, I had a PR working on my machine for this, but it required an upstream change in Weaver, because, there was something about the… some dependency stuff was generated incorrectly, so I was waiting for that to go, and I never made it to that one. But if yours passed, maybe they fixed it in Weaver, and I don't have to worry about… or fix it in the templates, I don't have to worry about it anymore. But yeah, this would be good, and I can close my stuff then.
**Jared Freeze (Palo Alto Networks)** 05:58 Yeah, I think, there was also… Yeah, I filed something upstream as well, I can't remember what it was now, so… Yeah, there was… there was a… there was a bug, I believe. Yes.
**Hanson Ho** 06:15 There's a bug… there's a bug in the standard templates, and there was a bug in Weaver itself as well. Which is why I'm like, and then… Yeah, that's what happens.
Thanks.
**Jared Freeze (Palo Alto Networks)** 06:30 I'll still get uploaded, but anyways, that's the link.
Cool.
**Hanson Ho** 06:35 Excellent.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:36 So, a quick question on that, so it changes the directory structure, I see there?
**Jared Freeze (Palo Alto Networks)** 06:43 Yeah, it moves it a registry.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:46 Is there a reason for that? I mean, the core registry doesn't have that, right? I mean, are we anticipating, like, other things to be… Like… Sibling of registry there?
**Jared Freeze (Palo Alto Networks)** 07:01 I mean, look, right?
**Hanson Ho** 07:05 I think what it does is, it, it, well, the main change, I believe, is basically using templates from, shared standard place.
Where it's generated is probably defined by us, so we can probably, like, I don't think it imposes a structure. So, I can take a look at the PR and see if we can actually, just keep the same structure, if we like it that way.
Or would you change that deliberately?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:35 Yeah, yeah, that's… I guess that's what I'm wondering, like, if it's… if there's a specific reason to changing that structure.
**Hanson Ho** 07:44 Now, we define how, or at least previously, we define how and where we generate stuff to. We can basically split stuff. I mean, this is all the generated, markdown, right? So it's… it's all… In theory, we shouldn't have to change that, but if there's, like, a standardized way of actually structuring a repository, we may want to follow that. But if it's just, like, hey, this is just what the implementation did, then we should maybe take a look and see if we want that.
**Jared Freeze (Palo Alto Networks)** 08:13 Yeah, I mean, it just followed this, basically.
So, it's top-level README, and then you get… Correction of sales, whatever.
**Hanson Ho** 08:22 I see. So this does impose, or at least defaults, to a specific structure.
**Jared Freeze (Palo Alto Networks)** 08:30 I'm not sure how specific it is.
**Hanson Ho** 08:33 I don't mind that. I mean, whatever. I don't want to think about it. If someone tells me how they should structure this. I'm generally okay with that, if they… somebody saw about it and decided it.
You guys have, strong opinions?
**Jared Freeze (Palo Alto Networks)** 08:56 I mean, I just like matching and match. Yeah. If somebody already decided on, like, whatever.
**Hanson Ho** 09:02 Yeah.
Some things have strong opinions about things, like, this, Less so.
Jason Martin?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:19 Yeah, I mean, I don't… Because… I don't… This is the first time I'm seeing this, so I'm just, I was just thinking, look, for consistency, but I was looking at the Gen AI, repo right now.
And they also… they did add… they do have the registry folder there.
**Hanson Ho** 09:38 Yeah, I think when I initially set it up, I looked at GenAI, and I looked at, Mainframe, and basically did what they did. But that was before this template repo existed. And I think the template repo, is supposed to define, you know, at least some form of a general standard. So,
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:04 Yeah.
I mean, it seems like it'll be consistent with the other ones, so… Like, I'm fine.
Or just a question.
**Hanson Ho** 10:13 Yeah, we'll look at this in more detail and prove.
**Jared Freeze (Palo Alto Networks)** 10:22 Amen?
**Hanson Ho** 10:24 They were looking for, different types of templates in that repo as well, so if there are, like, JavaScript typescript templates that you feel strongly about, or that you like, you may want to kind of put it there, so it'll be the canonical one.
**Jared Freeze (Palo Alto Networks)** 10:38 I also did that… I did a first pass of TypeScript, I think.
I'll dig it up. Actually, I may not have pushed it. It's on a branch, but, I do have a first Costa pipe shirt. But it's working off of… that PR sets that, so…
**Hanson Ho** 10:59 Cool.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 11:00 So, Jared, like, do you, Do you envision that there would be a package that we would publish to NPM from here?
**Jared Freeze (Palo Alto Networks)** 11:09 it… does not require that. I think… One of the issues was React Native.
we wanted to use it for React Native, and so it doesn't publish. I think you can… I don't… I don't remember exactly the construction. I got a little confused about what goes where, but I think the idea was that we didn't have to publish, that you would somehow import it, without needing to do that. So, it's versioned based on the… like, the number in the file, but not necessarily from NPM bubbles.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 11:47 Yeah, I just wonder, like, how that would work.
In the SDK, as far as pulling that file in, if it lives here, I guess.
**Jared Freeze (Palo Alto Networks)** 11:56 Yeah,
**Hanson Ho** 12:00 Well, if you're consuming the registry, then you're basically generating your own source, but you can… if you get the template from, you know, a shared location, the source will be basically the same, so you don't have to export a package, per se.
**Jared Freeze (Palo Alto Networks)** 12:13 That's what it was. It's a sibling, it's a TypeScript sibling to Python in… the, the main Weaver repo.
So the generation… yeah, you pull… that's right, you pull the template in, and then you export where you are. And I think the reason… the reason for that, as well was what I'm talking about, which is React Native does not publish NPM modules.
and so, that was the idea, yes. So, it was, yeah, I'll find, Marlia's… Python… it was, like, a really old PR, I think it was from… really old. It was October, but it just sort of languished with reviews, but I based my code on that one, just to… Get moving, basically, just to have something to look at, so…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 13:11 Okay.
**Hanson Ho** 13:14 Cool, take a look.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 13:23 Yeah, I just, so, like, we, The, all the browser conventions are now migrated over, and the session and app namespaces as well.
So I think we can do the release,
**Hanson Ho** 13:39 Sounds good.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 13:40 There's, there's one open PR that adds one, two attributes to Web Vitals, that… I don't know, we might want to wait for that one to include in the release, but, you know, I don't know, it's probably not a big deal.
**Hanson Ho** 13:57 We can cut releases anytime we want, and people don't necessarily need to use that release anyway, so,
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 14:03 Yeah.
**Hanson Ho** 14:03 If you guys are still discussing, let's not wait for it.
**Jared Freeze (Palo Alto Networks)** 14:07 I also wanted to have a discussion about… some of these at this level, because we also have an instance for .imp.
Like, just as a separate conversation for Breaking Change. So, I might hold on.
**Hanson Ho** 14:22 Okay. So, what do you mean?
**Jared Freeze (Palo Alto Networks)** 14:25 Well, so, like, IMP… Okay, so, like, Navigation ID has the same meaning in every web vital.
**Hanson Ho** 14:31 Okay.
**Jared Freeze (Palo Alto Networks)** 14:34 It might not in the future. So, browser.webvital.imp, is that navigation ID?
Like, even though Google said, oh, navigation ideas is a… it belongs to Vital.
maybe in the future, or maybe navigation URL is the previous URL, and then some other names, you know, you understand. It might be the next URL. So, I trust what they're doing, but we may want to namespace it just The Future Proof.
So…
**Hanson Ho** 15:04 Otherwise, we have to deprecate and add the namespace later, which… which is another… another, step. If we can do this preemptively, if it makes sense to do a preemptively.
**Jared Freeze (Palo Alto Networks)** 15:16 Yeah, well, the namespace already exists. Yeah, the issue is what is truly shared. And there might be things in the namespace that are actually shared between all of them, but we put it in the namespace because it lives in the namespace inside of what Google provides.
Even though it's common to all. So there's kind of, you know, they're using… that attribution namespace or extended metadata, it doesn't mean it's not going on.
So, we may need to make a decision about hoisting some of those as well, so I just… I would do less. I would say, hold off, I'm not scared of this.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:57 Jared, I was also looking at, the, the MDN specs on MDN, and… navigation ID is actually on the, like, on the base performance entry, and it's added by Chrome, like, to all the performance entries.
So, like, in theory, like, you could… this could be added to all the events that we emit, navigation ID.
So yeah, I mean, I don't know if you want to do it, like, in one big sweep.
There is… I actually opened, and then, related to that, Go ahead.
**Jared Freeze (Palo Alto Networks)** 16:36 Yeah, no, I mean, the… the… yeah, it's widely available,
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 16:41 Yeah.
**Jared Freeze (Palo Alto Networks)** 16:41 That's fine. Yeah, my only concern is that, like, Firefox is lagging behind on cementing, and so I didn't wanna…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 16:48 They may never implemented, I don't.
**Jared Freeze (Palo Alto Networks)** 16:50 I didn't want to call ours stable and have it be, like, a stable for one platform.
But if it's BWA, that's… that's totally fine. That's what it is.
**Hanson Ho** 17:02 I mean, these are semantic inventions, right? I mean, they're not implementation. This is like, if you do this, this is what it should be, and then if… those need to change, then they can change. But… can't really wait for everybody to, like, oh yeah, we're also going to use this. If there's one platform declaring stability, and that's all we have going for us.
Well, yeah, yeah, I mean…
**Jared Freeze (Palo Alto Networks)** 17:26 top of this.
**Hanson Ho** 17:27 to your guys' domain, so I figured you know what to do best with this funny ecosystem that is the web.
**Jared Freeze (Palo Alto Networks)** 17:34 Yeah, I mean, I think there's… I'll make a distinction between, like, the name and the value, but the value right now is an integer that just is a count, so it's, like, well, it's not a UUID or anything. That may change, like, it may be a UUID in the future, so, like, I wouldn't want to… like, have that be part of the spec at all, but, like, the name, you're right, it's probably fine, as is, like, if that's settled and that's BWA, we'll go with that. So, very rarely do they backtrack on that, and that really only happens when there's a performance problem, and I can't imagine… That's not respectable.
**Hanson Ho** 18:19 Cool.
Let's do this.
Alright, next item, or… Yeah. Anything else?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 18:35 Hmm.
I did just add one quick thing, like.
As part of this, actually, this Web Vital self-navigation Web Vital.
I… it's not really clear to me now how, like, we model soft navigations, so I opened this issue, like, to… to, like, discuss, but, you know, I think… I actually added it to the browser SIG, because I think it'll get more, feedback there.
But it… I think it's relevant here, because, like, it's about data modeling, so…
**Hanson Ho** 19:22 What's the difference between soft and hard navigation? URL change, versus, like, something that's within the same URL?
**Jared Freeze (Palo Alto Networks)** 19:31 That's fair.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 19:33 Yeah, the difference, so we have… we do have now a signal for… Like, event that's called navigation, browser navigation.
And it does capture, navigation, or, like, URL changes that happen in… in the same document.
**Hanson Ho** 19:59 Nope.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 20:00 But they don't actually represent self-navigations. They just represent URL changes.
Because there's, there's, like, a navigation API, in, in browsers that, That, you know… gives you, like, yeah, it tells you, like, when the navigation changed, but this soft navigation concept is different, because it's… there's some, there's a heuristic there that says, like, soft navigation is a soft navigation only if it includes user action.
URL change and paint to the screen.
So now there's a little bit of confusion now, because you have… we already have a navigation… event.
But the navigation ID would not point to this event, it would point to probably a different event, like, called… and we haven't defined that event yet.
**Hanson Ho** 20:55 So, are soft navigations a subset of navigation? Yeah. Or is… it is.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:02 Yes.
**Hanson Ho** 21:02 But the ID defined by a soft navigation is different than a navigation ID.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:10 navigation ID would only point to either, hard navigation or the soft navigation.
**Hanson Ho** 21:18 Okay, I mean… Yeah.
So, from a… from a… kind of like a… a… telemetry modeling or user, you know, app state modeling, what's the difference between a soft navigation and a hard navigation? If both show some difference in the UI and the user considers that they have navigated. Are we talking about, like, some internal kind of data and metadata that gets shipped along with it that differs between the two?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:52 Yeah, well, I mean, between, like, specifically hard navigation and soft navigation?
**Hanson Ho** 22:00 Yeah, like, if the proposal is to create a new event, then, then we're saying that there's something fundamentally different between the two, and they can't really share a join. Like, if… it would be incorrect to say those are the same things that go under the same umbrella, it'd be… but if… Yeah, I'm trying to, I guess, understand, like, the differences. So, on Android, yeah, go ahead.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 22:26 No, no, so like… I think the… there's the disconnect in my mind, is that there is this, like, logical concept of navigation or page view that, like, users think of.
And, like, if you do, You know, like, if you do, like, analysis of… or counts, or whatever, like, some aggregations, like, you cannot… usually people, like, will combine… Hard and soft navigations together, because, like, from the user's perspective, they're, you know, it doesn't really make a difference.
I mean, there's a diff… there's a difference, but… but the difference is technical, more like, on the… yeah. And from, like, the technical, like, the signals that we actually do get for those two are very different.
Because, like.
like, during hard page navigation, obviously, like, like, the page, the document itself is initializing, and it's downloading a lot of resources, it's taking a lot more time. There are lots of different, like, markers that happened, lots of different metrics that happened… happened during hard navigation, whereas the soft navigation.
It's only a single event right now, and it's… provided by Chrome, right? But, it's only… but now, now, Chrome is… Adding, like, additional ones, like the web titles, which are linked to the soft navigation, So, they're not on par, like, as far as, like, what signals you get. But users think about them as the same.
**Hanson Ho** 23:57 So, yeah, that's kind of how I… I have been thinking about it, too, like, on Android. What we're modeling is, what the user perceives, and what… folks that want to kind of cut telemetry by, want to perceive. Under the hood, what changes is… Not that important, because we're not… we're not… I mean, it's important for diagnostic and, you know, other things, but whether a navigation change is… we're updating the activity, we're drawing a new fragment, we are simply repainting in a material way, the user still feels like they're on a different page. And I think… the concept of user perception is what I'm thinking when I'm thinking of navigation. I don't know if the event is defined, with that level of specificity, but when you start modeling, kind of, like, under the hood changes, it becomes, too detailed, for, for something that is about slicing the user experience up into chunks, which is how I see navigation.
So, if soft and hard is similar, then I… it feels like they should… they should all roll up to the same thing. There'll be two types of navigation. You know, an optional is soft, or, you know, whatever it is, and they may have different attributes.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 25:31 Yeah, I guess, you know, like, more like the… More, like, the… maybe the higher-level question for me is, like.
Should we kind of mirror the, like, the data modeling that the platform provides?
Or should we, like, invent our own data model?
**Hanson Ho** 25:47 Both kinds of…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 25:49 Yeah.
**Hanson Ho** 25:50 I think we need to up… well, again, I'm talking for Android, and perhaps mobile, but the platform has… the underlying, platform that powers UI changes all the time, and it's useful to have that information, but it's almost like Different than what we're tracking here, which is something more high-level, more abstract.
So if, if you want to fire a soft navigation and hard navigation event for technical tracking, that's going to be different than, than this type of navigation if we're tracking what page a user is on, or, or, you know, what… page a user thinks it's on, or how we segment telemetry. So, I think it's a different concept, I think this is more of an abstract concept of user perception and navigation, rather than a technical platform firing,
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 26:44 Damn.
I mean, should the SDK, like, actually make this… make this call, or should we leave it to the backends?
Or should we just, like, define it only here as a data model and, but not actually, you know, something that, The backend's, like, synthesized from the… I'm good.
like, specific… signals, Yeah, I don't know, so…
**Hanson Ho** 27:15 I've talked a lot, y'all… do y'all have… Different.
Or similar.
Opinions?
**Jason Plumb (Splunk Inc.)** 27:25 It's a pretty big topic for 2 minutes, but I think, I think we're gonna have a hard time finding alignment, or forcing consistency between the two platforms.
It might be nice to have something, but we're also then kind of reinventing.
I think… I think they're different enough to probably keep them separate, is my… is my instinct, but… You know, there… there is an analog, like, activity page, you know, fragment or compose things, you know, as a subnav. Like, there's an… They're similar, but I think they're different enough to keep them separate.
**Hanson Ho** 28:05 And they, they might be tracked differently. I think on Android, we have, like, like a Compose, or not Compose, nav event, with, with.
with Compose Navigation, and… which is different, tracked as activity load, but then there's also this notion of navigation, the, the, the destin… I forgot what, on, on Hotel Android is called, the one we've always had, it's like, hey, your pages change, or something like that. So those are three separate things, and used for three separate purposes. And, I'm thinking of navigation as as, like, the more general user-facing one. And it's also useful to have, like, the separate lower-level things when you want to track You know, performance, like, cause, yeah.
**Jason Plumb (Splunk Inc.)** 28:57 Maybe there's room for both. Like, maybe we can keep them separate while also defining, like, a…
**Hanson Ho** 29:02 Yeah.
**Jason Plumb (Splunk Inc.)** 29:03 A more abstract… Like, facade on top of it that makes sense across.
**Hanson Ho** 29:09 Yeah, that's kind of where I'm… what I'm leaning towards. I mean, they're used for different purposes. One is to categorize user experience, and one is basically tracking what the fuck the app is doing, so…
**Jason Plumb (Splunk Inc.)** 29:21 So we're at time. I did add something to the agenda earlier, but we didn't get to it, which is fine.
I want us to maybe clarify whether or not this repo will ever have source generation. I think the answer is no, it's purely for SimConv, but maybe we want to, like, clarify that.
In the scope statement on the README, Just so that folks don't have an expectation that they can use the artifacts to… Link against, or whatever?
**Hanson Ho** 29:49 Yep.
**Jason Plumb (Splunk Inc.)** 29:49 Anyway, that's for another time.
**Hanson Ho** 29:52 Next week, final meeting for the 2026.
**Jason Plumb (Splunk Inc.)** 29:55 Yep, sounds good.
**Jared Freeze (Palo Alto Networks)** 29:58 That's cute, yeah.
Right.
**Hanson Ho** 30:01 April.
