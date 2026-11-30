SIG: Dart & Flutter SIG
Date: 2026-11-27
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Robert Magnusson** 00:36 Hello How's it going? Are you celebrating Thanksgiving? Is it today, or was it yesterday?
Hi, you're muted, Michael.
**Michael Bushe (Mindful Software, LLC)** 01:23 I said good morning, and Happy Thanksgiving, yes?
Yeah, Thanksgiving is… was yesterday, but Typically, most Americans get Thursday and Friday off.
One of the reasons why it's my favorite holiday.
But I haven't had a proper Thanksgiving in many years, maybe 10 years or so.
**Robert Magnusson** 01:43 Okay.
Not possible, sorry, and not possible to buy turkey in France.
**Michael Bushe (Mindful Software, LLC)** 01:49 Well, I'm a vegetarian anyway, so…
**Robert Magnusson** 01:51 Okay.
**Michael Bushe (Mindful Software, LLC)** 01:52 That's not… that's not the part I miss.
**Robert Magnusson** 01:58 Hello, Harshit.
**Harshit Kushwaha (OpenTelemetry)** 02:01 Hello. Hello.
**Robert Magnusson** 02:04 Sorry for my coughing, I'm… We're not super fit.
How are you all doing? Are you staying fit?
**Harshit Kushwaha (OpenTelemetry)** 02:43 I'm not gonna knock out.
**Michael Bushe (Mindful Software, LLC)** 03:08 Who's got submitted for what? I was just looking at my pending computer, but…
**Robert Magnusson** 03:26 Do we… do we start?
**Michael Bushe (Mindful Software, LLC)** 03:28 Yeah, let's start. I just submitted a follow-up review on the any value on the API.
Harshita, I saw you got… you fixed up that other one really quickly, that's… that's really great. This one… this one's pretty easy, too.
**Harshit Kushwaha (OpenTelemetry)** 03:47 And…
**Michael Bushe (Mindful Software, LLC)** 04:00 Robert, you want to tell us about SIMCOM?
**Robert Magnusson** 04:03 Yes.
Yeah, so I started working on… When the SamCon used a bit, the draft PR, the 15, as inspiration.
And went, like, really slowly, step by step, to figure out also what it all is.
I'm at the point now where I… I have it all hooked up on just a private brand so far.
But I'm trying to figure out how should I generate the actual pipes now, like, which path to take there, I'm not sure. And also, like, my back and forth with AI didn't really come out on a clear winner. Like, do we want to have them as… just… Like, fix the… Constance?
Or the one that's also smart typing with, like, enum types, I think that's what,
**Harshit Kushwaha (OpenTelemetry)** 04:57 What do you think.
**Robert Magnusson** 04:58 What was in the draft PR15?
**Harshit Kushwaha (OpenTelemetry)** 05:01 Nope.
**Robert Magnusson** 05:01 Which has, of course, the benefit to get some sort of hype hints, like, what can I put there?
Where the constants are a bit more fixed, but…
**Michael Bushe (Mindful Software, LLC)** 05:09 Why wouldn't we do what we're already doing? That way we won't break people.
We have enums. We have typed… 50 nubs.
If there's a good reason not to, that's okay.
**Robert Magnusson** 05:23 No, the reason me and the AI came up with this is a bit tough with the extension, if you have some new custom value.
doesn't really fit with the… sorry, with the enum.
But I can also go down the enum pattern.
**Michael Bushe (Mindful Software, LLC)** 05:43 Hey, Harshit, can you, can you mute?
We're getting a lot of, A lot of feedback.
Back up.
**Robert Magnusson** 05:54 Yeah, I can, I can go down there.
**Michael Bushe (Mindful Software, LLC)** 05:56 Because what? Say it again, Robert? Sorry.
**Robert Magnusson** 06:00 Yeah, if you have some custom value, so I know the example that AIC kept bringing up to me is you have HP values, and you have postget something.
And you might have a future something else value you want to bring in there. If you have the enums as the fixed type for the parameters to the method.
it's tough to add a new value in there. If it's just a const string, you can put whatever string you want in there.
It seems also to be, like, spread out across the different languages.
**Michael Bushe (Mindful Software, LLC)** 06:29 Is this in the PR?
**Robert Magnusson** 06:31 I don't know if you're open, I just have it local checked, but I can open up a draft PR on…
**Michael Bushe (Mindful Software, LLC)** 06:36 I can't find it right now. What's going on?
**Robert Magnusson** 06:39 I can open it after this meeting and have a draft, draft PR for it.
I posted a comment in, in Otal Dart.
In Slack, sorry.
**Michael Bushe (Mindful Software, LLC)** 06:56 Okay, oh yeah, I caught the… I caught you doing that, and then… It was… I only… I saw, like, one message saying…
**Robert Magnusson** 07:04 Yeah.
**Michael Bushe (Mindful Software, LLC)** 07:05 You were going to work on it, and then I didn't look back, and when you ran.
**Robert Magnusson** 07:08 Yeah, you know, I do that all the time, no worries.
**Michael Bushe (Mindful Software, LLC)** 07:10 Me too, me too. Okay, so, okay, let me take a look at this now. Okay, so I started working on and looking into some kind of generation with Weaver, I'm basing it on top of PR14, so I have a core package structure in place, still exploring it, nothing pushed yet.
So, looking… so he's in Weaver for Generation. It generates Dart from CoreSim Comp from the new federated Client Registry.
**Robert Magnusson** 07:33 Yeah, and I'll just pause there, so that works pretty well. It just seems like they are sort of based off of… An unpublished table, Core.
I guess, because they needed some special version that was not in there yet.
So they are pinging to, like, a hash.
And not the released version, of course, so I just went the same path, so that I can get… get the client semantics.
**Michael Bushe (Mindful Software, LLC)** 07:57 here… here's… here's what we want to do. We want to… we want to do whatever we're doing now first, and then we'll catch up. They're not released yet, and they're still… that's still…
**Robert Magnusson** 08:08 Yeah, definitely in development, fair.
**Michael Bushe (Mindful Software, LLC)** 08:10 Yeah, but they are… but it's good to look at what they're doing to make sure that what we're going to do is going to fit in there. We don't want to block ourselves off.
But, yeah, let's just try… let's just try to get ours and ignore them for now, and then maybe we'll wind up deprecating some of our stuff, but I don't think we have very much in there that's not gonna be the same.
**Robert Magnusson** 08:33 Okay, yeah, so the goal is sort of, like, get this working, and that it can just be swapped in in Dartastic API-ish.
Right. Get it as close as possible, because I was going down the path to make it as official as possible, close to the… to the… sorry, to the client.
spec, but then I'll go the other path, and we can just change it then later to be…
**Michael Bushe (Mindful Software, LLC)** 08:54 If they were at 1.0, totally, but they're not They're talking about going to 1.0, and I still… I still think it's too early.
**Robert Magnusson** 09:02 Okay, no, sounds good. Then you can stop reading the rest of the post, and I will just go that path.
**Michael Bushe (Mindful Software, LLC)** 09:07 Okay, so we'll just get… okay.
Is there something that… but I am curious about if there's something here I kind of made up what our structure is. I'm not in love with it, as far as con… as far as how does Dart express these enums?
I do like having… I think it came out okay in the sense that we have type-saved… we have… it was hard. It wasn't… it wasn't easy, but…
**Robert Magnusson** 09:36 No, I mean, that's a good benefit, to have the types saved, and get, like, hints, what should I put in here?
**Michael Bushe (Mindful Software, LLC)** 09:40 Right? If we don't have that, that's a big loss. But, so, is what you were saying that because we… because I did it the way I did it, that it's harder to change?
**Robert Magnusson** 09:53 Now, if you want to put in a custom value in some of them, like, if there is a fixed type, and you have some reason you want a custom value in there that is not in the enum.
I guess that can be… That can be a bit tougher. If you have the enum rule, it has to be the enum type, because you cannot easily extend enums.
**Michael Bushe (Mindful Software, LLC)** 10:12 You can't extend emails, I think that's a good thing, but what do you mean by a custom value? Like, if we wanted to have our own Flutter one, like Flutter app lifecycle, if that's not in there already, that might be in there already.
**Robert Magnusson** 10:24 No, I think that the example that they are, like, custom method on, recast method.
I don't know what you have, you want to have a… I probably shouldn't, but you want to have a… another post and get a delete, you want to have a blah.
If that's not in… in the enum.
It might be tough to pass that in there, then.
**Michael Bushe (Mindful Software, LLC)** 10:50 I'm configuring my Java and my Dart. Can't… we can always add a method to an enum, right? We just have to add it to the base enum.
**Robert Magnusson** 11:01 Yes, but if your enum is… maybe I'm also slower, if you have, like, something like this… Wait a second…
**Michael Bushe (Mindful Software, LLC)** 11:17 plain…
**Robert Magnusson** 11:17 Can you see the chat?
Oh, wait, the value there? I don't know why it's.
**Michael Bushe (Mindful Software, LLC)** 11:29 Is this A, B, or C?
**Robert Magnusson** 11:31 This will be B.
I don't know, but yeah, I guess… I'm not sure why it added the value there, because the value then makes it, I guess, a string only.
And then you can put in whatever you want there.
**Michael Bushe (Mindful Software, LLC)** 11:44 Yeah, this looks like gate.
Okay.
This is what Dartastic doesn't swim. What does Java do? Java and Go do this. Hold on.
**Robert Magnusson** 11:54 Yeah, I mean, this… cricket.
**Michael Bushe (Mindful Software, LLC)** 11:55 Yeah, well, that's weak. Okay, so Java should be doing what we're doing.
But they can't, because they started doing it what I would say the wrong way. I think Java supports what Dart supports, maybe I'm forgetting, but that's not… who wants to see a string get, right?
So…
**Robert Magnusson** 12:17 I don't know, that's, that's about, yeah.
**Michael Bushe (Mindful Software, LLC)** 12:19 I like what I… I like what we do, and what we're doing, and so B, and… The other… and it… but, you know, push back, but, the idea… all of our enums So, if you're gonna add something to a enum, you're gonna add it to all of them.
Right? And all of our enums extend… OTEL enum, hotel attribute, or something like that.
And so, if we were to do that, we could still do it. We would do it in the base class.
Which Weaver also generates, I think.
And, and that would just… and so everybody would get them at once.
**Robert Magnusson** 13:01 Okay, cool.
**Michael Bushe (Mindful Software, LLC)** 13:03 I get… if I… I would… it… we have get.value, right? I like the get. I like A better than B, right?
**Robert Magnusson** 13:16 Yeah, I don't know why I thought it… maybe I copied it in wrong when I was pasting that. I'm not sure why it has value, because value just makes it into a string, right? You want to have the type there.
**Michael Bushe (Mindful Software, LLC)** 13:29 I think what we have is… if I remember right, I'd have to look at it, but I… for sure, we have the TypeSafe one.
And so that would be… just…
**Robert Magnusson** 13:44 Yeah, they get, and I guess under the hood, it just picks it up, the string, from it.
**Michael Bushe (Mindful Software, LLC)** 13:48 forget.
So.
Yeah, now that I think about it, so this is where strings would just be really… would be brief… would be more brief. There's no get… Oh, wait, oh, I see, hold on, hold on. Set attribute, let me think about this.
So we have… right, here's the difference, and I'm not terribly fond of this, and that's every time we have to say .key.
And that's extra fluff, and we're the only ones with that fluff.
I'll think about this further. I want to… I have to dig into the API. We could dig in it together, but it…
**Robert Magnusson** 14:28 Yeah.
**Michael Bushe (Mindful Software, LLC)** 14:29 The rest of the 15 minutes.
**Robert Magnusson** 14:31 No, no, but I think it's also a good hint, what you said, like, we want to keep it compatible with with the Jarcastic API.
So we can just swap it in this now, and then we can make it client compatible when clients are out of development.
Let's just go that path.
And then we can see how she's…
**Michael Bushe (Mindful Software, LLC)** 14:54 Yeah, let's do that for now, and then we can figure it out. It won't be 1.0, but if we… if we change this…
**Robert Magnusson** 15:01 Yep.
**Michael Bushe (Mindful Software, LLC)** 15:02 And it's just a huge downstream change, and for everybody.
We do… we do have the keys. What is the value?
Set attribute.
**Robert Magnusson** 15:14 Yeah, I'll do this at the beginning of the week, I guess that's…
**Michael Bushe (Mindful Software, LLC)** 15:18 Oh, good.
our API, that's just… Yeah, there'.
**Robert Magnusson** 15:23 This was my draft with the generation.
The Weaver generation.
It went down a few different paths.
**Michael Bushe (Mindful Software, LLC)** 15:32 So this is, like, these are all the…
**Robert Magnusson** 15:36 it gave me, like, the suggestion. If we go this path, and we generate types like this, this is how probably the API would look like. And if we go that, this is how the API is gonna… is gonna look like.
**Michael Bushe (Mindful Software, LLC)** 15:50 Oh, I see what this is saying. This is… what confused me was the word get. Okay, so it's not a getter, it's… I thought that really weird. It's the.
**Robert Magnusson** 15:58 That was, like, a bad example.
**Michael Bushe (Mindful Software, LLC)** 15:59 Kathy.
**Robert Magnusson** 16:00 Post, or get, or the.
**Michael Bushe (Mindful Software, LLC)** 16:01 Yeah, okay, okay. Right. Yeah, so… and the value versus just saying get. Okay, so I see… now I see kind of what you're saying, so this… we could at least get rid of the… it would be nice… I like A better, right?
A shorter. I would love to be able to do that.
**Robert Magnusson** 16:22 Okay. Yeah, I can, I can…
**Michael Bushe (Mindful Software, LLC)** 16:26 Do we do it now? Maybe we should do it now. I don't… I don't know.
Maybe earlier is better.
How do we do, A?
**Robert Magnusson** 16:35 But then you cannot just swap it in out of the box, and I guess, yeah…
**Michael Bushe (Mindful Software, LLC)** 16:38 No, that's a…
**Robert Magnusson** 16:39 mine, I guess.
**Michael Bushe (Mindful Software, LLC)** 16:40 Yeah, we'd have to take the hit.
all the way down really early, and everybody would break. But, I mean, everyone's got to break sometimes.
**Robert Magnusson** 16:49 That's so much effort, I can just go down both paths, and open up two PRs, and we can just, I can show you how it looks like, and then we can… Have an offline discussion.
**Michael Bushe (Mindful Software, LLC)** 17:00 Okay, okay. Yeah, that'd be, that'd be good.
**Robert Magnusson** 17:04 I'm sorry. This cough.
Right.
**Michael Bushe (Mindful Software, LLC)** 17:10 It's better to break things early, right, while there are fewer users. We're only gonna… if we break it later, that's just gonna break more people. I don't think these are used in the API or the SDK, it's not us.
That uses them at all.
Except in tests.
**Robert Magnusson** 17:30 Yep.
**Michael Bushe (Mindful Software, LLC)** 17:30 But I also think that I tried to get to A, and I couldn't get there, but maybe you have a better way.
**Robert Magnusson** 17:38 Yeah, I will… sorry, I will… I will give it a go, and see how it goes.
Hmm.
**Michael Bushe (Mindful Software, LLC)** 17:46 Okay, good. Now, cough away, I'll… maybe I'll finish off.
So… I, I haven't… I think in the past… so again, I'm, I'm, been really slow this past… this whole month.
And hopefully, usually Thanksgiving weekend is my, my, is my banger weekend for doing, open source. But I don't… that's probably not going to be this true this week… this weekend either, because I… I have, some important things coming up. But, I do think we might get some help in December, and I think we'll be able to pick up the base more in December.
Bloomberg? I don't know if anyone saw, maybe it was just you and I that would have seen it, Robert, but Bloomberg is doing a second round of… I forgot what they call it now. It's some… it's… it's… I think the way this works is it's some kind of mentorship program where we're mentoring.
are mentoring them, and they're coming in and contributing to the various OpenTelemetry projects.
So, I'm on that list, and maybe we can recruit someone from Bloomberg to help us.
On the other hand, there's so many interesting projects, and Dart and Flutter is so… such a corner.
case, but yeah, I hope, I hope we get somebody, especially because, sure, there may be a lot of interesting projects, but working on an SDK, especially in still kind of an early form, I think is a good opportunity for anyone.
**Robert Magnusson** 19:34 Yes, definitely.
**Michael Bushe (Mindful Software, LLC)** 19:35 And so, and so on.
I haven't got… I haven't even looked… I tried to get to… again, this time I ignored the OpenTelemetry repos, so I can try to go to API and SDK. We've got, any value was merged, so I… I really… that was a really big one. Thank you, Harshit. And I'm glad we at least got that one going. There's been a couple more additions, and Harshit not only do I have that, I have that, review… you have a second… you had a second PR on it, we… I reviewed it, you fixed it, I reviewed it again, but I also probably have 3 more follow-up PRs on this. I also… I have… a list of, I believe, 17 PRs that I have not listed yet, because as I exercise it, I see certain things, that I think we haven't had listed yet, so… At least I've been doing that kind of work, and and you haven't seen it, but you should see that when I get back to things, especially when only a couple of them were in the API, almost all of them are in the SDK.
So, I haven't gotten a look at anything in the SDK. If there's other important ones, do we want to take a look and review them?
**Robert Magnusson** 20:48 Yeah, we can look at it. I think, like, in… in OpenLimit Dart, there is not real… oh, should we just start?
I think there's, two… in OpenTelemity Dart.
**Michael Bushe (Mindful Software, LLC)** 21:09 We have 97 PRs?
**Robert Magnusson** 21:13 On what? On the SDK? Because I think on the API and the…
**Michael Bushe (Mindful Software, LLC)** 21:17 Oh, the SDK alone?
Where do these come from? Are these all from the… are these still from our tracking PR?
Lisa.
**Robert Magnusson** 21:31 I don't know, I didn't really look in the SDK last week, I was also just trying to… I spend my time on the… On OpenLimit Dart and the API.
But should we start on the open Dart, like, the lowest?
Number one, depends how you look at it, what the wall size, but…
**Michael Bushe (Mindful Software, LLC)** 22:01 OpenTelemetry… OpenTelemetry Dart. Yeah, you want to start there?
I just had that right there.
**Robert Magnusson** 22:06 That's okay.
**Michael Bushe (Mindful Software, LLC)** 22:07 I think they're all, like…
**Robert Magnusson** 22:09 I mean, there are only 3 PRs, the one is the draft, and the draft PR, I'm sort of basing my… my semantic PR off of. So it's just two PRs, the bootstrapping of the workspace with the folder structure and the basic CI pipeline.
From Yousef, the 14.
**Michael Bushe (Mindful Software, LLC)** 22:31 What are we looking at? I'm looking at OpenTelemetry, OpenTelemetry Dart, and I'm seeing, 1, 9, 10, and 19.
**Robert Magnusson** 22:42 1 and 19. Wait, I can share my screen.
**Michael Bushe (Mindful Software, LLC)** 22:45 Yeah, please.
Oh, issues, issues, sorry, I'm looking at issues, you're looking at pull request.
**Robert Magnusson** 22:53 IS pull request.
**Michael Bushe (Mindful Software, LLC)** 22:54 Okay, sorry, 14, 15, 18.
Okay, great.
**Robert Magnusson** 23:01 There is. Yeah, and I think this one, the 15, that's the draft.
that's, I guess, paused, and I will base my work… I am basing my work, sort of, off of this one.
**Michael Bushe (Mindful Software, LLC)** 23:11 14. Is 14 ready to go?
**Robert Magnusson** 23:16 I think from… sorry, from my point of view, I think, I mean.
We went back and forth a bit. There was first, like, this placeholder, awesome… generated files, and I think now it's in good shape.
It has a basic pipeline.
That you set up a… a basic check on things. I think also this was your last feedback to break out, The version number, and not have it copy-pasted.
And then just have the core folder structure set up.
with more or less empty, that you sort of, placeholders.
And this, I guess, will be the starting point for the next PR I'm working on, but I will hook into this. So… I think it's in good shape, but feel free to have another.
Another look. Sorry.
**Michael Bushe (Mindful Software, LLC)** 24:11 I'll try to get this merch today.
You already approved it.
I'll go through it one more time. It looks like if you can resolve the… if you can resolve your issues in here, Robert.
**Robert Magnusson** 24:23 I mean, like, just, okay, yeah, I will do that.
**Michael Bushe (Mindful Software, LLC)** 24:27 There's just a couple. Then I will resolve mine, which I… which already I've resolved one that I can see is done.
Yep.
**Robert Magnusson** 24:35 Okay, I'll do that after this.
**Michael Bushe (Mindful Software, LLC)** 24:36 That'd be great.
**Robert Magnusson** 24:38 Cool. And I think this is, yours, maybe you wanna… Give a brief…
**Michael Bushe (Mindful Software, LLC)** 24:45 What? What is this?
What the heck is this? Oh, let me… oh, yeah, okay.
Well, this is… this is… what?
I thought this would have to be based on 14, too, right? Well, this affects 14, You approved it? I can just go ahead and squash and merge it? Oh, this is just one… this is just the… gotcha.
**Robert Magnusson** 25:10 This is a dock system.
**Michael Bushe (Mindful Software, LLC)** 25:13 Done. That's squashed and merged. Yep.
**Robert Magnusson** 25:19 Cool. Yeah, then that's both of us go over and close… Review and resolve the open issues, and then we can see if we can get this… All the doors.
**Michael Bushe (Mindful Software, LLC)** 25:33 Yep, okay, good, that's in good shape.
**Robert Magnusson** 25:37 And then we have… Alright, hope.
Open Zoom API.
Only two PROs open.
Most not sure, like, the push here, how much we should push. I mean, it's great to close gaps and get submerged, but I still like to think, like, if people contribute here, their contributions are a bit lost.
like, they're not lost, they are still in the… in here, but they don't get credits for… for CNCF work.
**Michael Bushe (Mindful Software, LLC)** 26:16 I… I think what I want to do is, you know, I want to see that… I don't… I'm gonna try to make that… I'm gonna try to make it so that everybody gets credit for that. I think the way to do it is to… I don't even know, I… again, this is git foo that I might not have, and maybe I'm wrong, but I think we could… Take all these commits, And… and because we have a… A different, directory structure?
We need the directory structure first. We could pull all these commits Into the other repo, and then they would show up outside of our new directory structure, and then we could just move them.
Although the pull request would be a little different.
**Robert Magnusson** 27:08 Lape.
**Michael Bushe (Mindful Software, LLC)** 27:09 Hi, Happy Thanksgiving.
**La Pyae oo** 27:10 I don't know? Yes, yes.
Okay, I'm gonna remove the new revolve, yes.
**Michael Bushe (Mindful Software, LLC)** 27:16 Yeah, that'd be… this is… this is great to… to… we could put the pull request here in the API. This is consistent… you already had a pull request template.
In the, OpenTelemetry Dart, correct?
**La Pyae oo** 27:31 That's alright, yeah.
**Robert Magnusson** 27:32 Yes, I think we march on there.
**La Pyae oo** 27:37 But, I didn't complain.
request, and open to the mapping.
Yeah.
Okay, okay, I know.
I was…
**Michael Bushe (Mindful Software, LLC)** 27:51 Oh, that was Harshit. Oh, I see. Okay.
Well, you're gonna lose a little credit here, I think, on this one, because it can't be true. But what you can do is, if there's any differences between your PR and this API in this pull request template.
take a look, and if there are any differences, then make another PR, and we can make it better, and you'll get credit that way.
**La Pyae oo** 28:15 Okay, okay.
I know.
**Robert Magnusson** 28:21 Yeah, but I guess we might still be stuck there, like, we can't really lift over code yet, right? Until we hear back from Severine on the legal stuff.
Like, we can generate new, but we cannot really move stuff in yet, right?
**La Pyae oo** 28:37 Actually, I forgot to move to new APIs. I'm still, again, on.
My, mindful software, mindful report, yes.
Okay, thank you.
**Michael Bushe (Mindful Software, LLC)** 28:54 Yeah, just to… you can just commit to the Mindful Repo API. We'll… for the request template, it's hard… it'd be hard to get, We're not gonna pull that over, right? I think. Yes.
I don't know how it's gonna work. That's probably be.
**Robert Magnusson** 29:12 Yeah.
**Michael Bushe (Mindful Software, LLC)** 29:12 That should be my next… my next step.
Pulling this all in.
**Robert Magnusson** 29:18 Yeah, so…
**Michael Bushe (Mindful Software, LLC)** 29:19 Maybe I'll cherry-pick… maybe I'll cherry-pick some of my commits, because… has everyone signed a CTA?
**Robert Magnusson** 29:29 the CTA, call to action.
**Michael Bushe (Mindful Software, LLC)** 29:32 Know the… is that what it's called?
**Robert Magnusson** 29:35 the, the CLA, no?
**Michael Bushe (Mindful Software, LLC)** 29:37 Cla? CLA, CLA, that's what it is.
**Robert Magnusson** 29:40 I'm not sure, not much, but the license agreement that… but you… don't you get, like, a… is it not part of the pipeline? You have to sort of agree to when you open your first PR? You have… you get, like, a… Or maybe not.
**Michael Bushe (Mindful Software, LLC)** 29:52 Not on my repo, I think. But I think every… right? But I think everyone who… Everyone who has… who has a title who is a maintainer. I think every… everyone who's in the SIG had to do it.
Yes! Love it!
**Robert Magnusson** 30:10 They remember something, yes, yeah.
**Michael Bushe (Mindful Software, LLC)** 30:12 Right? You… when you signed up, we had… you had to go through a few clicks and accept the agreement.
Harshit, you think you did that too, right?
**Harshit Kushwaha (OpenTelemetry)** 30:22 Yeah, everyone in the OpenTelemetry had to do that to count their contributions.
**Michael Bushe (Mindful Software, LLC)** 30:28 La Pete, have you done that?
**La Pyae oo** 30:29 No.
No, I… I didn't done that, yeah.
**Michael Bushe (Mindful Software, LLC)** 30:35 See if you can figure out what we're talking about, or ping me, send me a message, and I'll help you along.
**La Pyae oo** 30:42 Thank you.
**Michael Bushe (Mindful Software, LLC)** 30:44 We don't have a really big group. We're, we're, so there's not many… not many people that sign it. I think that's the big thing.
The other big thing is gonna be, getting rid of all the… authored by Claude that I had in there for a couple years. So, we'll have to figure out how to do that.
You know what? I'm not gonna… I'm gonna forget again if I don't put… I'm gonna make a new issue here.
The OpenTelemetry Dart.
Well, there's this kind of issue? This is… This is, Migrate.
My great, commits.
Existing repo.
into… Hotel, with credit.
Alright, I have… I at least have this up.
And we're over by our 2 minutes. I'll put this… I'll put this… as long as I have an issue for it, then it's on my list, and I'll remember how to do it. I suppose we can… Yeah, let me… and then I can ask… I can ask, I… I guess there's a whole bunch of follow-ups. We have legal issues, we have credit issues, we have… Approved by Claude Issues.
Okay, alright, I'll… this is gonna… this is gonna take a while. Okay.
Alright, well…
**Robert Magnusson** 32:30 But the next goal… sorry, just one wrap-up. I will try to open up, like, the draft period for the… semantics, and going down, explore two paths, and do, like, some validation, and then we try to go over you and I, Michael, I and you, you and I, yeah, we go over and resolve that and get the Yousef PR merge ready.
And can I just say one last fun thing?
Do you have, like, 2 seconds, 2 minutes?
**Michael Bushe (Mindful Software, LLC)** 32:59 Yeah, sure, I can stay, yeah.
**Robert Magnusson** 33:00 I'm exploring Flutter on Raspberry Pi. It's so easy to build Flutter. Like, I bought this, like, copy of a replica of a Game Boy, and I have Raspberry Pi in it, and I've been, like, a music player for my daughter.
and everything built in Flutter, it's so cool. And I'm trying not to get OTELTEL in there also to get data collected.
**Michael Bushe (Mindful Software, LLC)** 33:22 That's totally awesome. That would be an awesome demo. That'd be a really great demo.
**La Pyae oo** 33:25 No.
**Robert Magnusson** 33:26 I mean, it's a good way also to learn, like, the missing pieces, because I already… I tried it with our Ferro Flutter, the Grafana, our wrapper around hotel, and it already had, like, issues it doesn't report. It only reports, like, metadata for iOS and Android. Like, the best way to find these bugs is, like, just have a hobby project and build on it.
**Michael Bushe (Mindful Software, LLC)** 33:42 That's super, that's totally awesome. Wicked.
Nice work.
**Robert Magnusson** 33:49 Cool.
**Michael Bushe (Mindful Software, LLC)** 33:51 All right, everybody. Thank you very much. Thank you.
**La Pyae oo** 33:55 I will send the message to you.
Perhaps.
**Michael Bushe (Mindful Software, LLC)** 34:01 Yeah, okay, sure, yeah, please do.
**La Pyae oo** 34:02 Fair enough.
**Michael Bushe (Mindful Software, LLC)** 34:03 We'll chat about that. Okay, all right, thanks a bit.
**La Pyae oo** 34:06 Can we buy?
**Michael Bushe (Mindful Software, LLC)** 34:07 by him, too.
