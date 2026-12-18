SIG: Python SIG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Riccardo Magliocchetti** 04:47 Hello?
**Tammy Baylis** 04:52 Hey, everyone.
Hi everyone. Welcome to the OpenTelemetry Python SIG meeting. The notes you see on screen are in the chat. Please add your name to the attendees list.
As well as any topics you'd like to, talk about today.
I believe this is our last meeting of 2027, next week and the week after, all Hotel SIGs will take a two-week break for the holidays, and then we'll resume in the first week of January 2027.
Yeah, pretty excited. While we wait for more people to come in, and people to add their topics, I'll just do a little bit of triage until, 10 minutes in.
Yeah, holiday tree.
It's the core repo dashboard.
Wow.
And look at this PR video just put in less than one minute ago.
Why not?
Triage… Yeah, it works for me. Thanks, Emidio.
Okay, next one… Radica just put this one in.
Fix logit-based… log emit trace-based filtering fixes this one.
Yeah, great.
Yeah, we, log stabilization, there's… Definitely a lot to… A lot of little loose ends popping up.
I'm not ready to look yet, but I'll have a look later. Lucas has responded to this one, so I'll go next to… No press odds… Or fixing sample exemplars for zero values in exponential histograms.
Linked issue, much appreciated.
Actually, I should actually read that for one second.
In aggregation pi handles measurement value 0 with early return.
Hmm… Yeah, it seems… It's legit.
And that's ready for a look, thank you.
And… another one, same OP, same… well, meters, but different issue.
So we need to… And it stores initial metric reader sequence in self, and both force, flush, and shutdown with iteration.
However, only update measurement consumer.
beaving… Leaving it unchanged, okay.
Loving these reproduce.
Expected, actual, that's really helpful, thank you.
4 more minutes, we got 2 from Lucas, fixed, declarative config, I think.
We're set to code file output stream paths for exporters.
Sorry.
Hopefully not getting sick again… Percent escapes never decoded. That doesn't sound good.
Yeah.
It would be very good to fix that, thank you.
And another… To do with follower, the grammar… Yeah, I'll look at these later.
We got eyes on this one already… Curious about this one by this user. It's got two, Hang on, did we look at this last week?
Hmm.
What do we want to do about this?
Oh, rabbit hole mentioned. Mentioned in the other PR.
This is being looked at already.
Look at it.
In more detail another time.
Prometheus Exporter… Prevent duplicate samples after force wash, oh dear.
That's so great.
Yeah, definitely ready for review.
Change… oh, it does need a changelog, I can comment that in a moment.
Is that it?
Interesting.
Yeah, that's interesting.
**Aaron Abbott (Google LLC)** 13:38 Yeah, I'll take a look at this one.
**Tammy Baylis** 13:41 Oh, thanks, Erin.
**Aaron Abbott (Google LLC)** 13:43 Yeah, I feel like sometimes the Prometheus Client Library just behaves in a… Kind of weird way, and it leads to this stuff, but yeah.
**Tammy Baylis** 13:50 Yeah.
Okay, good to know.
Dylan's already looked at this one. We'll do one more.
Very quickly, Spicy Shark Co.
Oh, locks, forks, oh… Already marked as ready.
I'll take a look at this later. Okay.
Let's cut that for triage today.
On to our topics. Riccardo1462 is out.
**Riccardo Magliocchetti** 14:27 Yeah, quicker now, so, like, with… On my time zone this morning, I released a new patch release.
It silences some warnings.
or country by instrumentation using the… or the private, Logus API, or SDK… Logs, functions, models… And… yeah.
the release was moved. And thanks, Emidio for preparing the backports already.
**Tammy Baylis** 15:06 Thank you very much.
And, Riccardo, again, workflow for getting geni instrumentation knowledge to.
**Riccardo Magliocchetti** 15:14 strap. Yeah, like… I've already had a couple of reviews.
And comments I have to… yet to… to take a look.
But, yeah, I would like to solve the… the issues we have around, since, fuel.
where we are still, you know… like, open Tammy Booster, we're still suggesting the… all the… instrumentation, deprecat instrumentation, while we have, quite a bunch of, available, instrumentation in the Python Genera repo that can be installed, instead.
And, yeah, thanks already, Emidio and already DiMila, for the comments. Hopefully tomorrow, I can fix them.
And… yep.
That's it.
**Liudmila Molkova** 16:10 Thank you.
**Tammy Baylis** 16:12 Thank you.
**Liudmila Molkova** 16:15 Riccardo, did you notice if there is anything we can do in the Gen AI repo to make it easier? Like, do you have any ideas? We should be able to.
**Riccardo Magliocchetti** 16:25 Like, the script at this moment is just scraping the GitHub API for releases.
I think we can give it a run, and see if it's reliable, if it works fine, if… we come up with any issues. Otherwise.
If this is not working fine, probably it would require to build some cache of the available instrumentation on the Pythonge side, but… I'll give this a run, and if it works fine, I think.
It would be fine.
**Liudmila Molkova** 17:04 Correct.
**Tammy Baylis** 17:21 Cool, thank you. No more questions or comments about GenAI Bootstrap. Next topic, Gaurav.
Would using… Asian scan tools in CI help with improving signal-noise ratio around AI automated contributions.
**Liudmila Molkova** 17:40 Don't open random links from the internet!
**Tammy Baylis** 17:43 Oops!
**Liudmila Molkova** 17:46 Gaurav, sorry, I made it not a link, because it reads like an ad. Can you please prove it's not an ad? And why…
**Gaurav R** 17:54 Yeah, sure. So, first off, I'm somewhat of a new contributor, so let me know if this is not the right place to bring it… bring this up. But I've been going through, some older issues in PRs, and this has been a concern that's come up over the last few months. I am not in any way associated with this tool. It's an open source tool under the MIT license. I happen to like, come across it in another open source project, and I figured it may help address that concern, in terms of other projects that are using it. Some of the more recognizable ones are Node and… scikit-learn and Vue.js, So, I figured I could bring this up here, and if people think this is worth a shot, I'd be, happy to… integrated into our CI.
Riccardo, you have your hand up?
**Riccardo Magliocchetti** 19:00 Yeah, like, I… like, I was reading the notes before the call, and I gave it a run for both country and car.
and they showed, like, I think, like, in the last 100, PRs.
40%, like, in core, 40% are from new contributors, new first-time contributors.
And he contributed 59 for… from first-time contributors, and so I asked Codex to… use this tool, this API, to query each new… each first-time contributor.
And in core, we have 8 people, but are marketed as… automation.
And in Contrib 5, people.
And in both, for are considered mixed activity, which… I don't know what it means, but… So, like… It could be helpful.
Like, I haven't checked, how many PRs, this, Accounts with automation, are doing, but… Yes, maybe, like, it's probably, like, a dozen or so fair repo.
So, maybe, yeah, not bad, not bad.
And, yeah.
And I would be in favor of closing these, of course.
**Gaurav R** 20:42 Yeah, that makes sense, thank you. Emidio, your hand's up as well.
**Emídio Neto** 20:48 Yeah, I also tried this tool.
Seems like… Very nice, but, maybe a suggestion is to have it on shared workflows.
I hope we don't have a SIG, which maintains a lot of shared pipelines.
And maybe, you can meet with them, and suggest, like, An opt-in approach, so every other C can… Rely on this as well.
**Gaurav R** 21:16 Okay.
**Emídio Neto** 21:18 Should the guy.
**Gaurav R** 21:18 and…
**Emídio Neto** 21:20 Yep.
**Tammy Baylis** 21:35 Oh, any other questions or comments about that tool?
If not, Lududmila, OpenAI V2 deprecation continued.
**Liudmila Molkova** 21:50 Yeah, I, we started, Thus, a while ago, it, It is related to Riccardo's topic. So, essentially, the current OpenAI v2 library is broken, because it does not It does not limit the upper version of GenAI UTL, and it doesn't work with the new GenAI UTL, it doesn't work with new OpenAI SDK itself.
So it's completely broken for anything modern.
And we want to move users to the new package. So this kind of, complements Riccardo's Pure. It, pins the versions to supported ones.
It adds the deprecation, annotation for the API, so it would emit warning if somebody manually instruments.
It backs off when the new instrumentation is installed.
So, I think we're… If we don't do this.
we would… was Riccardo Spear.
The users who have OpenAI V2 installed would get double instrumentation.
So I think we need to do… Something together so that we disable the old instrumentation when a new one shows up.
Yeah, go ahead, Riccardo.
**Riccardo Magliocchetti** 23:21 Yeah, I agree. I also seen the comments on the other PR.
So, like, we won't probably just also.
put, you know, reuse the block list we have in place, so… It should not happen, but yeah.
And since I've commented on… on your PS, I need to take another look and possibly improve.
Thanks.
**Liudmila Molkova** 23:48 Awesome, thank you. And there is a similar PR from Dylan for the Bedrock. This is 5266.
So I probably want to give it the same treatment and make sure it works with the approach. I think that it should, because, like, the… It also backs off in presence of the instrumentation.
**Riccardo Magliocchetti** 24:14 Yeah, like, this one, I think, is waiting on APR on Python Gen AI.
That is, there's one long comment from myself.
**Liudmila Molkova** 24:24 Oh, okay.
**Dylan Russell** 24:26 Oh, we forgot… I forgot about that.
We didn't merge, that one's not merged yet.
**Riccardo Magliocchetti** 24:33 The Nova one, yesterday or the other day was not mentioned.
Yeah, the last, link.
**Dylan Russell** 24:42 Oops.
**Liudmila Molkova** 24:44 This should be… okay.
Cool, I'll review it, and… We'll see.
Let's get it merged.
**Dylan Russell** 24:55 Yeah. Because we did do a release yesterday.
But…
**Liudmila Molkova** 25:01 Do we need a release? We can… really depends.
**Dylan Russell** 25:04 What's your birthday.
That's… Okay, yeah, that might be useful, because we were waiting on deprecating bedrock to get this in.
I think.
So, yeah, if we merge this and then do a patch, then maybe we can go ahead and, like, deprecot… deprecate Bedrock.
**Liudmila Molkova** 25:28 Yeah, and we can do… go ahead.
**Aaron Abbott (Google LLC)** 25:33 Oh, sorry, I was just gonna ask, is this a, like, a patch change, though, or should we do a… a full release.
**Dylan Russell** 25:46 Oh, well… I don't think we can do a full release anymore, cause… We decided to do all of them in lockstep.
Like, so we would have to literally release, like, every single one.
**Liudmila Molkova** 26:03 And we, we can,
**Aaron Abbott (Google LLC)** 26:08 Yeah, we could.
**Liudmila Molkova** 26:09 if we… release… When do we need to release?
Because I would imagine Python is not releasing in the next… Several weeks.
**Dylan Russell** 26:25 Hmm.
**Liudmila Molkova** 26:26 The Biden country, right?
**Riccardo Magliocchetti** 26:29 Yep.
**Liudmila Molkova** 26:34 So we can merge this.
And we just need to make sure this goes out before… Python.
And trip is released.
**Tammy Baylis** 27:10 Thank you, three, for coordinating. Yeah, sorry, let's go on.
**Liudmila Molkova** 27:15 I'm just… I was just going to say, I'll create some issue in the patent country. How can I mark it as something that's blocking the release, so we don't forget that we need to release the GenAI bedrock before the next one?
Is there, like, some mechanism you use to check for release readiness that we can plug into?
So we don't forget.
**Aaron Abbott (Google LLC)** 27:47 I don't think we really… do… I mean… It's kind of been a bit manual, but we can create… we could, like, pin an issue or something like that, something lightweight.
I don't know.
**Liudmila Molkova** 27:59 Okay, I'll figure it out. I'll do something.
**Aaron Abbott (Google LLC)** 28:02 Yeah.
**Dylan Russell** 28:04 But am I… We can no longer release Bedrock alone, right?
**Liudmila Molkova** 28:10 No, unfortunately.
**Dylan Russell** 28:13 Okay.
**Liudmila Molkova** 28:15 Well, we can't release it alone, but then we would need to bump versions for… everything, and we would skip the version for everything else. We can do this. Right. Or we can release everything.
It's, like, not a big deal. We can do this too.
**Dylan Russell** 28:33 Yeah.
Okay, yeah. If it's in, like, a few weeks, that'll probably be fine as well, then. We'll have, like, other changes and stuff.
So… Okay.
**Liudmila Molkova** 28:49 Yeah, cool. Thank you.
**Tammy Baylis** 29:00 Great, next from Dylan, discuss common hotel context problems and ergonomics with these two, issues here.
**Dylan Russell** 29:12 Yeah.
So… I've basically have come across a lot of issues with managing the context.
Or I'm seeing, like, lots of bugs in other repos.
We could maybe look at the code a little bit.
I think that might help.
If you go into the init.py… Yeah.
Yeah, let's look at that one.
So this is probably, like… The most common problem?
But I guess, yeah, so the hotel context is where we, like, store the active span and, like, other… Now with Gen AI, we're… Also, gonna be trying to use it to store, like, other… telemetry variables.
But this is sort of the pattern that people are supposed to use, where they… Attach the context… And they want the context applied to, like, a particular scope.
And then at the end of that scope, they're supposed to detach the context.
And, like, a lot of people are just getting that, like, basic pattern.
Like, they're not doing that correctly.
So just this very simple helper.
Which lets you use the context like a… Context manager, so you can say, with use context colon.
And… The context is guaranteed to just be active During that… the scope of that width block.
I think will be very useful.
So that's… Yeah, that's probably just, like, the most common problem.
If you scroll down a little bit more… Yeah, so… Another very common problem is with, like, generators, both synchronous and asynchronous.
You have people, like, setting the context prior to the generator.
been… like, executed?
and… The problem with that is you can have a generator, And… You can, like.
You can call next on it.
And then you can, like, leave it.
And go do lots of other stuff, and then come back.
So if you open up the context before… Like, the generator is executed.
You end up, like, leaking the context into… Like, all the other stuff you do before you execute the generator.
Or if you only, like, call… Like, next on the generator.
And then go and do other stuff.
Like, the context is active when you go and do all that other stuff.
So, the fix here is you only… basically what this does is you… You wrap the generator?
And… with dysfunction?
And… The context is only activated when next is called.
So it's… Just wrapped around the next calls, and not the whole, like, generator… Itself, if that makes sense.
Yeah, Aaron.
**Aaron Abbott (Google LLC)** 33:34 Yeah, yeah. So I… I mean, I've definitely seen some of these issues. I… I shared a link to… one related issue in the chat. One thing I wanted to ask, though, is, This… this wrapper, does it assume the thing you're wrapping is always a generator, and… and, like, what… how many, like.
does that actually hit most of the use cases we need? Because I see, like, it takes in iterable…
**Dylan Russell** 33:58 Yeah.
**Aaron Abbott (Google LLC)** 33:58 You know, one thing I saw was, like, if we're doing this, we should probably use something like wrapped.
Or, basically proxying to the underlying generator if it has extra things. I think a lot of OpenAI, for example, iterators had extra methods, but they implement Generator. It's kind of like a common pattern for, like, databases and stuff like that, too, so…
**Dylan Russell** 34:19 Hmm.
**Aaron Abbott (Google LLC)** 34:20 Yeah, that was… which is… which, I guess my point is it's kind of hard to scope that to, like, an API-only change, like how this one is right now.
Yeah, does this solve a lot of issues for… Just raw generators.
**Dylan Russell** 34:39 Yeah, I think this… This definitely solves a lot of issues.
Yeah, using Wrapped, I think… Could make sense.
The only issue there is it's maybe, like, another dependency.
**Aaron Abbott (Google LLC)** 35:04 Yeah, exactly, yeah, for an API thing, so… Like, what, I know that you had a look at maybe Contrib and GenAI, but, like, which… which places was WrapGenerator kind of sufficient without clobbering the methods on the thing we're wrapping?
**Dylan Russell** 35:25 I didn't actually look at that clobbering issue that much.
I… I'm not sure if it's an issue, if it's just, like, a raw generator.
**Aaron Abbott (Google LLC)** 35:45 Yeah, yeah. No, that makes sense, I think that would be fine, so… Yeah, I can leave a comment for that one, but, I guess that kind of leads into the next thing, which was, should this be in the API or, like, a… Contributil, or, like, a separate… separate package or something like that, because it's a bit of a convenience on top of the core API.
**Dylan Russell** 36:11 Yeah, I think… Yeah, we should discuss that.
I think definitely, like, that very generic wrapper, the first thing we looked at.
Should probably be in… in this file.
And I sort of think my other PR, which we didn't look at yet, but… it… Wraps the hotel context in, like, a class.
that… Has, like, very similar ergonomics to just using, like, context var, like, On its own.
We should consider that.
adding that class to the OTEL API too, I think.
Because I think with what we have now in OTEL API, it's just, like, very… Easy to, like, make mistakes.
And it's, like, a little, like, clunky.
**Aaron Abbott (Google LLC)** 37:13 Yeah.
**Dylan Russell** 37:17 But… Yeah.
**Aaron Abbott (Google LLC)** 37:21 Were you gonna show the other PR?
**Dylan Russell** 37:24 Yeah, we could look at that.
**Aaron Abbott (Google LLC)** 37:27 Yeah, I mean, anybody else have…
**Dylan Russell** 37:28 Dude.
**Aaron Abbott (Google LLC)** 37:29 Have thoughts on this one?
**Dylan Russell** 37:31 D.
Yeah, so this class… Yeah, please take a look and let me know what you think.
Yeah.
But… Yeah, this class is making it so you can… You can, like, define a type for the context key.
So you can say, like, Context key of type bool or something.
Because the functions we have now just return, like, a raw, like, object.
Like, the setValue and getValue things, just return raw object.
So if you have, like, type checking, you have to have, like, is instance checks everywhere.
**Aaron Abbott (Google LLC)** 38:28 Yeah.
**Dylan Russell** 38:31 I saw a lot of people, like… Defining, like, a new context var instead of using the OTEL context.
Like, just because… like, the API for ContextVAR was, like, Like, easier to use, essentially.
And, like.
Yeah, like, generally what they should have been doing was using the hotel context and, like, storing their They're a variable inside it, and instead they just created a whole new context bar.
Yup.
**Aaron Abbott (Google LLC)** 39:13 Yeah, so I think maybe just one thing that's… that's always kind of confusing here is, like.
Python has context vars, so there's… there's, like, two things. There's something called context, which is the thing that lives in the current thread, and it contains, like, the context vars, and then That one can only be… you can only wrap as, like, a synchronous function.
To run in a given context, but context bars are the thing that we put the hotel context in.
Which is, one of the keys inside of the context, and then you're allowed to, Kind of imperatively modify that one, so… Yeah, I've seen the type thing. I think one thing that's always kind of confusing is, like.
sometimes people don't understand, or… they have to choose between using context bars and using hotel context, and Since context bars are built into the language, it feels kind of weird.
That people have to decide, so, like, Yeah.
Yeah, so I… I think the reason we have this separation is because the oldest versions of Python and potentially, like, OpenCensus that we started from didn't support context bars, definitely not in Python 2.7.
Which I think is what we had, like, way, way back in the day, when we stabilized the API, I guess.
But yeah, I… I guess what I'm trying to say is.
I feel like it's kind of okay if people use context vars directly instead of using the hotel context for, For, like, non… span stuff, it's kind of unfortunate they have to choose. I think, like, Go did a good job just using the thing that's built into the language, so that they're exactly the same.
People don't have to… Choose between them, and it just kind of works nicely, so… But yeah, is… Dylan, is this one, like, a breaking change here?
Or is it optional?
**Dylan Russell** 41:11 Yeah, it didn't change the behavior of anything.
It's just this class, basically.
It's adding a new class, which, wraps around, like, the existing… Helpers that we… helper methods we provide.
**Aaron Abbott (Google LLC)** 41:33 But, like, our current key… I think our current key is a string. So, like, this is… This is just, like, an opaque class, which, Does it keep working with people who are using strings, or…
**Dylan Russell** 41:48 Itch… Should. If you scroll down to, like, the get, or maybe the set method… Right, that's the value.
Value to associate with the key.
What is self.underscore key?
I think that should still be a string.
Yeah, yeah. Yeah, the key's still a string.
**Aaron Abbott (Google LLC)** 42:30 I see, so this is like a wrapper.
**Dylan Russell** 42:34 Yep.
**Aaron Abbott (Google LLC)** 42:35 Okay.
Yeah, we should probably not call it Context Key, but other than that, yeah, I can… You can see some value here. Ludmila?
**Liudmila Molkova** 42:44 Yeah, we chatted yesterday on Gen AI call about the pack versus string thing for the context key. Sorry, I'm drilling a little bit.
And it sounds like we… Sounds like… the context that PAC is collectively.
We could look into the spec change.
Can we just… allow plain strings in Python and simplify life for everybody, because… We essentially… would provide it.
he… would build the… the APAC key from strings API, anyway.
**Aaron Abbott (Google LLC)** 43:34 I think… I think this PR is kind of orthogonal, and I think it goes actually the other way.
Great.
**Liudmila Molkova** 43:41 Right, so, like, but if we want to change it, it would be simpler. It's orthogonal, I agree. It would be easier to use context.
If we did this, and this PR would be… A little bit smaller.
It's still… applicable, right? I still want to record my context in the right place, I just don't need to create another object for key.
And pass it around.
Sorry, anyway, let's… let's forget about this, sorry for delay, you're really…
**Dylan Russell** 44:28 I think… we, yeah, we still want… String… the key to be a string.
But… I think maybe what… The problem is, is the createKey function.
Which, like… appends, like, a random ID to the key.
Yeah, we, like, generate a random string.
**Aaron Abbott (Google LLC)** 44:56 Yep.
**Dylan Russell** 44:57 -
**Aaron Abbott (Google LLC)** 44:58 You can technically bypass that today, because it's just a type, I think… If you… if you call… if you set something in the context and you pass a string, it… it does… it's not opaque. But we… We don't want… we… according to the spec, don't want people to do that, but it's… Something that exists, I guess.
Oh yeah, I can take a look at this one, Dylan. Like, one thing… I was thinking… to keep the surface small, just because, like, the confusion with context bars is already a lot. There's, like, context, context var, hotel context, hotel context keys, and then this thing would be, like, a context key class, so… I feel like there'd be a lot, and I was gonna ask, though, if you looked into using overloads on the existing context… Functions, so that people could… basically pass a type, or they could create a key. Like, I feel like you could do it with just the existing stuff by just changing some types, and people would get the benefits.
Without having to change the actual, like, real code that runs in the real API.
I can leave some comments to that effect, but… Yeah, I think the first one was definitely more interesting. I was hoping Lucas would be here, but I don't think he's here.
**Dylan Russell** 46:15 Yeah.
Yeah, that sounds good. I didn't… I didn't actually look at… at using the… Yeah, ways in which we could potentially tweak the existing, like, functions too much.
Yeah, that maybe would… Maybe would solve some of this stuff.
I'll also post some of the bugs that I found. Some of them are, like, Kind of amusing.
**Aaron Abbott (Google LLC)** 46:49 Yeah.
That would be super helpful, and then if you don't mind looking at the… I think it's in the meeting notes now, but I can… I can put it in the PR, there's… some docs from, like, the Logfire people about Bugs, yeah, this one.
This is kind of, like, a consequence of… the not-wrapping thing, so if people did use the wrapping, I think they would get the behavior. Basically, I'm saying that, can we check if, Your solution solves the things called out here.
Because I think it's a good reference.
**Dylan Russell** 47:26 Yeah, that makes sense.
**Aaron Abbott (Google LLC)** 47:29 Okay.
Awesome.
**Tammy Baylis** 47:38 Thank you. Last topic listed from, Sajid. Hello, welcome back.
**Sajid Ali Syed** 47:44 Yeah, thanks for the last passive review. I'll make the changes on the OpenTelemetry I.O. as well.
**Tammy Baylis** 47:52 Nice, yeah, I just left a couple minor comments, but I think the dog looks great, thank you.
Yeah, I guess… When working on getting the auto module docs for our OTL configuration, local docs raise errors, and Sphinx is configured to treat warnings as errors that prevent local builds.
Given that type checks run as part of CI, does the docs build need a bug fix, or is this a known error that is to be neglected?
Same issue for Contra Repo.
Okay, mostly similar.
**Sajid Ali Syed** 48:31 redefinitions and symbol not found from Sphinx.
Or multiple definitions for one single signal, or symbol, sorry.
**Tammy Baylis** 48:42 Could you, do you have the error message handy, or a CICD run link?
**Sajid Ali Syed** 48:50 I…
**Tammy Baylis** 48:51 Yeah.
**Sajid Ali Syed** 48:51 I did it on my laptop, but I can probably paste it in that… Meetings doctors, give me one moment.
**Tammy Baylis** 48:59 Sure.
**Sajid Ali Syed** 49:06 Oops.
Don't know if code highlighting works, but yeah, this is kind of the error.
**Tammy Baylis** 49:15 Yeah, thank you.
**Sajid Ali Syed** 49:29 It's about 20 errors, if I remember correctly.
**Tammy Baylis** 49:33 Yeah, I'm… I wonder… like, we've probably…
**Sajid Ali Syed** 49:41 And DocsConf already have… has a long skip list of what Symbols need to be ignored.
**Tammy Baylis** 49:48 Yeah.
Yeah, I suspect from Velocity, we've been adding to the growing list of ignore pieces.
It could be a new dedicated issue to address all of them at once.
Which would be helpful.
Is this… so, so you… I know you put in an OTel.io PR. Are you also doing a contra… or a… config?
Repo PR for the docs? Is, like, is this blocking you?
**Sajid Ali Syed** 50:29 It's not blocking, because I think the actual… Publish, GitHub Action has no… like, check that. Doesn't turn warnings to errors, so it shouldn't block it, but I'll just put the link for the draft PR as well over there. I didn't know if that was even the right place to put in that PR, so… Just wanted to check in before… Requesting a review.
**Tammy Baylis** 50:54 Yeah, fair. Riccardo?
**Riccardo Magliocchetti** 50:58 Yeah, I would like to add that… At the moment, I don't think we run type checking over the exporter.
Because, like, I remember with… We have an issue of adding… finishing the type checking for the SDK.
for which I have an OpenPR, and I remember that there is an entry that is somewhere, something inside the exporter, so maybe…
**Sajid Ali Syed** 51:27 Ignore for now, right? Okay, got it.
**Riccardo Magliocchetti** 51:29 Yeah, so maybe, like, we have a… Types to fix in the export. So, this is, like, this is probably an issue in the code more than something we need to skip in.
in docs.
**Sajid Ali Syed** 51:44 Okay, thanks.
**Tammy Baylis** 51:48 Yeah, thank you for chiming in, Riccardo. Yeah, if… the opportunities for PRs pile… pile up, so if… I'd say keep going with your docs PR, and if you wanted to do a type check fix PR for the code issue, you'd be welcome to, but no obligation either.
Yeah, does that answer your question, your first question?
**Sajid Ali Syed** 52:15 Yeah, I think that answers it.
I don't know enough about what has been configured and what has not, so thanks, Riccardo.
**Tammy Baylis** 52:25 And then last one… I think tracking is… The ContripDocs site… It's a bit harder to navigate with the default theme. Would it be acceptable to use the same layout theme as pip does?
Her reference was now attested… table of contents appears. Okay, I don't want to go to jail a second time, but that's just, Just a pip pipe.
PyPaw, link, we can check later.
Yeah, I wonder, like, is this, you mean the read the docs?
**Sajid Ali Syed** 53:14 Yeah, I mean, it's not, like, a high priority item, I just thought it would be good to have more readability.
**Tammy Baylis** 53:21 Yeah. Yeah, there's been a couple times in the past where I've just gone through, like, several instrumentation packages in that repo, and just been like, hey, I'm shuffling the headers, because they don't make sense. So, I think… Yeah, if you want, you could maybe… put this and more detail, like, I guess maybe with screenshots of, like, what the issue is in the docs, and create a new issue.
And we can take a look, or feel free to, like, put in, like, a draft PR, And, like, maybe before or after screenshots of the dogs? I… I… yeah, that's what I'd suggest.
**Sajid Ali Syed** 54:12 Sure, I haven't… local… build already, so I'll probably just drop a screenshot of the new… async. It will page how it looks like.
I think I can look for the same thing in the old one.
**Aaron Abbott (Google LLC)** 54:31 Yeah, I think some before and afters of, like, the local Sphinx Docs build would be helpful, so we can see what it improves. I kind of also don't like the theme, but… It would be good just to… just to have, like, for decision-making purposes, like, kind of before and after. Oh, yeah, yeah.
like, any specific issues. I know one thing I've seen with Read the Dot, or with Sphinx, is that The, like, default, Width of the content is very narrow, and it leads to a lot of, like, text wrapping, and it looks kind of ugly.
So I don't know if the theme change also covers that, but yeah, it would be great for making a decision if we had that in the issue.
**Sajid Ali Syed** 55:13 I gotta just open a dedicated issue, then.
Instead of having screenshots and call notes.
**Aaron Abbott (Google LLC)** 55:22 Yeah, yeah, perfect.
**Sajid Ali Syed** 55:25 I'm just used to the new version being adopted more widely lately.
**Tammy Baylis** 55:31 Yeah, we… we need a makeover.
In multiple areas.
Yeah, much appreciated. Thank you for pointing this out.
Yeah, thank you. Oh no, the…
**Sajid Ali Syed** 55:43 Just, I think, one dependency add to docs and one line config change. It was pretty straightforward.
**Tammy Baylis** 55:54 Okay, Riccardo wrote in the chat, adding tracking issued to the notes, but I guess… Sorry, what topic was that about, Riccardo?
**Riccardo Magliocchetti** 56:06 It was the… The arrows showing B, yeah, that's one.
**Tammy Baylis** 56:12 Thank you very much.
**Riccardo Magliocchetti** 56:17 And by the way… Whereas I remember there were hundreds of errors of type checking inside the export, actually, so… It may take a while to fix.
**Tammy Baylis** 56:34 Yeah, that's… Oh my god… Well, there's some history for you in the sun sheet.
**Sajid Ali Syed** 56:45 It's 5 years ago.
**Tammy Baylis** 56:47 Yep.
Okay, any other comments, topics, anything?
Cool, we'll leave our meeting at that for today. Thank you again for the patch release, and thank you everyone for your contributions. We will see you in 2027. Happy holidays, Happy New Year!
**Aaron Abbott (Google LLC)** 57:13 Yeah, thank you all. Thank you, Tammy. Later.
**Riccardo Magliocchetti** 57:16 Here.
**Liudmila Molkova** 57:16 Thank you, Happy New Year!
