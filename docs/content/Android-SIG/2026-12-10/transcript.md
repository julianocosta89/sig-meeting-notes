SIG: Android SIG
Date: 2026-12-10
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Vishwan aranha** 00:11 Hey, Jason, morning.
**Jason Plumb (Splunk Inc.)** 00:16 Hey, good morning, how are you?
**Vishwan aranha** 00:18 Pretty good, how about you?
**Jason Plumb (Splunk Inc.)** 00:21 Still hanging in there, it's so early. Not a morning person.
**Vishwan aranha** 00:27 Do you have a lot of meetings today?
**Jason Plumb (Splunk Inc.)** 00:30 I do, and they usually pack toward the mornings.
But, like, Thursdays, I have… this SIG meeting and then the Java SIG meeting back-to-back, so… It's kind of a lot.
**Vishwan aranha** 00:41 Hang in there, just, one more week to go, and then I guess we are off for two weeks, most of the people.
**Jason Plumb (Splunk Inc.)** 00:47 Yeah, yeah, exactly.
Welcome back, Cesar.
**Cesar Munoz** 00:59 Lowe.
**Jason Plumb (Splunk Inc.)** 01:00 Hello.
Getting set up here.
Yeah, I front-loaded a few topics that I thought of, like, during the week, Just as I was scratching at stuff.
If anyone else has stuff they'd like to add, please do.
Alright, well, the first item is mine. There is a… there is a PR… I think this is how I got onto this, is because there was a PR that is doing something with the instrumentation API, and I was surprised to see that we have… this extension function that is, targeting the OpenTelemetry instance, or interface, and adds this, open… Jesus, I didn't even link to it, but it adds… I'll just pull it up. I can't describe it. My brain is not here yet this morning. Let me have a sip of coffee.
Yeah, so this thing, right? So, you can call .opentelemetry Kotlin and get the pure Kotlin interface, which I think I understand the intention behind it, Like, not wanting to have… exposed job interfaces is a stated goal, and I think we're all aligned on that. This is one way to do that.
It seems weird to me, though, to have… extension functions, and I can elaborate on what I mean by weird, I think. Seems… it seems weird to me to have extension functions on core, core's the wrong word, that's an overloaded term, to have Extension functions on important key interfaces.
and I consider the instrumentation interface one of those, and I think there's a PR that's kind of doing the same thing, where it's using some… it's leveraging some extension functions to update the… instrumentation API, which, you know, is not only for us, right? We expect other people to be writing their own instrumentation, and that should be accessible. And… I'm curious what other people think of this, or… why or how I'm short-sighted in thinking about how we're… how we're using extension functions.
In the meantime, I'll see if I can pull up that PR. Go ahead.
**Cesar Munoz** 04:09 No, I just wanted to… I'm not sure if I fully understand… Dude.
Are you talking about that extension that already exists, or a new one?
**Jason Plumb (Splunk Inc.)** 04:23 So I think.
**Cesar Munoz** 04:24 Talking about this one specific…
**Jason Plumb (Splunk Inc.)** 04:26 Yeah.
**Cesar Munoz** 04:26 Yeah.
**Jason Plumb (Splunk Inc.)** 04:28 This… This PR is also targeting… the Kotlin API. So, like, this is… I think this maybe demonstrates the example of this, right? So…
**Cesar Munoz** 04:41 Got it.
**Jason Plumb (Splunk Inc.)** 04:41 If you take one of these, like, navigation… Right, so instead of calling OpenTelemetry.
the instrumentation now calls OpenTelemetry Kotlin, I mean, assuming this merges, right? OpenTelemetry Kotlin, which is great, because then, like, the logger provider is the… Kotlin version of the logger, and not the Java version. So it's decoupling us from a strict binding to the historical strict binding to the Java APIs.
Right, and what this is doing long-term, this is one way of allowing us to distance ourselves, or put another layer of abstraction between this implementation, like the navigation emitter, no longer depends, then, on these, Java API classes, or Java APIs.
interfaces. Instead, it's purely the Kotlin versions, right? And so, when PRs like this land, I'm a little… I'm sensitive to, or I'm concerned about this, because it is an extension function.
**Cesar Munoz** 05:53 The one that you mentioned, that you showed at the beginning.
**Jason Plumb (Splunk Inc.)** 05:56 Yes.
**Cesar Munoz** 05:57 Right? Yeah.
**Jason Plumb (Splunk Inc.)** 05:58 Yeah, it's this one.
**Cesar Munoz** 06:00 So, I mean, the extension is already there.
And, you say that by adding those… Usages to the instrumentations.
Like, what else are we adding?
Aside from… so by adding this… by using this extension, are we adding, like.
Extra dependencies or something to the instrumentations, or…
**Jason Plumb (Splunk Inc.)** 06:30 Yeah, I think I'm less concerned about the number of dependencies. I mean, I think you have to take one… on the extension? Yeah, so, like, you have to take… in order to leverage that extension, you have to take a dependency on that extension.
But that's, you know, that's not too bad.
But what I think it does is it provides us with, I think, a weaker interface on our OpenTelemetry RUM… whatever the main object is here, right? This OpenTelemetry room, and has a… I think it's a weaker interface now.
Because if you look at it, you just don't know where this stuff comes from.
I think it's harder to decide or discern where it comes from, and you can have two different… I mean, hopefully it's… hopefully, the interface deprecates the old one.
**Jamie Lynch** 07:23 So, I don't mean it deprecates it, so a bit of context. Yeah. I think we originally just added this module so that folks could opt into it if they wanted to use it externally, and we're basically using that same Extension function.
For the purposes of using… OpenSelemetry Gotham within, instrumentation.
So… Yeah, I think if there's a concern with how it's written, we could create some internal interface that… Users for type.
And Ben, yeah.
**Jason Plumb (Splunk Inc.)** 08:04 So without this being deprecated.
Anna, still very much depending on the Java APIs, do we have a… like, do we have a strategy for how we will finally separate those things? Like, is the end goal… I mean, I assume the end goal is to just have everything be Kotlin.
Are we aligned on that?
**Cesar Munoz** 08:29 Yeah, that's what I understand. Okay. So, is the point that you would like to just swap it?
the Java API by decoding right away, instead of relying on extensions, or…
**Jason Plumb (Splunk Inc.)** 08:41 So I don't think you can do it right away, because we have stable interfaces like this one, stable.
**Cesar Munoz** 08:47 Yeah, yeah.
**Jason Plumb (Splunk Inc.)** 08:47 expose Java APIs, but it is something that we can do in a major version bump.
**Cesar Munoz** 08:53 Well, I guess that would be one of the things that we will do, I guess.
In a major bump, bump, we'll swap them.
So…
**Jamie Lynch** 09:03 There's, sorry, there's also the option I think OpenTelemetry Kotlin does create a lot of Java bindings, so if we did want to retain that Java, API, Recode to keep it.
And basically swap out the implementation.
As an option.
**Hanson Ho** 09:24 We can ensure.
**Jason Plumb (Splunk Inc.)** 09:25 I thought we were… I thought it was more exciting to just use the pure Kotlin APIs, too.
**Hanson Ho** 09:33 Rather than…
**Jason Plumb (Splunk Inc.)** 09:33 I think we're less concerned with the implementation.
And more about the APIs is the first step, and then the second step is swapping out the implementation.
**Hanson Ho** 09:43 So I think having a… so, if we're talking about 2.0, having the default be, the Kotlin implementation, and having a deprecated version that returns, the Java implementation through the Kotlin… Java API through the Kotlin implementation, that would satisfy the, let's not… Pull everything out.
right-of-way thing. And yet, create this you know, forward-looking interface that is all Kotlin. And where the inter… the… I think the, extension functions come into play is basically allow something… someone to use now whether Deprecated or not, you know, we can talk about that, someone to use something that's not the Java API to do Java API stuff, so it's a way of, like, hey, depend on this.
We don't tell you what it is, but it kind of uses, you know… and then kind of, like, a softer landing spot, so folks who are using things that were explicitly on Java API no longer need to depend on Java API. And those that do explicitly want to depend on Java API will have a deprecated way of getting that in 2.0.
I think this is true.
**Cesar Munoz** 10:55 So we need… I'm not sure we need to add deprecated stuffing tool, to be honest, it's like… It's a new, major version, like…
**Jason Plumb (Splunk Inc.)** 11:06 Yeah, what I'm getting at is we could deprecate it and prepare people for the 2-0 change, right? So if we… I'm just gonna talk this through. If we deprecated this field… And we had another field called OpenTelemptry Kotlin, whose type was the Kotlin interface.
Then the extension doesn't need to exist, and it's not an extra import, and someone looking at this could pretty quickly see… it's maybe confusing that there's, like, two ways of essentially getting the same thing.
But one is the Kotlin version, one's the Java version.
If, for some reason, you're still writing Java apps on Android in 2027, then maybe you stick with the Java one in the short term, but our long-term idea is to just be purely Kotlin, and then we do the 2.0 bump.
We just removed this deprecated one.
**Cesar Munoz** 11:57 Love that.
**Jason Plumb (Splunk Inc.)** 11:57 And then we rename… and then we probably rename the Kotlin one to just be OpenTelemetry again.
**Cesar Munoz** 12:02 And we'll probably still have to maintain the version 1 anyway, so… Yeah. …people can still use it.
**Jason Plumb (Splunk Inc.)** 12:09 I haven't fully thought it through, and that's why I wanted us to have a discussion around this, like, does the extension make that process of normalizing on… on Kotlin easier?
**Cesar Munoz** 12:24 Well, I do remember when this was added, So I think the idea of… swap into Kotlin.
Has become clearer.
recently, but if I'm not mistaken, I think when this was added, it was kind of like a… I guess a gentle way to add some access to the Kotlin APIs without being, you know.
**Jason Plumb (Splunk Inc.)** 12:53 Totally.
**Cesar Munoz** 12:53 you know, yeah, intrusive, I guess, about it, or adding, you know, dependencies for people who might not need them, so… In that sense, I think it does help, and… So… what I'm trying to understand is that Are you… I'm trying to find out if I understand.
what, what… what your concern is. So you're saying that it's probably ideal to just add the API into the actual interface right now, and so that way users can easily find it, or more easily find that, that there's a Kotling API available.
And start using it right away. So you think it's kind of, like, obscure to have it as a… Extension.
Right now?
**Jason Plumb (Splunk Inc.)** 13:46 Yeah, not… I'm sure I'm doing a terrible job this early explaining myself, but… yeah, it's not so much that it's obscure as it's just… it's, it's kind of magic, like, it hides the fact that you can… or that there is, under some cases.
this… this Kotlin field on here.
And it's… It's totally a side effect of importing a dependency.
Which is just the nature of extensions, right? Like, that's just kind of, like, how they work.
Like, stuff just… stuff that wasn't there just shows up there. And that's fine, but, like, it feels strange to me… And hopefully I can articulate why, but it feels strange to me to have… Are all of our instrumentations, then, depending on that extension?
I think I'm less concerned about it being an extra dependency, I think that's fine.
But it's, like, we have this instrumentation API, and now we're kind of, like, not using it.
Is what it feels like.
I know I'm conflating instrumentation API with, like, the OpenTelemetry Realm API, but, like… We have the OpenTelemptry Realm API, and we're not using it.
**Hanson Ho** 15:03 Well, the extension seems like a soft landing spot that gives someone a softer way of switching, if we're totally okay with a more hard switch, and a bigger refactor, then we can just say, here's the Kotlin API, go ahead and do this yourself.
if that's what we want to go, I think that's okay, too. It's just how soft do we want to make the migration?
and, like, it's… a lot of this is just sugar, right? So there's no reason why you can't rebuild the extension yourself. Well, actually, no, there's probably dependencies, but, Yeah, I'd like to hear Jamie's take on this, because, I'm… I am not super opinionated about this, I think both will have their reasons.
**Jamie Lynch** 15:55 Yeah, I think I'd be very happy.
Yeah, just… switching, but… interface to the… Kotlin type instead of the Java type, if other folks are okay with that. It's only added as an extension for Basically, the purposes of folks being able to opt-in, and it kind of, like.
Yeah, in a soft way of accessing it.
**Jason Plumb (Splunk Inc.)** 16:24 Yeah, I mean, the way I kind of perceived it initially was that it was a way to, like, basically try out or evaluate the Kotlin APIs to make sure that they're doing what we need them to do.
And I suppose that wiring that up to instrumentation helps with that, too.
Okay.
I can't find that clock PR.
There was something around Android Clock as well.
I'm just not… Seeing it at the moment, maybe it merged.
The usages of Clock, because Clock is also a Java API.
I think there's… the extension introduces an Android clock field, and then the… anything that needs a clock can start to reference it through that extension as well. And… I don't know. I… I worry about, or I think that it could make our codebase harder to understand if we have too many extension functions, and I want to make sure that we have a clear roadmap for not.
just having extensions everywhere for the sake of doing Kotlin.
But I don't have a strong proposal. I definitely did want this to be a discussion. And if it's just me being, like, paranoid, you're like, Jason, it doesn't matter, like, it's… I'm fine with that answer. I totally am. I just want us to… I just want us to think about it for a minute, and we… like, you could also just say, shut up, Jason, we already have thought about it.
Catch up.
**Cesar Munoz** 18:07 Well, I mean, I do understand the concern of not wanting to I know that it's very easy to overuse extensions, color extensions. It's very easy, and to misuse them is super easy as well.
And, I just don't see that with the… instrument… at least with the instrumentation API PR case. I mean.
I haven't taken a look at the PR, maybe that's the reason why, but… I still haven't seen how the actual Android instrumentation API Gets… gets changed.
by this.
**Jason Plumb (Splunk Inc.)** 18:51 Yeah, I'm sorry, I think I'm conflating two different APIs. I've been using those two things interchangeably because… it's instrumentation that's being affected, or that this PR is instrumentation using the new field, it's not the instrumentation API. So I miss… I think I misspoke.
**Cesar Munoz** 19:08 I see, okay, okay.
**Jason Plumb (Splunk Inc.)** 19:10 It's the OpenTelemetry room.
API.
Which is our agent AP… is that our agent API?
I think it's our agent API.
**Jamie Lynch** 19:19 Yeah.
**Jason Plumb (Splunk Inc.)** 19:20 Yeah.
**Cesar Munoz** 19:20 Which, now that I think about it, it's kind of strange that it's named Rule.
In that code, yeah.
**Jason Plumb (Splunk Inc.)** 19:25 I saw that too, yeah. I think there's some history.
**Cesar Munoz** 19:28 That's right.
**Jason Plumb (Splunk Inc.)** 19:29 Like, that probably… oh, it's a… it's the test, that's why.
**Cesar Munoz** 19:32 Yeah.
**Jason Plumb (Splunk Inc.)** 19:33 It's the test… test rule.
**Cesar Munoz** 19:37 Okay, so instrumentation API is not changing, it's just that it's internally, these implementations are using the extension.
So… I mean, in that case… I really don't have a strong opinion, I'm not… Because it's, it's our code, so… It's not like we're forcing users to do the same.
At least for this case.
**Jason Plumb (Splunk Inc.)** 20:02 Right.
**Cesar Munoz** 20:03 Now, the clock thing, I don't know what's that about?
**Jason Plumb (Splunk Inc.)** 20:16 Okay.
I don't think I'm gonna lose any sleep over this. I just wanted… yeah, like I said, I just wanted to talk about it and make sure we have a direction.
I… Don't… Know if we have any written prose about our direction for… kind of separating from the API.
Maybe I'll make a stab at that, just so we have it kind of written down.
**Hanson Ho** 20:44 Hold on, sorry, what is our direction?
**Jason Plumb (Splunk Inc.)** 20:49 Our long-term direction is to not… to no longer be directly using the OpenTelemetry Java APIs in Android code.
**Hanson Ho** 21:00 Right. Oh, I mean, I mean, direction for the extensions, like, do we decide to remove it and make it a hard… make it a hard pivot to Kotlin?
**Jason Plumb (Splunk Inc.)** 21:08 I don't think so. I mean, I don't think I'm making a strong enough case to do that. I think this is probably just gonna continue.
**Hanson Ho** 21:14 Okay.
**Cesar Munoz** 21:19 And I think it's fine to do so… Probably without thinking too much about keeping deprecated Java stuff in 2.0 or things like that, because… We're still… or…
**Jason Plumb (Splunk Inc.)** 21:33 I think all the deprec… sorry to jump in. All the deprecations will be prior to 2.0.
And at 2.0, we would drop them, yeah.
**Cesar Munoz** 21:40 Okay, yeah. I misunderstood from Erin.
**Jason Plumb (Splunk Inc.)** 21:46 Okay.
Thanks for that discussion.
I think we've answered those questions.
Scissors back, so I'm gonna delete that. Boop!
Yeah, so this thing, I know this is a little bit contentious.
Right, so we have a PR that is kind of reintroducing this services API, I think, on the instrumentation API.
So… Oh yeah, so there was some change to this.
So there's a services-aware instrumentation, As a new… interface.
That instrumentations can then… be one of, instead of just an instrumentation. And if you're a services-where instrumentation, then you have a method called configure services. And so, yeah, this is a little different than, I think, when I added this comment to talk about it, so it has changed. So what this would allow, I suppose, is an instrumentation to opt into having services injected.
Which… Eliminates the need for every instrumentation to require services.
And… it does… I'm thinking out loud here, because I haven't really thought through this change, but it… We no longer kind of have one way of building instrumentation, there's kind of, like, two different ways. You can be one of these, or you can be one of these, or you can be both, I guess.
To me, that's a little confusing to an author, an instrumentation author, Yeah, has anybody else looked at this? I'm sure you have.
**Cesar Munoz** 23:42 Yeah, that's fair enough. I was… I took a brief look at it yesterday when it came back.
And I saw a… Proposal from the author.
That I think, makes it a little… A little better.
So… I think there's many topics here.
from what I see in the docs, it sounds like one of the questions is.
Why don't we want to expose services publicly?
which is… it's a separate… Question than, you know, what's the best way To provide this to our instrumentations.
And, and… I think what I discussed yesterday with the author, is the… It's the latter.
But regarding the former, So… I guess just for… I mean, we could do that.
My… problem is… With that, is that… So, services… To be honest, if we had… if we had, like, a… dependency, injection… Framework, or something.
That could do this easily for us, like, something like Spring Boot.
I don't know, services, or… I think that's the name for Springboot stuff.
It would be very easy, and probably wouldn't have to be discussing all this stuff, but the thing is that our instrumentations, they… Most of them, they have to interact with the… Android APIs.
And the problem with Android APIs is that they are… they're almost always changing. There's always some new ways to do things, depending on the ABI level.
Of the device that the code is running on, and things like that.
And so, sometimes, and I think we've all seen it.
before calling one of these Android APIs, we have to first check what's the OS, underlying OS, that the code is running on, so that we know which API to do the same thing we have to call, because it changed at some point, and now it's deprecated the old version, but you still have to use it for the old OS versions.
And things like that, and that's very annoying, to having to maintain when you… Copy it all over the place.
Over and over, and that was… I guess the first option.
Because… We have these modules that are separated.
So… Services was a way to have, like, a shared module.
for us.
to add these… grabbers for the Android APIs.
Where, whenever something changed in the Android API, We'll just have to change it once in these wrappers, and then automatically we get The same change everywhere else. And to me, that was way easier to maintain.
Than having to, you know, call context gets something all over the place, and then having to change it. Now, because now we have to use the context compat something, and then… and then it's… it's all a mess. So… that's what… the services… Which probably is a horrible name, to be honest.
**Jason Plumb (Splunk Inc.)** 27:37 It is.
**Cesar Munoz** 27:38 Interface was created.
But the thing is that if we expose this to users, then essentially we're kind of creating some sort of… API that we have to maintain, and that we have to kind of guard users.
from the changes that happen in the Android SDK, and that's… to me, that's… like, why? Like, we have a lot with OpenTelemetry stuff, so… That's why I wouldn't like to, expose more APIs than… than needed. Now, it… It's not… I guess… Easy, probably? Or… yeah.
to share these APIs internally, Across our modules, in a clean way.
And… like, we could do a different amount of tricks, and… which is… one of those is what the author of the PR is.
Suggesting to do, and that's fine.
But really, for me, and for the time.
that I was working on this, I was like, well, I mean, this could just be a singleton.
We only need one for the whole application.
So… Rely just in statics, which… I mean, at the end of the day, the dependency injection tools also rely on statics.
If you think about it, it's just that they generate those, but… But yeah, So this PR was, I think, Created out of, An issue that said that we had to get rid of.
Statics.
And so it involves everything, including that static.
And so… I guess it's fine.
to try to… I guess, work around, do some gymnastics to avoid using statics, which is what I think the Author is providing… proposing here.
So… so that's fine. But… To me, David.
overkill trying to do this, but it's fine, I mean, if somebody else wants to do it.
Not reviewed.
And, but yeah, on the point of… Why not to make it public?
I really wouldn't like having to maintain, like, a… middle ground between our users and Android SDKs stuff, so…
**Jamie Lynch** 30:21 So… I guess… the motivation for me behind creating the original issue before this PR was created was just to… avoid… having to have a singleton in instrumentation. Like, I wanted the ability to inject fakes or mocks into an instrumentation.
Though, I think now, looking a bit more at what instrumentation is actually using services, I don't feel like there's a need for services as a class to exist.
So, if you look at the services.kt, it's used by… for instrumentations.
**Jason Plumb (Splunk Inc.)** 31:07 Yep.
**Jamie Lynch** 31:08 So…
**Jason Plumb (Splunk Inc.)** 31:10 Yeah.
**Jamie Lynch** 31:10 There's only two properties on it. There's App Lifecycle, which does require AndroidX dependencies for basically checking When there's a foreground or background event.
We are using that in the A&R instrumentation and network monitoring instrumentation, basically to switch it on and off.
So… That, to me, feels like we just need… a way… Possibly… Yeah, it doesn't feel like the instrumentation needs the listener as such, it… I feel like we need maybe a different way of informing instrumentation, but… Like, you're about to go into the background, you should switch off.
And then the… Other usage is the visible screen tracker in… The activity and fragment instrumentation.
**Jason Plumb (Splunk Inc.)** 32:15 Yeah, so… I think, yes, I like what you're saying. I think this, is kind of what I was getting at with this statement, which is, I think each of these kind of, like, individual platform wrappers, these, like.
like, single… single use, like, the screen tracker and, like, the network thing. I think those are fine. Trying to bundle them all up under one umbrella or one package called services was… or service manager was, like, a convenience thing.
I think… the way I see it is that we have, kind of, Two things that… So, we… We have a need sometimes to… control or rap or sense know about.
When instrumentations are using some of these platform features, because it's part of what we provide.
And… by wrapping those, or providing a service, some sort of, like, abstraction layer on top of those platform capabilities, we can do that. The question then is, how does… how do instrumentations get that in a way that's consistent with each other?
And with what the agent is doing. And then at the same time, How do we not require… So the two things I was getting at is that we have an instrumentation API, it used to have services coming in, and people, didn't like that because they didn't want… they wanted to be able to use one of the existing off-the-shelf instrumentations in their distro without having to create an instance of services.
They're like, hey, I'm using Instrumentation X. It doesn't even use the services, but the API for me to even install it requires me to create a services.
And that's what… I think Serbi had this problem, where she was like, we want to use these three instrumentations in our distro, but every time we do that, we have to create this, like… we have to create a whole implementation of services that isn't even used by these instrumentations.
And then the opposite is also true.
If you're an instrumentation author, You need to be able to get these platform capabilities is what I'm gonna call them, but you need to be able to get these services in a way that's, like, consistent with all of the other instrumentation and the API. And by consistent, I just mean that you're not Jumping to the platform.
Like, you're going through OpenTelemetry to get some of these things where it's relevant or important to.
And so those two… those two things kind of come together, I think, at the interface, literally the interpretation interface. And I definitely understand where Cesar's coming from in not wanting to increase our footprint, and also not wanting to, like.
Duplicate every freaking… Android Platform API, which is kind of a slope that this leads down, and I'm also sensitive to that. But I don't have a great strategy for… Making it better right now.
**Cesar Munoz** 35:23 I suggest take a look at what the author of the PR provided. Essentially provided a way to inject anything.
**Jason Plumb (Splunk Inc.)** 35:29 Yeah, the thing that bugs me about this PR is just the… this. Like, that… this just seems… Okay, two things. This just seems clunky.
And then, in the case of some of these, having to implement both?
Like, this also feels… this feels strange to me.
**Cesar Munoz** 35:47 I think this is the… old version is not what we discussed yesterday. There's a new comment in the PR. Really? Whenever, yeah, when you can take a look.
I mean, if you think it can be further enhanced, then…
**Jason Plumb (Splunk Inc.)** 36:03 Isn't this your comment, the last comment here?
**Cesar Munoz** 36:07 Y… Yes, but it's, like, you have it upside down, so…
**Jason Plumb (Splunk Inc.)** 36:15 I know this is the new view, man.
so confusing, but I'm trying to get used to it, because… It's a long way.
**Cesar Munoz** 36:21 Further.
**Jason Plumb (Splunk Inc.)** 36:22 I know.
**Cesar Munoz** 36:23 I haven't… I haven't enabled this new view.
**Jason Plumb (Splunk Inc.)** 36:25 It's dangerous.
**Cesar Munoz** 36:26 This is the new… essentially, they're proposing using the instrumentation configurator.
SBI.
But, you know… Can have a look.
**Jason Plumb (Splunk Inc.)** 36:38 Oh, with a dependency provider, yeah.
Yeah.
Okay.
**Cesar Munoz** 37:01 Anyway, that's another option I told him that.
I like the idea.
So… But yeah.
the, yeah, the thing is that I wouldn't like to… duplicate code?
calls to the Android SDK.
And also, sometimes, I even… I've even… I don't remember even seeing… in some places that the Andre APIs When it comes to listeners.
I think there are some listeners for the Android… some Android APIs that they even have a limit on how many listeners you can register.
**Jason Plumb (Splunk Inc.)** 37:40 Yeah.
**Cesar Munoz** 37:41 There. Yeah. So… I think having a single place for us to Manage all of our internal stuff.
also helps with that. Otherwise, because there are… the counter-argument could be, well, any instrumentation can just Yeah, duplicate the code, because at the end of the day, it's another module.
But… then we'll be adding more stuff, I guess, on top of… the APIs, And by the way, no… nothing that it's provided by the services, which We might as well just change the name. And based… basically, the… the… what the author of the PR has proposed in the latest comment.
It kind of, like, removed the need to have a single Manager?
**Jason Plumb (Splunk Inc.)** 38:34 Yeah, yeah.
**Cesar Munoz** 38:35 Essentially, the manager was a way for us to access to all of these implementations from a single place, without having to… That's true.
Having to create a huge list of arguments on every constructor of information.
**Jason Plumb (Splunk Inc.)** 38:49 Yeah. Yep.
**Cesar Munoz** 38:50 But the way this… Person is, suggesting to do things now.
And it provides a provider.
You know, with the configurator.
the… Allows you to get instances based on the type.
So maybe in that case, we don't even need The manager, because we can get each type independently via the same place.
Which is the, what was the name? The provider. Dependency provider. So, that could be a way.
to enhance things, but… but yeah.
This one looks good to me.
**Jason Plumb (Splunk Inc.)** 39:31 Should we do another PR? Should we fork this PR, and then… And then see what it looks like.
**Jamie Lynch** 39:37 Yeah, I think… I'm definitely gonna try and throw together a draft VR to kind of illustrate the direction I'd like to go, because it's a bit different to this approach.
**Jason Plumb (Splunk Inc.)** 39:48 Okay What are you thinking?
**Jamie Lynch** 39:53 Basically… I would… Like, to have some sort of concept so that the instrumentation knows when it's in the foreground or background.
So it can… I'm set.
Listeners, basically.
Oh, so it can basically turn itself… Off.
Or something along those lines.
**Jason Plumb (Splunk Inc.)** 40:20 And that's… oh, I was already there. That's because, like, what we have in services right now is, like, we've stripped it down to virtually nothing.
Yeah. Yeah, so what… like, the only things that really are a service… and I just… so there was… there were two implementations in core, and I just broke that, because they didn't need to be. But so what's left is the visible screen… is this a service?
Yeah, so visible screen tracker.
And… the app Life's… Cycle?
Yes.
Those are the two remaining. And so by… I mean, yeah, so that's interesting. So making the instrumentation kind of, like, aware, you can, like… You can kind of pave over these two existing services, and they'll just kind of fall out of that.
**Jamie Lynch** 41:17 Yeah, because I think it is important that we still control the listener as an SDK. Right. But you can basically say, hey, you're about to go to the foreground now.
Do you want… or are you about to go to the background? Do you want to switch any expensive monitoring off?
**Jason Plumb (Splunk Inc.)** 41:34 Okay.
And we don't have any other, kind of, platform capabilities that we need to wrap, so, like, that I'm aware of yet, like, now.
So… I think that'd be cool to see.
**Cesar Munoz** 41:51 Yeah.
**Jason Plumb (Splunk Inc.)** 41:52 Maybe we also do it for, like, this thing, because this seems pretty easy to implement, just as, like, a straw man, just to compare.
Okay.
**Hanson Ho** 42:03 So, just to check, the end state, we don't want instrumentation having to, like, cast itself into a type of instrumentation and all that stuff, right? The whole, is Android instrumentation? Like, that's the part I object to the most.
**Jason Plumb (Splunk Inc.)** 42:20 Is the casting, or… and there's different… those different types?
**Hanson Ho** 42:24 Different types of instrumentation than having to do… the instrumentation being basically aware of the interfaces it needs to call from Or rather, what it is, and then figure out what it is, and… Like, that's all super messy, like, we can…
**Jason Plumb (Splunk Inc.)** 42:39 Right.
**Hanson Ho** 42:39 the dependency injection and all that stuff without That.
**Jason Plumb (Splunk Inc.)** 42:43 Yeah, that's the thing that makes me a little twitchy, is like, this feels kind of like… a minimal dependency injection framework of sorts, but it'd be cool to see it in practice. This makes me weird. I don't know.
I'm not convinced on this, but…
**Hanson Ho** 42:59 Yeah.
**Jason Plumb (Splunk Inc.)** 43:00 Yeah, it'd be cool to see in practice, though.
What's it called? The configurator? Internal Instrumentation Configurator.
**Cesar Munoz** 43:47 Well, I'd like to just add… That, whatever we do, Well, it's more of a preference of mine, but whatever we do, I like to find… abstractions?
for things, because I think it allows to expand to different use cases in the future without having to Breaking changes.
Now this is internal, so… and frankly, now that we have AI, I guess, refactoring internal code.
It's way easier.
So, maybe we can just ask an agent, change all of the places where this is done.
And make no mistakes.
But… The thing is that, I guess that's… Like, we have two… services implementations?
I think we had more.
And I think there are some places in the code where we are doing the… bail. version OS checks.
That might be good candidates for things that can just not leave In the wild, and instead, you know, be something that… We have, you know.
Place that we control centrally, but…
**Jason Plumb (Splunk Inc.)** 45:23 Through an.
**Cesar Munoz** 45:23 I guess we… Yeah, I guess, I guess… but I guess it's… there's… there's the… I guess the reason why I'm not… I mostly like suggesting this is because… Probably… If we only need these calls in very, you know, specific places.
And we don't need to reuse them, then it's probably… I guess, overkill to having stuff in an abstraction. So it's only what we need to reuse.
And it's fine, but I guess, ideally, it would be something that can expand.
**Jason Plumb (Splunk Inc.)** 46:06 Yeah. If we need.
**Cesar Munoz** 46:08 I do.
**Jason Plumb (Splunk Inc.)** 46:09 Yeah, I respect that, and that's kind of where services was initially, I think. That was part of the intention.
But without, that's been basically whittled away, and we're down to just those two cases, right? The visible screen tracker and the other thing. And… you know, we also used to have these, which are now internal services. These used to be in the services package, and they're not anymore.
And so, like, you know, periodic runner, that's not something that's even exposed, it's purely internal now. And then doing stuff with storage, getting at the cache for the… probably for disk buffering, that stuff, or maybe crash, too. That stuff is, you know, abstracted and encapsulated, but not exposed to instrumentations.
So, to your point, Cesar, what I think I hear you saying is.
When we encounter a case where some instrumentation needs to do one of these two things, there's not a great way to do it, because we don't have services anymore.
**Cesar Munoz** 47:10 Well, I guess that's the case. To be honest, I don't remember why the artisanal internal package, but ideally, every service that we have should be internal, from what I remember.
**Jason Plumb (Splunk Inc.)** 47:20 But for stuff that instrumentation needs.
**Hanson Ho** 47:23 Well, the reason why we have those services that are still services is because the existing use cases cannot, or did not refactor it.
to not depend on this thing that is kind of like an API. Right. So if there's a way to actually do what the original… the person who wrote the PR wants to do with the background, foreground stuff, and we can make that internal and don't have to worry about that.
And then the last one remaining is… is, is this, the… the screen tracker. If we get rid of those and get rid of services. And then, basically, when there's a shared API, it basically needs to either be exposed or completely, owned by the instrumentation.
And I think that that is probably a good model to have, like you said, Cesar. If the abstraction is something that's clean and other people might want to use, we'll make it, you know, exposed in the API that we have, that we give instrumentation.
Otherwise, if it's a one-off, well, even if it talks to Android, the instrumentation can own that.
I think that will basically give a true split versus, like, the way we had services before. It's kind of a mixture of the two. It's, oh yeah, it's implemented by this one instrument, or this one instrumentation, and we want to share it. Just drop it, and then it becomes, like, an API that we have to support, and it just becomes really weird, if we were able to not do that, and basically have actual APIs we want to support, and then everything else be one-off.
then we don't have to worry about this. Except now we have this… these two leftover things. And until we get rid of it, people point to it and say, hey, let's make this more generic. And it's like, no, we don't want to make this more generic. We just want to support those use cases.
**Cesar Munoz** 49:12 I think I see what you mean.
Yeah. For the record, the stuff that's currently services, I wouldn't like to, expose.
Like, ever. Like, that's internally used, so…
**Jason Plumb (Splunk Inc.)** 49:31 You know, they're exposed today, though, there's a whole module for it.
**Hanson Ho** 49:34 Well, Jamie…
**Cesar Munoz** 49:35 an internal package.
**Jason Plumb (Splunk Inc.)** 49:36 Okay.
**Hanson Ho** 49:38 Jamie, you were talking about wanting to, like, put up a PR that demonstrates what you want. You don't mean that you want to preserve services, but you want… you mean you want to support what they want to do with… without That level of exposure, right?
**Jamie Lynch** 49:52 Yeah.
**Hanson Ho** 49:53 Yeah, so that, I think, is a good direction.
**Cesar Munoz** 49:56 I like that idea, and will that also… Provide the benefit of not having to Duplicate code across modules.
**Jamie Lynch** 50:10 I think it depends on my use case.
Like, I can see… lifecycle, I can definitely see.
Other instrumentations wanting to… Know what the state of the process is, basically.
For visible screen tracker, that feels like something that's more of an implementation detail of activity, fragment, and… whatever UI framework.
**Jason Plumb (Splunk Inc.)** 50:36 Yeah, in fact, invisible Screen, there's these two packages.
Yeah, that's unfortunate, but yeah, Yeah, having a, like, a common way of getting these things was the goal.
**Cesar Munoz** 50:51 Yeah.
**Jason Plumb (Splunk Inc.)** 50:52 Yeah.
**Hanson Ho** 50:54 this is not based on facts, or understanding of the code, but I believe if Jamie does what he wants, with the background-foreground stuff.
We could rebuild the functionality of the visible screen tracker so that we get rid of it. It may not be a one-to-one, you know, migration, but what is written in the telemetry, could be the same before and after. I think we could do that.
In my mind, I believe we can do that, so…
**Cesar Munoz** 51:29 Ideally, if there's something that's simpler than this, I think that's already a win.
**Hanson Ho** 51:34 This… this is… yeah… This is kind of…
**Jason Plumb (Splunk Inc.)** 51:39 This is… yeah, this is, like, conflating, like, two things, right? We've talked at length about wanting to strengthen the idea of screen, but the current screen, the visible screen, the previous screen, that stuff, and then, you know, like, state change stuff. These are… those two things are mixed up in this interface, and they shouldn't be.
**Hanson Ho** 51:57 I can just smell it. I can smell.
the consolidation happening, and I believe it's possible.
**Jason Plumb (Splunk Inc.)** 52:05 Yeah, okay.
Well, we didn't leave any time, really, to talk about 2.0 stuff, but Cesar, I think we talked about it a little bit while you were out.
I think we're trying to target, like, Q1?
like, January, February, March timeline to try and get 2.0 out, and so we've been looking at the milestones.
Just because we're almost out of time is why I'm switching subjects. I think this is a really good discussion, by the way, around that services stuff, so thank you for that.
milestone.
So this is a big list, the… we didn't… we also didn't leave much time last time, so maybe we prioritize this next week before we go away for two weeks and forget everything.
to look at these and just sort of, see if there's stuff that we want to take out, because it's not, like, super important, but acknowledging that 2.0 is our chance to make some breaking changes, and for next time, I also… so I'm gonna front-load this for next time, but also, Jamie brought up the topic of, like, how do we want to stage these changes? Do we want a big dev branch for this? Like… And I don't think we have a good answer yet for that.
**Cesar Munoz** 53:23 Got it.
I think having a separate branch.
Would be nice.
I mean, that if… that is if… Because… It's probably going to take a while, and we still want to create some releases in the meantime, right?
**Jason Plumb (Splunk Inc.)** 53:43 Yeah…
**Cesar Munoz** 53:44 So…
**Jason Plumb (Splunk Inc.)** 53:45 I'm just… I'm concerned about… I feel like every sentence out of my mouth is I'm concerned, and I don't want to sound like a worrywart, and I hate it, but I think about, that branch size getting big, and us eventually having to do, like, a gigantic merge to main, but maybe we just… maybe that's just what we would do.
**Hanson Ho** 54:06 Or we flip the model and basically say, hey, 1X, are we happy with all the feature development in 1X?
basically make master, or sorry, main,
**Jason Plumb (Splunk Inc.)** 54:18 Huo.
**Hanson Ho** 54:18 2-0, and then…
**Jason Plumb (Splunk Inc.)** 54:19 Yes, I think that might be a better way of doing it, actually, Hanson. I think that's… I think that's the way that other repos do it, too.
So we… maybe we make… at some point, we cut… the 1X release branch, and we started doing releases in the 1X series off of that.
Yeah.
**Hanson Ho** 54:41 Because I would imagine most of the changes going forward will be… the things that we target to owe, and the ones that we want.
**Jason Plumb (Splunk Inc.)** 54:49 There definitely are some assumptions in the build tooling around the main branch being the thing. So if we had a 1X branch that we're cutting 1x releases off of, like minor versions, I think it's gonna be… I don't think it'll work right, but I… I like this approach, and I think we should get there.
**Hanson Ho** 55:09 Well, I mean, if we can get to a point where we only do patch releases, so we basically get one dot X, and X is, like, the final minor release, of 1X, and then it'll just be patch branches, or patch releases.
that… In terms of, branch management, that might be the easiest thing to do.
**Jason Plumb (Splunk Inc.)** 55:31 Yeah.
**Hanson Ho** 55:34 Then we have to have a release solver map and declared attention and timeline, so that we're not gonna have, basically, no minor releases for 6 months, right? So… I think having an.
**Cesar Munoz** 55:44 Because it's, it's mostly a matter of, CI.
Stuff that we'll have to update, and probably… Make the renovates, dependencies, updates, also work on this 1X branch.
**Jason Plumb (Splunk Inc.)** 56:01 Yeah.
**Cesar Munoz** 56:03 It's religious, yeah, that sounds good.
To me.
**Jason Plumb (Splunk Inc.)** 56:09 Cool.
Well, thanks everyone for that good discussion today. I think it's helpful.
**Cesar Munoz** 56:21 Yeah, thank you.
**Jason Plumb (Splunk Inc.)** 56:22 See you in the comments next week.
**Hanson Ho** 56:25 Right?
**Cesar Munoz** 56:26 Yeah.
**Jason Plumb (Splunk Inc.)** 56:26 Right?
**Jason Morris** 56:27 Bye.
