SIG: Dart & Flutter SIG
Date: 2026-12-11
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Michael Bushe (Mindful Software, LLC)** 01:32 Good morning, Robert.
**Robert Magnusson** 01:35 Good morning.
How's it going?
**Michael Bushe (Mindful Software, LLC)** 01:38 Good. I'm surprised I'm 2 minutes late, I thought I was on time.
Nobody else is here, huh?
**Robert Magnusson** 01:44 Yeah, I think Harshit said he probably could not make it.
**Michael Bushe (Mindful Software, LLC)** 01:47 Okay.
I only, yeah, I've been… Man, I'm in a… I'm in a… between you and I, I'm in deep trouble financially, and I've really been focused on trying to find some kind of paying work.
And so I haven't.
**Robert Magnusson** 02:02 Sorry to hear that.
No worries that you don't have time on this until…
**Michael Bushe (Mindful Software, LLC)** 02:06 Right? It's hard to find. I really… I keep thinking, well, screw it, I'm not doing anything. It's not… I'm not being… I'm not effectively finding paying work, so I might as well just give it away. So I keep thinking I'll attack this, and maybe I'll do it this weekend. But, Yeah, it's, I've only worked, like, I don't know, let's see, I lost you here, what happened? I clicked something…
**Robert Magnusson** 02:31 Hello? Glow?
I…
**Michael Bushe (Mindful Software, LLC)** 02:32 Oh, okay, okay, I didn't realize there were two windows.
Yeah, they're, I've worked probably… 6 months of the last 3 or 4 years. So, yeah, you can see what kind of position I'm in right now. And I have a daughter, too, right? So, I did look at this, I was thinking about getting caught up yesterday, but I didn't quite do it all week, really.
I did look at the, at the API, and your comment of… about, the copying of the list? What was your comment about? Was it that?
**Robert Magnusson** 03:15 Topping of the list.
The PR.
**Michael Bushe (Mindful Software, LLC)** 03:19 in, the PR and the API for, that Harshit has, for the.
**Robert Magnusson** 03:23 Yeah, there was… There was, like, this depth, depth security check, max 128.
**Michael Bushe (Mindful Software, LLC)** 03:29 That's what I mean.
**Robert Magnusson** 03:30 If you had a…
**Michael Bushe (Mindful Software, LLC)** 03:31 Right. I guess I started down this path, and and I thought, okay, well, I'll figure this out. But then kind of realized that there's, There's also some copying going on that I'm trying to avoid, too, so I think I'll at least try to figure that out and get the API out.
Did you… is there anything you want to talk about in the SDK, or do you want to talk about any progress you made on semantics?
**Robert Magnusson** 03:56 I mean… I don't have to sell for, like, a company, I'm employed, so I have that luxury, but we had so much to do at Grafana.
**Michael Bushe (Mindful Software, LLC)** 04:03 Yeah, I'm sure.
**Robert Magnusson** 04:05 we're building up across… we're, like, exploring mobile observability across all the platforms, so I'm doing a lot of Swift also recently, and Android, trying to keep up with everything.
**Michael Bushe (Mindful Software, LLC)** 04:13 Yeah, go check out… go check out Tulumi.io.
**Robert Magnusson** 04:17 Wait a second, what is it called? Tulumi?
How do you spell that?
**Michael Bushe (Mindful Software, LLC)** 04:27 T-E-L, like telemetry?
One L, but Lumi like light.
**Robert Magnusson** 04:32 Okay, kudume.io.
**Michael Bushe (Mindful Software, LLC)** 04:45 Same exact thing as Dartastic, except instead of PubDev, I have an artifact registry that takes all the Maven and, all kinds of things. And yeah, it's, you know, I've got the Flutter engine, so now I'm doing it on all platforms, so I've been busy, too. And that sort of delayed my… delayed my launch. I said, well, should I… I was getting no signal from the Flutter community.
nobody even wanted to try this, or… the two people who I are able to show this to… who were, you know, important folks who speak at conferences, were like, whoa, this is, like, fantastic. Like, one guy was like.
looking at me really angry as I'm showing it to him, like, why is he looking all upset? And, he goes.
how long has this been out? And I said, oh, it's just coming out now, and he's like, wow, I really thought I made a mistake when I recommended something else in my last project, Century, I think it was, on his last project. So, you know, when I show it, it gets, it gets, when I show it to people who really know what they're doing, they're really blown away. Or if I show it to anybody, they're blown away, they really like it. But it's a matter of selling it, and I just thought capturing the other 90% of the market was probably a good idea, instead of just launching to 10%.
Because once… once I got the… own back end, you know, the only thing I had to replace was the, you know, I have the engine, right? So, that's the two sides. I only had to, up the, up the, the number… the SDK surface, and, right? So, and… So there… there we go. So I'm… that's one thing… one reason why I'm just hot and heavy on that, because I figured if I'd launch it… but at this point, I had some… I had some financial issues where I thought I had some retirement money coming to me, and it, like, disappeared, and I'm waiting for it, and now my sights, I can't even keep them up. I'm like, oh no, you know, I was just about to launch. So, you know, hopefully I'll get that money, coming soon, and, and come to a launch. But even that, it's gonna be, you know, I'm not a big company like Rafana, I'm a one-man show.
**Robert Magnusson** 06:56 Fair enough.
**Michael Bushe (Mindful Software, LLC)** 06:56 It'll take.
**Robert Magnusson** 06:57 Yeah, I made this…
**Michael Bushe (Mindful Software, LLC)** 06:57 audience.
**Robert Magnusson** 06:59 it is different. I did my own startup.
right at university, and we were, like, 3 engineers, no salespeople. We did the wrong approaches, so I, like, went in on tech, and I guess you really need, like.
The sales part of it, without that.
It's tough.
**Michael Bushe (Mindful Software, LLC)** 07:12 Are you saying I'm not handsome enough?
**Robert Magnusson** 07:15 No, no.
I mean…
**Michael Bushe (Mindful Software, LLC)** 07:18 No, I'm… no, you were exactly right, though. I mean, like, honestly…
**Robert Magnusson** 07:21 have, like, a zero product, and just having a really good sales guy, and he's gonna sell your product, even though it doesn't exist.
**Michael Bushe (Mindful Software, LLC)** 07:26 Or, or girl, right?
**Robert Magnusson** 07:28 Yeah, I understand.
**Michael Bushe (Mindful Software, LLC)** 07:29 female… woman, I should say.
**Robert Magnusson** 07:30 You know.
**Michael Bushe (Mindful Software, LLC)** 07:31 Yeah, right. No, no, exactly, especially being so old, nobody wants to hear old men talk. Not anymore.
**Robert Magnusson** 07:37 Yeah.
**Michael Bushe (Mindful Software, LLC)** 07:38 No, that's the lack of…
**Robert Magnusson** 07:39 Like, we have this huge sales team that they just go and deploy off.
**Michael Bushe (Mindful Software, LLC)** 07:42 Right, you have all these DevRel, they're all young and handsome, or pretty, and yeah, yeah.
**Robert Magnusson** 07:47 And we can all, like, focus on tech purely.
**Michael Bushe (Mindful Software, LLC)** 07:49 Right, right.
**Robert Magnusson** 07:50 That's a luxury of being employed.
**Michael Bushe (Mindful Software, LLC)** 07:52 It's a totally different skill set, too. It's totally different, yep.
**Robert Magnusson** 07:57 But I don't think it's water over your head, like, too many projects going on with too many platforms. It's tough to keep everything moving forward, then.
**Michael Bushe (Mindful Software, LLC)** 08:06 Yeah, I even make it worse for myself, because for, for Dartastic, I had… I made my own app, you know, as a showcase. And, you know, you can see it on the website, you can see it on both websites, and that's the Alpine Trails, you know, hiking app.
for Tulumi, I've made what, 6 real apps. And, you know, and I'm still just working through them. I mean, I have them kind of basically done, you know, that's something easy that, that Claude can do. But I really wanted to get them to be real.
And, my first one's a yoga… a yoga scheduler, seeing I do yoga, so… but… and that one's a React Native.
So, one for each.
For, for, a, a, the LiDAR… demo that measures rooms, for Swift, right? They have the… That's the platform with the LiDAR.
But good, okay, so neither one of us has done much. I think… and then two weeks from now, it's gonna be Christmas Eve, so…
**Robert Magnusson** 09:09 Yeah, should we skip the next… because I think I will not be able to make it, at least.
**Michael Bushe (Mindful Software, LLC)** 09:13 Right, right, let's punt on Christmas Eve, and then that would give us, so then the next one would be, like, January 6th or 7th or something like, or maybe 3rd or 4th, something like that. And I'm okay with that, if you… if you are.
**Robert Magnusson** 09:26 Yes, no, that's perfectly smooth, that's… Just, like, one thing I would like to try to get out… I want to get more moving here, we just had a lot of time with the other platforms.
**Michael Bushe (Mindful Software, LLC)** 09:37 Oh!
**Robert Magnusson** 09:37 Because Android and Swift was, like, a bit behind.
**Michael Bushe (Mindful Software, LLC)** 09:40 Oh, actually, yeah, it'll be, like, the 6th, right, sorry. What's… what do you want me to say?
**Robert Magnusson** 09:45 I want to just share my screen, wait.
**Michael Bushe (Mindful Software, LLC)** 09:47 Yeah, sure.
**Robert Magnusson** 09:47 There… is that the correct one? Yes. Sorry.
**Michael Bushe (Mindful Software, LLC)** 09:57 That's it.
**Robert Magnusson** 09:58 Cool.
Yeah, so, yeah, the same as you. I mean, I didn't have to go hunt customers, but I was just trying to catch up on the other platforms.
And also onboarding some new people, so it was a busy time.
But yeah… then maybe we can just agree on this, like, we skip the… Yeah.
**Michael Bushe (Mindful Software, LLC)** 10:17 Yep.
**Robert Magnusson** 10:26 Alright, we can talk this later, maybe? I just added some notes on top of this. I missed this, actually, sorry for that. I saw you open this, I think you opened it right after the last, the last thing, but I think in this one, I didn't follow exactly the Git magic here, that this,
**Michael Bushe (Mindful Software, LLC)** 10:41 Oh, yeah, the Migrate one, right.
**Robert Magnusson** 10:43 I think I have never seen Git Filter Repo.
So, but it's basically just a… Creating an in-between copy, and persisting the… The author, and then from there, moving it into… Dart and Dart.
**Michael Bushe (Mindful Software, LLC)** 10:59 I got 4 ups on that. Okay, good. And you're one of them? Yep.
**Robert Magnusson** 11:03 Yeah, yeah, I just read it this morning.
**Michael Bushe (Mindful Software, LLC)** 11:05 Okay, I will, alright, that's something that I definitely could start with. That would be good. Well, no, start… no, I can't… what? I'm gonna do it at…
**Robert Magnusson** 11:14 I mean, I can also try to take it over if you have too much other things.
Because I just sort of unblocked, so what I was mainly focusing on, was to get this, the semantic, called in.
To get, like, the first piece of real code in the repo, because I see quite empty there.
**Michael Bushe (Mindful Software, LLC)** 11:36 Oops, sorry, are you saying that you don't want to do… you want to do this before the semantics?
**Robert Magnusson** 11:42 No, I'm just saying, if you are busy and you don't have time to do this, I can also take this over, if you need some offloading.
**Michael Bushe (Mindful Software, LLC)** 11:50 I… if you want to do that, that's totally cool. If you want to keep working on the semantics, I can probably… now that everyone has seen this, this is something I could probably do, but here's the thing I think I want to, Here's what's not in here, is it?
I think this adjusts our plan, and maybe we should adjust the plan anyway.
Which is, oh, you know… So the plan is to do it piece by piece, but this is gonna bring them all in at once.
Now, now I remember what's wrong with this.
I think what we want to do Oh.
Let's see…
**Robert Magnusson** 12:36 I mean, the end goal is just, I think, like, just getting the core pieces in there, or the… everything in there, and then every new contribution just comes from the correct So, if it's one chunk in, that's also okay if that's doable with maintaining everyone's But it's…
**Michael Bushe (Mindful Software, LLC)** 12:53 Right, you know, I forgot about this part of the issue. Right, so that… getting it in… so let me do this, because the other thing I need to do at the same time is to clean up all the trademarks, anything that says Dartastic on it. Yeah.
Is this holding up your semantics, or no?
**Robert Magnusson** 13:12 There's one thing holding up the semantic… I mean, not really, but sort of. I built my semantic on top of Yusuf's initial package structure.
And that's waiting for, I think, an approval from you, or from… I'm not sure if Hashit is allowed to approve it?
**Michael Bushe (Mindful Software, LLC)** 13:31 I, I, I thought I approved, I thought I approved that. Let me see, was this 14?
**Robert Magnusson** 13:35 Yes.
I think he iterated a bit, and there was one last comment by… by you, I think, on the… On adding the license, maybe?
**Michael Bushe (Mindful Software, LLC)** 13:46 Oh, okay, okay, okay, let's see.
Oh, I was thinking this was done.
Is this a what? Do you think your what… your comment?
No.
**Robert Magnusson** 14:00 I'm sorry?
**Michael Bushe (Mindful Software, LLC)** 14:01 Oh, I left a comment, let's see. This match is 10… Oh, that says resolve. What's unresolved here?
**Robert Magnusson** 14:11 I think nothing is unresolved.
**Michael Bushe (Mindful Software, LLC)** 14:14 It just needs a merge?
**Robert Magnusson** 14:15 I think it just needs an approval, from the.
**Michael Bushe (Mindful Software, LLC)** 14:18 Yeah, yeah.
**Robert Magnusson** 14:19 Did you maybe review it once? Because mine is not enough.
Oh yeah,
**Michael Bushe (Mindful Software, LLC)** 14:26 We need to, I think. Let's see, well, I don't know if… let's just do it the right way anyway.
Oh, the other thing that's gonna hold us up is that everyone who committed to Mindful Software's repo.
needs to sign the CLA.
I have to chase people down.
**Robert Magnusson** 14:50 Yeah.
Yes, or can we do some… could we do some in between?
like, some in-between rewrite of that. Like, there are these concepts where you have, like, an LLM in the middle that describes what you want to have, so the other one doesn't see the code and the right is clean.
**Michael Bushe (Mindful Software, LLC)** 15:14 Right? Right? I already… I already have them.
**Robert Magnusson** 15:18 Good.
**Michael Bushe (Mindful Software, LLC)** 15:19 Every issue that we have, I already had my LOM solved, I'm just kind of letting the community do it.
**Robert Magnusson** 15:23 Yeah, no, no, I also mean, like, that the LLM who writes code doesn't really see the code, but, like, you have this two-layer LLM to get around, like, licensing, so that, like, the LLM that writes code just talks to a high-level English-speaking one that doesn't talk code, and the middle one looks at the code, so it sort of…
**Michael Bushe (Mindful Software, LLC)** 15:39 That's good.
**Robert Magnusson** 15:40 It translates the code without really copying it over.
**Michael Bushe (Mindful Software, LLC)** 15:42 That's an interesting way to do it. Oh, oh, this is my outdated comment. Okay, is this what… is this what's open here?
I have two outdated comments.
Minor update, I think I just have to resolve these things.
**Robert Magnusson** 15:58 No, there's repository.
What's this supposed to do? Yeah, I guess this got fixed.
**Michael Bushe (Mindful Software, LLC)** 16:11 Alright, I'll take a look at these today, and I'll get this one in there. That gives us… I'm sorry, I thought this was already in there. This is really important. We need our scaffold first before we do anything.
Then my job is to, track down everybody. I have the list here. I'll track down everyone who hasn't signed the CLA. It's gonna be really hard to find one of them.
Yeah, we're gonna need some kind of, you know, double LLM solution or something, because… or I'll use my… the ones I already have, because, What was that guy's name?
He has this, like, mysterious name, and he has no… I, I am… I am somebody…
**Robert Magnusson** 16:51 Huh, I think, I think I've seen this era.
**Michael Bushe (Mindful Software, LLC)** 16:54 Yeah.
proxy, no, I am somebody. But anyway, he, he has no email, he has no contact.
There's no way for me to reach it, so…
**Robert Magnusson** 17:08 super ping him on, on his handle, GitHub handle, maybe.
**Michael Bushe (Mindful Software, LLC)** 17:12 I… I am Paradox. Oh, yeah, I could… I could tar… I could tag him, is what I should do.
**Robert Magnusson** 17:18 If you read it, like, I have most of my tags out into a separate inbox that just gets hidden, because I get so much annotations, otherwise emails that come from GitHub.
**Michael Bushe (Mindful Software, LLC)** 17:28 Tag… Tag them every day.
If you'll notice.
Okay, what else?
**Robert Magnusson** 17:33 But I could get in… then I could, make my draft PR… read PR, because it's sort of based off of user, to use his packet structure.
And I have it more or less done. I think there's one open question I have in my semantics.
**Michael Bushe (Mindful Software, LLC)** 17:51 Oh, on PR14?
**Robert Magnusson** 17:53 On my up following, it's a draft PR, so it's a PR26, I think.
**Michael Bushe (Mindful Software, LLC)** 17:58 Okay, hold on a second.
Michael will, oh, whoa.
Google Merge, michael needs to get all… Committers… committers… contributors.
to sign the CLA… In paradox.
And… Sorry, so you have 21, huh?
**Robert Magnusson** 18:46 20… wait, I see… 26, I think, was mine? Yes, so it's not like… it's including Yousef's change also, so it looks a bit bigger than it is.
So once the usage gets merged, the 14, then I will just rebase mine on the latest main, and then it will be to pure GIF, which is only the semantics generation, the Weaver stuff.
**Michael Bushe (Mindful Software, LLC)** 19:10 Okay, good, good.
**Robert Magnusson** 19:11 There's one open question in there, so… I went with those, Types now, and the shortened names, so it looks like sample-y code, it looks sort of like this then.
Where you don't need to have the… You don't think the key here is not the… That added key attribute to the enum, and you don't need the values here, so… I think this is a pretty clean API. It has, like, one… Bonsai maybe if… you want to get, like, old values. This is not an enum anymore, so you cannot get that for free, you have to… but in the generation, it would generate that, so you would have, like, the old values here also to get all if you want to, for some reason, see.
**Michael Bushe (Mindful Software, LLC)** 19:50 I like this. I like this. I haven't seen it yet. This is… I like the, the type…
**Robert Magnusson** 19:59 Yeah, that's also a benefit, so if you would add some helper class, like, it's typed, it's even tied together, so you can sort of know that if it's this.
Then it knows, like, it should expect these.
**Michael Bushe (Mindful Software, LLC)** 20:10 That's awesome. That was really, really clever, good way to do it.
**Robert Magnusson** 20:14 Cool, thanks. But what I'm missing is, I'm not sure about this. I saw in Yusuf, he deals a draft PR for how to do the semantics.
How to deal with, like, stable and in-development semantics.
So, it seems like in, I think, was it, like, Java and something else? They, No, what was it? MI in Python. In Python, that it's, like, like it does here?
I know, now I'm mixing up. One did like this at least. So, one had, like, one package deployed.
Like, you have the… you have this package?
And then to distinguish, you can import, You export some via this incubating interface.
So, for example, if the database is not in stable yet.
You do one release, like, 1.00?
of the whole OpenTelemary semantics.
But then, if you do a breaking change in the incubating, they rename something.
You don't have to do a 2001 release.
You just sort of, in the docs, say, like, everything under this incubate thing.
could break without the breaking change of the API level.
Or you're leasing a separately packaged, so then it would be, like, OpenTelemnity semantics, and OpenTelemn semantics incubating, or something.
**Michael Bushe (Mindful Software, LLC)** 21:34 Man, I don't know. I mean, it's still a breaking change, right?
**Robert Magnusson** 21:40 Yeah, but if you leave them in one, it's gonna bump the whole thing, it's gonna be posted, like, I'm not sure how often these change the development statuses, but… theoretically, it could, and I go, like, from 1.0 to, like, 26.0 over the.
**Michael Bushe (Mindful Software, LLC)** 21:52 Yeah, oh yeah, I've got some things like that. The, I mean, I think, I think, are at 12 right now for the commercial side. Yeah, it goes… it changes quickly.
Let me look into this. This is important, we gotta get it right.
**Robert Magnusson** 22:07 I sort of did the exclusion in my first PR, to do them all at once, as one, and deal with that later in a follow-up PR. So we don't have to deal with this now. I mean, we could get used subs merged.
Review mine on top of that, immerse it, and then later decide,
**Michael Bushe (Mindful Software, LLC)** 22:23 Yeah, right, we're not releasing this yet, so if we get it in there, it's something to work with. Yep, that'd be a…
**Robert Magnusson** 22:29 But maybe if you, with your smart brain, you could, like, have this, processing, and I've also checked internally, maybe with Martin Kulba, if he has some thoughts how to best feed with it.
**Michael Bushe (Mindful Software, LLC)** 22:38 Yeah, Martin would be a good person to ask, and yeah, let me… I have to figure this out again, because things had shifted, and I… Martin definitely would be on top of this.
**Robert Magnusson** 22:50 Yeah.
**Michael Bushe (Mindful Software, LLC)** 22:50 But let me look, you know, before you bug him, because he's doing so much already, let me try to figure it out, figure it out first.
**Robert Magnusson** 22:58 I can also bug him, like, we have a bi-weekly sync. It's just tough with our time lapse, because I think he's, like, in the West Coast, so… but we sync every two weeks.
And I'm in a way, we had, like, this discussion, because he's leading the… the client SIG together with the guy from Embrace.
**Michael Bushe (Mindful Software, LLC)** 23:15 Right? yeah.
**Robert Magnusson** 23:19 Yeah. Who does, like, Android copies.
**Michael Bushe (Mindful Software, LLC)** 23:21 I call him Ed, but that's not his name. It's a very short name. Yeah. Hansen Ho.
**Robert Magnusson** 23:27 Yeah, yeah, yes, exactly. So they only… but it's not so much action, they don't have so much traction yet.
And I wanted to help move that forward, but it's just… I cannot make those… those SIG calls they have, because it's too… too late for me.
So we're setting up that maybe we do an earlier thing, just Grafana internal, Martin and me, so that I start, sort of.
contributing a bit to the client work without being in the SIG meetings, so I can bring it up with him in one of those. And maybe also, like, try to get some Dart stuff, mobile stuff, into the client, because so far it's only browser stuff that they have in there.
**Michael Bushe (Mindful Software, LLC)** 24:00 Into the clinic.
**Robert Magnusson** 24:02 Yeah, so there's, like, the core semantics, right? And then there's the client federated…
**Michael Bushe (Mindful Software, LLC)** 24:07 What do you want to get in?
**Robert Magnusson** 24:09 I see if I can start getting some mobile stuff also in there, because they are only, like, web-focused right now, I think.
**Michael Bushe (Mindful Software, LLC)** 24:14 Right, they're basically pulling in the old stuff. I already have a whole bunch of this stuff, so… I have a PR that's… I have, like, 7 PRs for our stuff as well. I just haven't posted them yet. And I have a lot of the… what I… this is one I really want to do and get right.
Which is, there are a bunch… there were more PRs in the client SIG than I expected, so I have to go through those and see how they compare to what I'm doing, but I… basically what they're doing is cheaply pulling in what's already there, and trying to do it the best they can. And, right, not only mobile and also Flutter, for example.
Because it has its own, like, app life cycle and things like that that should be in there.
**Robert Magnusson** 25:05 Yeah, it's… it's not easy.
**Michael Bushe (Mindful Software, LLC)** 25:07 I think I have about 100 of them to control.
**Robert Magnusson** 25:10 Okay. Yeah, that's cool. Maybe then you already thought about it, too, because, I mean, semantics is tough to come up with. We're just looking over, like, error… Like, how to deal with crashes, and, modification, and, SIG races, and, handled, not handled, it's like… and it should fit for all the client platforms, ideally. Like, not to be too specific for one, and it's, like, already drifting when you look at A&Rs. I think the Swift already started calling it, like, ANS, I think, and Android, of course, calls it A&Rs.
Yeah, it's tough to…
**Michael Bushe (Mindful Software, LLC)** 25:42 We should try to pop anything that's common, this is what I'd like to see, we should try to pop up, because.
**Robert Magnusson** 25:49 Yeah, but almost find, like, a common name, like, ENOR is maybe to Android, maybe, like, a Hang would be better, but then you have, like, these discussions, like, what?
**Michael Bushe (Mindful Software, LLC)** 25:58 This is where I think having it come from Flutter, the other person in that SIG does KMP, the Kotlin Multiplatform, and or having it… I don't know how React Native would work here, but at least for, like, Flutter and Kotlin multiplatform, what are you gonna do if you code in Flutter?
You're gonna say, oh, if this is on Android, I'm gonna use this attribute, and if it's on iOS, I'm gonna use that one? I mean, that's just totally insane.
**Robert Magnusson** 26:23 Yes, no, we have to find, like, a common…
**Michael Bushe (Mindful Software, LLC)** 26:25 Yeah.
No, no, no.
**Robert Magnusson** 26:27 Yeah.
**Michael Bushe (Mindful Software, LLC)** 26:28 Yeah, because people will just be picking one, and then, you know, you couldn't really change the back end, and…
**Robert Magnusson** 26:34 Yeah, it's just, yeah, it's not always… I mean, some have strong feelings. I heard from Martin when they had, like, discussions on how to deal with what was it, like, events or logs? Like, is events its own type, or is it just a log? And there were some people who got really burnt out from just having long discussions and trying to defend their point of view.
On just, like, semantics, like, naming of things.
**Michael Bushe (Mindful Software, LLC)** 26:56 Right?
**Robert Magnusson** 26:57 argue, I guess, like, A&R is not really Android-specific. Like, it's apps not responding, so it could be a global name.
**Michael Bushe (Mindful Software, LLC)** 27:03 Absolutely.
**Robert Magnusson** 27:03 But then the Apple people come, and maybe they don't want to have… In our attachments, they want to have some metric kits there.
**Michael Bushe (Mindful Software, LLC)** 27:11 Oh, yeah. Well, that's why Flutter… we should do whatever Flutter… they should do what I say, because I'm…
**Robert Magnusson** 27:17 Yeah.
**Michael Bushe (Mindful Software, LLC)** 27:17 Across all platforms.
**Robert Magnusson** 27:20 No, it's great that you have already thought about lots of this.
**Michael Bushe (Mindful Software, LLC)** 27:22 this is one of the main reasons why I wanted to get into the SIGs, and now I'm at the right time, I don't… I haven't been able… every week, I go, okay, now I'm gonna do it, and then I keep putting that off.
I've got a whole… I have a proposal, but now I don't want to propose something and not understand what's already out there, so I got to catch up to what their thinking is, which keeps moving ahead.
So…
**Robert Magnusson** 27:44 That would be great.
But I think, like, if you can get this around Christmas, like, maybe if you can catch up on those people, then I'll have that migration path ready, and get Youssefs in, and then I can try to get my Mantics into a, like, mergable state, and maybe even merge that And then we can cope.
Hit the ground running next year.
**Michael Bushe (Mindful Software, LLC)** 28:04 Yep. Yep, that sounds good.
**Robert Magnusson** 28:05 That would be cool.
**Michael Bushe (Mindful Software, LLC)** 28:08 Okay, Robert. Well…
**Robert Magnusson** 28:10 Thanks for your time, Michael. Good luck with…
**Michael Bushe (Mindful Software, LLC)** 28:11 Christmas and New Year.
**Robert Magnusson** 28:13 Same to you.
**Michael Bushe (Mindful Software, LLC)** 28:14 Take care.
**Robert Magnusson** 28:15 Bye-bye.
