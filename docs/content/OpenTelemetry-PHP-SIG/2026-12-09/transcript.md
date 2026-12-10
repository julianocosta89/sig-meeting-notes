SIG: OpenTelemetry PHP SIG
Date: 2026-12-09
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Chris Lightfoot-Wild** 02:21 Hello? Morning.
Oop.
My volume's quite low. Put it in here. Hello?
**Tobias Bachert** 02:30 Nope.
**Chris Lightfoot-Wild** 02:31 Oh, oh, yeah, I can hear you.
Sorry, let me just put the bigger light on, it's quite dark.
Sarah. How you doing?
**Tobias Bachert** 02:55 Good, with you?
**Chris Lightfoot-Wild** 02:56 Good.
Yeah, no, bud, thank you.
Are you, looking forward to a break over the holidays?
**Tobias Bachert** 03:06 Short one.
**Chris Lightfoot-Wild** 03:13 I wonder if… Someone else messaged to say they're on the way.
Yep.
If there's anything on the agenda as well.
Hmm.
Is that yourself that's editing that document?
Oh, there he is.
**Brett McBride** 04:30 Hi team, sorry I'm late, I lost track of time, as I tend to do.
**Chris Lightfoot-Wild** 04:37 No worries.
How's it going?
**Brett McBride** 04:45 Yeah, yeah, I'm good, thanks.
I'm gonna keep on top of things.
**Chris Lightfoot-Wild** 04:52 Where's…
**Brett McBride** 04:53 Osh?
Unlike where you are, it's at least nice and sunny and warm.
Which makes everything a bit easier.
**Chris Lightfoot-Wild** 05:02 Definitely.
**Brett McBride** 05:04 I'm not gonna get snow for Christmas, though.
**Chris Lightfoot-Wild** 05:08 Well, it's not as cold as it's been.
This is… apparently it's 9, 10 degrees at the moment?
Feels like 7.
**Brett McBride** 05:18 Feels like a lift. Wow.
**Chris Lightfoot-Wild** 05:20 Feels like…
**Brett McBride** 05:20 important distinction.
**Chris Lightfoot-Wild** 05:21 Feels like 7, not 11, unfortunately.
But, yeah.
but… But the high is 11 today, so, you know… Always up from here.
**Brett McBride** 05:36 Thanks, Tobias for posting that out. Looks like my workflow didn't… Didn't run again. And I checked it. It's supposed to run. It's… it's time zones. I'm gonna delete it and recreate it.
We're so close to working.
Should we wait for anyone else, or get started?
I'm not sure if we were expecting Powell.
Or not.
**Chris Lightfoot-Wild** 06:06 I mean, we could make a start, and hopefully… Turns up.
**Brett McBride** 06:11 Yeah.
**Chris Lightfoot-Wild** 06:12 annually.
**Brett McBride** 06:31 That's a good one.
Yeah, sorry, I'm just watching you type there.
Let's see, I'll do some screen sharing.
Okay.
We're happy to get started.
Chris, looks like Europe.
First, unless you wanted to reorder things, but Redis instrumentation.
**Chris Lightfoot-Wild** 07:17 Yeah, I don't mind if people don't mind me starting.
Yeah, I obviously opened up, Claude-powered, proof of concept, playing around with the, the trial again.
Last year, someone had opened an issue mentioning some discrepancies with Redis instrumentation in PHP.
And, you know, our response was, well, this isn't ours, so you've linked some random package.
So I thought.
Add it to the mental to-do list, and this seemed like a good opportunity to… use the newer ways of using SPI and constructing things to pull together.
**Brett McBride** 07:59 Hmm, fantastic.
**Chris Lightfoot-Wild** 08:00 I don't know if it was the right approach in, kind of, mangling like, the extension Redis, PHP Redis, Relay, etc, all into one package, but it seemed like The underlying philosophy's the same, when it just depends a little on the runtime you've got.
So, yeah, there's, like, 3 things bundled into that.
One instrumentation.
I don't know if I've got any objections to that, or what opinions we might have, if that's the… Right way to go, the wrong way to go.
**Brett McBride** 08:34 I haven't looked at it yet. Do you want me to bring it up?
Do you want to talk us through it a bit?
**Chris Lightfoot-Wild** 08:41 I mean, can do, if you like, yeah.
**Brett McBride** 08:44 Yeah?
We'll find it towards the top of full requests.
What is… Relay.
**Chris Lightfoot-Wild** 09:02 It's something that's got the same compatibility with PHP Redis, but it's… Written in… there's, like, an extension instead.
Everyone's safe.
**Brett McBride** 09:13 roughly.
**Chris Lightfoot-Wild** 09:14 Extras on top.
So it was like a… I don't know how popular it was or not, but it was a closed suggestion that, oh, we could actually support this as well with a few tweaks.
**Brett McBride** 09:27 Okay, so the APIs are similar enough between all three that it mostly works?
**Chris Lightfoot-Wild** 09:33 Yeah, that's right, yeah.
So, and then the pipeline adds that in via the Composer extra stuff that you added in.
So you can install the extension, the relay extension, Right through the pipeline.
And it's using, SPI for all of these, dependencies, so… You know, if the extension's available, or, minimum versions, etc.
**Brett McBride** 10:02 Just gonna be in… I'll pose a firework.
No, that's the top level.
**Chris Lightfoot-Wild** 10:13 Some of them are in the.
**Brett McBride** 10:15 It's funny.
Is this what I'm looking for?
**Chris Lightfoot-Wild** 10:19 Well, in the… in the hooks, not in the… You're not the test ones, but if you scroll up… instrumentation hooks, so it goes, like… Predice, or really?
Yeah, like, the package dependency there.
Like, even though it's adding several things, obviously it doesn't hook them all unless…
**Brett McBride** 10:44 Yeah.
**Chris Lightfoot-Wild** 10:44 It needs to.
**Brett McBride** 10:46 Unless they're available. Yeah.
**Chris Lightfoot-Wild** 10:48 Which is, you know, thugs to fight.
**Brett McBride** 10:49 That makes a lot of sense, yeah.
Hmm.
**Chris Lightfoot-Wild** 10:52 So the overhead of having it there doesn't seem too great if…
**Brett McBride** 10:56 Yeah. If I…
**Chris Lightfoot-Wild** 10:57 extra buck.
**Brett McBride** 10:58 Yeah, yeah, look, I think… with my 30 seconds of understanding that you've just given me, they seem similar enough that it's… makes a lot of sense that they would be one… one package.
Yeah. Particularly given… Given that cool SPI trick where it'll only load the… the bits that are going to do something. That seemed really, really useful.
**Chris Lightfoot-Wild** 11:27 Yeah. So I was… I guess I was hoping with the same thing of this, to strip back the Redis-specific stuff in the Laravel package, and then just depend on this if… You can compose the things together, then, instead of duplicating them everywhere, so this was one of the things to tick off. And if this kind of takes… A bit more stuff for SPI on the PDO side would be good as well, because, There's a bit to strip out of larva again there.
**Brett McBride** 11:57 Yeah, yeah, so that Laravel's not so monolithic.
**Chris Lightfoot-Wild** 12:02 Yeah, I mean, it's pretty, pretty humaneous, humongous, humongous.
At the moment, so yeah, it would be nice. And some of the concepts that were, in this, obviously, I did ask it to compare to, like, how it had split with, like, the hooks, interface, etc, so it's kind of extensible.
So someone could, if obviously they've got yet another implementation of Redis, they've seen one called Credis as well, but, didn't have that one, because I didn't know how popular or not it was.
But they could also hook into the Breddie's hooks here and build their own variant as well.
I know you can already achieve that with other, instrumentation anyway, but…
**Brett McBride** 12:47 Hmm.
And also, you don't have to build a complete 1.0 Forever version.
**Chris Lightfoot-Wild** 12:56 Yeah, yeah.
**Brett McBride** 12:57 on day one, either. People can submit a follow-up, or someone else… yep, you or someone else can submit a follow-up if there's… Actually, need for it.
Yes, yeah. I mean, I haven't obviously reviewed it, but fundamentally.
That's… that's absolutely fine by me. That seems like a really… Really clean approach, I like it.
**Chris Lightfoot-Wild** 13:24 I guess the important question is.
**Brett McBride** 13:27 Have you tested it and does it work?
**Chris Lightfoot-Wild** 13:30 Well, as far as it's in the pipeline, and the tests look okay, it's not… well, I could… I could put it into, Laravel and try it out that way. But it's easier to do once it's obviously tagged.
Otherwise, I've got some local mangolin with Docker mounts, etc. I don't know if… I don't know how other people do that.
I tend to do it that way.
I don't know.
**Brett McBride** 13:57 Yeah.
**Chris Lightfoot-Wild** 13:57 I don't know if that's something we need to tackle further down the line, if we're doing more, kind of, splits like this, or if I'm just thinking of it wrong.
But, like, if you've got Laravel and I wanted to, sort of, test something which is, basically a sub this monorepo.
It's not easy to do.
**Brett McBride** 14:18 how to do it. So, so just the composer aliases.
Doesn't work, are you familiar with that?
That trick, where you can have a local…
**Chris Lightfoot-Wild** 14:29 Yeah.
**Brett McBride** 14:30 Local install of your package, and…
**Chris Lightfoot-Wild** 14:33 Yeah, we can sort of do it as whatever.
**Brett McBride** 14:35 Yeah, yeah, yeah.
**Chris Lightfoot-Wild** 14:36 Yeah.
Can you do it in a subdirectory, though?
Well, you have to do that with, there's some sim linking magic you can do, isn't there? But… I thought I only looked at the root composer JSON with some of that stuff, so… I suppose I could just ask Claude. Hey, what's the best approach with this? But I've got something that's kind of been working for a while, but… I wondered if it was just me being clunky with it, or…
**Brett McBride** 15:09 Not sure, I… I haven't tried.
Haven't tried this exactly.
**Chris Lightfoot-Wild** 15:14 I can… I can…
**Brett McBride** 15:15 Beautiful.
**Chris Lightfoot-Wild** 15:16 plug it into what I've already got, and just throw up a screenshot or something of it, like, hopefully play nice with other instrumentation, and… Well, I hope…
**Brett McBride** 15:26 Yeah, yeah, yeah, and then you can add it as a… as a suggestion, but… But Laravel as well, and then… Do you get dropping it out.
Drop you out of Maryville.
Yeah.
Would that be a break?
Maybe.
**Chris Lightfoot-Wild** 15:47 We probably would, it might warrant a, sort of, V2, is that a problem, if…
**Brett McBride** 15:53 No, it's not a problem.
It's just a thing we haven't done before, but… I will need to at some point. Yes.
**Chris Lightfoot-Wild** 16:04 I mean, maybe we… maybe with the contrary packages, we could become less precious of them, in the era where they started churning through, like, web browser versions, like, quickly. Because I guess if we're going to drop… Redis in one stage, and then, like, move to PDO instrumentation as a dependency in another. Like, it'd be better to split those up a little bit, you know, V2, V3, whatever, keep going.
As we do more and more.
More than one mega drop, but…
**Brett McBride** 16:34 Yeah, yeah, that's true, that's true.
And… The other thing is, And, and a decision of… kind of made or assumed, is that we're not… we're not supporting lots of back branches of things, so we get to Redis, or Laravel contribute version 3, we're not… we're not also trying to support version 2 and version 1. You know, maybe we'll support version 2 just for actual critical bug fixes, but otherwise.
Excuse me.
aggressively forwards.
**Chris Lightfoot-Wild** 17:10 I mean, I kind of felt similar, so I'm glad you said that. Obviously, it's harder and harder to support when there's only a handful of us,
**Brett McBride** 17:17 Well, that's it. We don't have the… yeah, we don't have the maintainers to… to be babysitting.
You know, even as much code as we have, let alone multiple versions of those.
**Chris Lightfoot-Wild** 17:33 Yes.
**Brett McBride** 17:34 So, so that's… yeah.
**Chris Lightfoot-Wild** 17:36 Thank you.
Do you have any objections to what you see there, Tobias? You may not have looked at it at all, but, like…
**Tobias Bachert** 17:45 Good to me, yeah.
I'm just not sure if we need the hook interface, or if we should go with the instrumentation interface to keep the… API clear what should be used for instrumentations.
But I'm a fan of feeder.
Just not sure if we need an additional hook layer.
Or if there should be some static functions that are called from an instrumentation, or something like this.
**Chris Lightfoot-Wild** 18:13 For doing what, sorry?
I missed the…
**Tobias Bachert** 18:16 That's both.
I'm not sure if you need a hook interface at all.
**Chris Lightfoot-Wild** 18:22 Oh, right.
**Tobias Bachert** 18:22 Just move this to… Static methods, or… Something that I call from instrumentation.
**Chris Lightfoot-Wild** 18:33 What, to add additional bits in?
**Tobias Bachert** 18:38 Sorry? What?
**Chris Lightfoot-Wild** 18:39 Do you mean to add additional instrumentation in if someone else wanted to do their own?
**Tobias Bachert** 18:44 Yes, yes.
**Chris Lightfoot-Wild** 18:45 Sounds good.
**Tobias Bachert** 18:47 So that we keep the instrumentation interface as… Interface that is implemented… implemented if someone wants to write an instrumentation.
And, yeah, we don't add a second layer.
Okay. For instrumentation, to keep it clear.
Boom.
But I'm fine with FIDA, so…
**Chris Lightfoot-Wild** 19:12 Okay.
**Tobias Bachert** 19:13 My dear.
**Brett McBride** 19:13 yep, you've understood that enough, Chris, to move forward.
**Chris Lightfoot-Wild** 19:19 Yep, yeah, that makes sense.
**Brett McBride** 19:21 Excellent.
Tobias, it's you, Async. That's something that I've been thinking about.
sort of last week or so as well. So I know you've got some… you've got some prior art.
On async, as I… I remember you showed it to me probably about 2 years ago now. Yeah, what… What, what are your, what are your current thoughts?
**Tobias Bachert** 19:49 Yeah, it's, for now it's just a general question, if you have any concerns.
about it.
My main concern was and is, school support.
Or, yeah, Franklin PHP supports fibers, as far as I know.
For Spoola, I don't know exactly.
If it supports, or how it would interact with the event loop.
**Brett McBride** 20:15 Yeah, so…
**Tobias Bachert** 20:17 That's… My big… Sorry. That's move.
And besides that, I personally don't see blockers that would stop us from implementing an ambient loop or async, now SDK.
Oh, I think.
Synchronous users… would use the API the same.
And if a user uses React, or… AM, PHP, they could use the additional AIC features automatically.
Yep.
**Brett McBride** 20:51 So… Would we… would we need to use an async-aware, sort of, exporter? Because… I think that PSR and team, For the send requests that we use this.
Synchronous?
I think, so would we just swap out? You know how we just let people bring their own PSRAD implementation, and we just use We discover they're using.
Should we just…
**Tobias Bachert** 21:21 Something along that.
**Brett McBride** 21:22 that out for, I've seen that React or something has an event loop where Transport. Client.
**Tobias Bachert** 21:33 You can swap it out, but, the interface can stay the same, so his error could stop, could continue to work.
If a user wants to use it.
Because with fibers, we don't have to mark a method as async. You can just delegate to the event loop within the exporter, and everything else stays the same.
**Brett McBride** 21:59 Mmm. So we would… we would start requiring… The, the, probably the revolt.
Event loop?
As a new dependency.
Nope.
Bye.
Mmm, and so you think that even, like, that the API wouldn't actually change, so this isn't even a SDK version 2?
**Tobias Bachert** 22:26 We could fit it into, SDK1, yes.
If we want to implement our own cancellations and futures.
For example, you already have them in the interfaces, so we can already use them.
But we could also adopt an async library.
But then we might have some… dependency conflicts for users, so I'm not sure about this, or if we still have event loop only.
**Brett McBride** 22:56 Yep.
Yeah, but you believe that just using a revolt event loop In itself is… But fairly safe.
Like, not going to break people's applications, and…
**Tobias Bachert** 23:09 It's a new package, so no dependency conflicts.
**Brett McBride** 23:12 Hmm.
**Tobias Bachert** 23:12 And it's an ONES version 1.6.
And, yeah, so I think it stays the same.
Tiara?
**Brett McBride** 23:23 No, I don't.
I don't see any blockers, concerns? No? No, not really. I mean, we know it's something that we want.
I mean, it's also… a solved problem in… in distro, so I guess… with my consumer hat on, rather than my maintainer hat. I'm happy to just use the distro and… That probably goes away.
And that's… that's probably the… that may… not concerned, but it'd be… I'd be interested to hear from… from Powell, you know.
I think so long… so long as this doesn't work against the distros, sort of mechanisms, then that's… that's probably okay, but… but I think… I think I would like to… to… hear from him as well, but I don't have any… No, I don't think I have any… any real concerns with doing that.
Yeah, yeah. So, I guess the other question is, so what… Have you considered… Like, multiple ways in which we can do async, and… and this is the best, or is…
**Tobias Bachert** 24:53 It's the only one that really utilizes fibers within one process, so… I don't think we have alternatives for long-running processors. That's my main concern.
Because this toolbox per request, so I'm not sure… And it still doesn't bring, periodic exports and stuff like this.
**Brett McBride** 25:19 Yep.
Yep. So, with the… with the… revolt event loop running.
That'll take care of ticks happening, and… Explo, like, we don't have to… What's the term? But we don't have to surrender the… Fiber.
Like, users don't have to be concerned with Sorry, I'm stuck on the terminology.
Like, if you were using fibres.
directly.
You sort of have to surrender processing to… allow something else just to have a turn of the fire, so that a revolt will take care of that.
**Tobias Bachert** 26:06 Users still have to do that, but it can happen for synchronous use in shutdown or false flash.
And… If the user uses async libraries like React, it would happen automatically.
**Brett McBride** 26:25 And yes, but just, just so I understand, if someone wasn't using an asynchronous library.
we would.
still… Yes.
asynchronous.
Sending?
**Tobias Bachert** 26:44 No.
**Brett McBride** 26:46 No.
**Tobias Bachert** 26:47 And I'm the vote.
**Brett McBride** 26:48 No, no, because their application's not running inside the event loop.
**Tobias Bachert** 26:52 Yeah.
We would get asynchronous sending as soon as The user use tool to SDK?
For example, if he calls shutdown… Okay.
All signals are sent async, instead of one after another.
But… outside of that.
Nope.
**Brett McBride** 27:11 Okay, so… Okay, so this solution… It's only useful.
**Tobias Bachert** 27:17 Sorry.
Would only help users that use… React, or something like this, yes.
**Brett McBride** 27:24 Yep. Otherwise, it's… it's the same as… it should… it should be identical for other users. Oh, with maybe a benefit of asynchronous shutdown or false flash.
Okay.
I… Yeah, yeah.
I think, yeah, I think that's… That's reasonable. Excuse me.
Yeah, yeah, I don't… Don't have any… Don't have any concerns, I don't think. And I certainly don't have any better.
better ideas.
Yeah, so when I was… I got called to research this a couple of weeks ago, I'm just reading my… my notes, but Sort of had an idea that, Without an event loop, we would use… cool.
I should have this opened, for sure.
Let me just show you the bit that I was reading.
So… This section here is… sorry, what I was just trying to read.
**Tobias Bachert** 29:18 This approach could also work with… Revolt, for example, if we just yield on specific… Specific functions, or something like this, or if we end function call, we just yield to the event loop.
We could also…
**Brett McBride** 29:33 Okay.
**Tobias Bachert** 29:33 enable timers for synchronous users, I think.
If you get something into the extension, digest… Nope.
**Brett McBride** 29:43 Yeah, okay, so… so if we were just, sort of, I suppose, scatter, event loop ticks throughout.
**Tobias Bachert** 29:51 Yep.
**Brett McBride** 29:51 bits of our code that are likely to be hit, or queue them up somewhere, or check a timer, or whatever. We could… we could… we could achieve that.
As well, which makes it a bit more asynchronous.
Or more likely to… more likely to happen.
Mead.
Mid-process, like, whereas we currently rely on ending a span specifically, or completing a thing.
It could be any kind of…
**Tobias Bachert** 30:20 direct.
**Brett McBride** 30:20 Jim.
Hmm, okay. Well, look, that's… that's good to know. That's… Yeah, that's good to know, like, that sounds like… There's no API change there, that's just a thing we could do to make it a bit more responsive.
Yeah, great.
When can you have that finished by?
Sorry, just parroting.
**Tobias Bachert** 30:53 project.
**Brett McBride** 30:54 managers I've had over the years.
**Tobias Bachert** 30:57 We could start with a small example, for example, spend processors… Yeah, we could add them and see how it goes.
See what changes would be needed, if we…
**Brett McBride** 31:12 Yeah.
**Tobias Bachert** 31:12 What would be integrated?
**Brett McBride** 31:15 Hmm.
Yeah, yeah, yep, I think that's a good idea.
I was trying to think back, I… Yeah, probably 2 years ago, I tried to… Integrate some of the ideas from your original asynchronous SDK.
I can't even remember why it didn't work, but it was… it was too hard to… I think I was trying to make it synchronous and not asynchronous at the same time.
Yep, I… Yep, I think that's okay, as, as proposed.
And it doesn't sound like… there would be any, sort of, conflict with the PHP distro.
I'm not sure.
Yeah, I think it might be worth just running that by.
But it's unless you're supremely confident that it won't be… That won't be an issue. And ultimately, so long as things get exported to somewhere, thin.
the… the distro thing is fine, so I think that's… Yeah, I think that that's, that's the key.
I… yep, you happy with that?
As an answer. Resolved.
This one's probably of interest to you, Chris, that, I believe that the last PR is merged to allow us to Actually, do I… Release from… from Contrib, and that probably… feeds into the next thing as well. How do we… how we release it quickly, when you get that, security advisory done?
So, perhaps… you and I could try and do a release of everything that's in Contra now, and just get a clean slate, and then go and figure out how to get the advisory merged, if it's ready.
And then, hopefully, it'll be, at most, a 5-minute job to… that you were released.
**Chris Lightfoot-Wild** 33:39 Yeah?
**Brett McBride** 33:40 Yeah.
I am… Yeah. What… what's… what's your feeling for how… Big of a security issue it is.
Like, do we need… Do we need to have it tagged before anyone knows about it, or…
**Chris Lightfoot-Wild** 33:57 Well, it does change, like, user applications.
doesn't it? So it's kind of potentially already exploitable, but I don't know what… you know, there's obviously not, like, a… an example of how this could cause a problem. It just depends on the application, what it does with the.
**Brett McBride** 34:14 Hmm.
**Chris Lightfoot-Wild** 34:15 The header it's been given, if we've…
**Brett McBride** 34:17 Yep.
**Chris Lightfoot-Wild** 34:18 Stepped in the way of security and stopped an exception being thrown, so it's hard to sort of say.
I don't have a work in exploit or anything, but…
**Brett McBride** 34:26 Yes.
Who's…
**Chris Lightfoot-Wild** 34:28 That's not just… The worst, like a sort of level 1 on everybody, you know.
Probably will.
**Brett McBride** 34:34 Yep.
**Chris Lightfoot-Wild** 34:35 affect some people.
**Brett McBride** 34:37 Yeah, fair enough.
That's fine, that's just really, I suppose, curiosity.
On my part, so… That's fine.
Just get it out into a new version. Yeah, I… I don't know if a CVE was requested, but in any case, I wouldn't hold my breath waiting for that to actually get published. I don't think the CVE from the one I did weeks ago is out yet, and it sounds like So, I think GitHub has their own, sort of, ZVA Publishing.
Mechanism, and they are just swamped.
Because everyone's using AI to… find security vulnerabilities.
Yeah, sorry.
Alright, let's just… Get it out, if you're happy with the, With the… the fix now, we may need to contact our… on-call security thing. I think I've already got a chat going with them. Just say we're happy for you to merge this, just let me know, and if they just let me know when they do.
I can do the merge, I can… sorry, I can do the release, or… Oh, you can.
**Chris Lightfoot-Wild** 35:57 Well, I… Not as a complaint, but one of the pain points that I've found so far has been the… the changelog. Obviously been…
**Brett McBride** 36:07 What's cool.
**Chris Lightfoot-Wild** 36:07 LinkedIn.
Between different PRs, so whoever, like, gets the first one merged in.
The other contributor has to go and update theirs, and hope they're next in the queue.
**Brett McBride** 36:18 Yeah, I think in my experience, it's whenever we do a release, if there's anything pending from that.
Yeah, if there's anything still in the un… Released.
and then a release happens, it shifts, like, the diff is not enough, and I think this is a no problem.
the changelog. Nice.
Do I sleep out there?
I'll come outside very soon.
Yes, so… the way that I… I think we've probably solved that, because… Aside from that issue, I'm really loving the changelog.
thing, and how easy it's made releases. And so I think… I think the thing to do is just get people to… what do you have? You have, like, a changelog directory, or just a series of changelog files, one per PR, and then they just.
**Chris Lightfoot-Wild** 37:20 student.
**Brett McBride** 37:20 Rolled up into a changelog at release time.
**Chris Lightfoot-Wild** 37:24 Yeah.
**Brett McBride** 37:26 Yeah, so I did think about that, and then I have not done anything.
further.
**Chris Lightfoot-Wild** 37:32 No, it's not a big massive problem, it's just,
**Brett McBride** 37:34 It's an annoyance, though, and it comes up.
a lot, like, I'm… I'm finding this a lot. And not only does it… Just cause confusion, but, You know, then you miss it, and things… you know, change all the entries end up in the wrong releasing or duplicated, or… yeah. Yeah, it's not… it's not pretty. So I think that's… I think that's the solution.
I just haven't… I haven't done it yet. Probably from… mostly out of… just because I only just changed the, sort of, changelog rules, and I didn't want to just change them again without… on everybody, but really, everyone is us. There's a couple of… Sort of.
Cine.
Active, sort of, new contributors at the moment, but they can deal.
Yeah, so I'd be happy to… I'd be happy to take that on it.
And fix it.
And I think that's… that's the way that I would go.
Which is…
**Chris Lightfoot-Wild** 38:38 Sounds good. Cool, okay.
**Brett McBride** 38:39 Yep.
Is that right?
Alright, anything else?
**Chris Lightfoot-Wild** 38:47 Well, on that… the final point, can you actually… is it just me lacking something, or do we generally not have a permission, or is it…
**Brett McBride** 38:56 we… we probably don't have the permissions. I've run into that, and I think I should now have the… Same permissions that you do.
**Chris Lightfoot-Wild** 39:04 Cause it's a… There's a dialogue that suggests a check's not completed, and then it says there's no checks to complete, and then if you do the drop-down, it says about EZCLA.
But…
**Brett McBride** 39:16 We know… I do know that that is a problem.
**Chris Lightfoot-Wild** 39:18 Oh, is that… is it because I've still got… is it still in draft, then? Is that what… should I have…
**Brett McBride** 39:23 No.
**Chris Lightfoot-Wild** 39:23 Is this it?
**Brett McBride** 39:24 No, because… no, because it goes from draft to published, and that's when it becomes visible, so we want that.
**Chris Lightfoot-Wild** 39:30 Right.
**Brett McBride** 39:31 merge it.
before then, and when I did a security advisory last time, It did require the… Like, a senior person with more privileges than me to just force it through.
**Chris Lightfoot-Wild** 39:48 Oh, so this is… so, this is the original report, isn't it? So then if you look at the… PR.
On that fork.
Where it says… Delete temporary, but don't click the delete bit.
**Brett McBride** 40:04 This one, yep.
**Chris Lightfoot-Wild** 40:05 Yeah, if you just click through into that, that's the bit where I was looking, the…
**Brett McBride** 40:09 Yay, yep, gotcha.
**Chris Lightfoot-Wild** 40:14 So when I look at this, there's no merge or anything, and then the UI… oh, you've got the… Oh, I've got the new style preview, page layout, so it looks slightly different. But yeah, that easy CLA thing just sat there doing…
**Brett McBride** 40:30 Right.
**Chris Lightfoot-Wild** 40:33 So I don't know if we didn't have that, could we have merged it already, or… Maybe, like I say, we need a liaison to tell us.
**Brett McBride** 40:41 I… Yeah.
I don't… look, there's definitely things that don't work the same in these secure branches, so… And I think one of them is that pipelines don't run.
I think.
**Chris Lightfoot-Wild** 40:57 That's what I'd, read as well.
**Brett McBride** 40:59 Yeah.
**Chris Lightfoot-Wild** 40:59 This is the first time I have to deal with one, so…
**Brett McBride** 41:01 Yeah, so the chances are that that's why.
this hasn't worked. So, I think there are just going to be glitches like this, and the answer is boss push.
Just use super admin privileges and just make it make it through.
So… I will go and message, our security Liaison for this week, whoever's on the roster, and… Actually, it should be whoever first picked it up, I think it'll… anyway, I'll… I'll get off to them. If you're… so… Yes, it's ready to merge, if I can get someone to merge it.
Done. Okay, leave that with me. I'll get it done.
**Chris Lightfoot-Wild** 41:47 Cool, thank you.
**Brett McBride** 41:48 That's right.
**Chris Lightfoot-Wild** 41:52 Obviously, the caveat to that was no other Laravel stuff can go in because of the changelog thing.
So, trying to… not that there is anything backing up, but Want that to be the next one.
So, yeah.
**Brett McBride** 42:08 Sorry, is that… did you say that you expect there will be a… change-load conflict from this.
**Chris Lightfoot-Wild** 42:13 No, no, that's the rea- I won't… That one's good.
I can merge, don't want anything else to come in. If someone else comes and fixes something, then that'll screw that one over, so…
**Brett McBride** 42:24 Gotcha, gotcha.
**Chris Lightfoot-Wild** 42:25 Can I want to make that the next one to go in?
**Brett McBride** 42:27 Alright.
Let's do that.
**Chris Lightfoot-Wild** 42:30 Thank you very much.
**Brett McBride** 42:31 Leave it with me.
Alright.
I think we're done. Sounds like I need to go outside and play with a kid. So… Thanks for coming along, and I'll see you all next week.
**Chris Lightfoot-Wild** 42:48 Thanks very much, cheers.
**Brett McBride** 42:50 Bye-bye. Thanks for your time.
