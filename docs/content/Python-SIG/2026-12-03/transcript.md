SIG: Python SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Riccardo Magliocchetti** 01:20 Lukas, welcome back.
**Lukas Hering** 01:24 Thank you.
Over the… the last two weeks.
You can hear me, right?
**Riccardo Magliocchetti** 01:49 Yes.
**Lukas Hering** 01:50 Oh, okay.
**Pablo Collins (Splunk Inc.)** 01:56 Hello?
**Leighton Chen** 02:56 Hello.
**Dylan Russell** 02:58 Whoa.
**Leighton Chen** 03:04 Hey, Lukas, welcome back.
**Lukas Hering** 03:07 Thanks.
**Riccardo Magliocchetti** 03:22 Okay, we'll start in a minute.
Welcome, everyone, to this week's Phytoc call. In the meantime, please add yourself to the notes.
And if you want to discuss any topic, also feel free to… RTM as well.
I'm sharing the notes.
You're chucked.
There is a fight on the notes.
**Lukas Hering** 04:18 I think those four guys, like, messed up.
**Riccardo Magliocchetti** 04:21 Good formatting, yeah.
Okay, we can start with the triage.
which one is this? Contrib.
Okay, plenty of opportunity for review stuff.
And also for marriage stuff.
Yeah, let's see if there's something new… What do we have here.
Oop.
Okay, support rapid build in the work.
I switched to the new interface, everything getting used to it.
What's the… I think this is, I learned this.
This is an issue about… yeah, this is double instrumenting, and… with both Datadog, DDRace.
And OpenTelemetry, I'm not sure it… Makes sense, or maybe it is… Forgetting autospots.
Anyway… Yeah, like… Maybe we should first understand the… If there's something.
It made sense to do.
What, I guess.
USDR… Maybe it'd be for review.
And then, yeah, I think I filed this one.
Because when looking at the WSLambda implementation, they were setting HTTP.target.
And we've got a switch for the established convention.
So I guess… that I signed, so I think it's ready for videos.
Okay, this is the documentation.
From a very audition.
Okay, let me zero off.
What test of view here.
Okay, semiosa… Oh, let me start using the last book.
Yeah.
Pressing nope.
Correspond attributes to samples, so outspan creation instead of using, set attributes later.
I can take a look, since I'm terraced.
Is there a CLF side? Yes.
Okay, do you have anyone with some Kafka clue that can take a look at this?
Replace existing test contact status instead of primary.
Hey, Lukas to see you.
at the swap.
But at least we have… Unissued isn't enough.
Okay, interesting, okay.
Makes sense, I guess, to have just one correspondent.
And va… Yeah.
Yeah.
This… user, opened, like, 5 or 6 PRs, adding, common metrics, whatever they are.
For various instrumentation.
I mean…
**Liudmila Molkova** 09:03 Bula.
Sit?
That's a village?
**Riccardo Magliocchetti** 09:09 Ludmila, I think you have your mic open.
Yeah, like, I just expressed some… concerned about… flooding us with PRs.
Like, at least wait for one to get feedback instead open six, in a row.
But, yeah.
Yeah, hopefully… Yeah, understood, or maybe not, I don't know.
Okay, but yeah, I think, yeah, probably need to check.
For every instrumentation, what these metrics are, because the common metrics, to me, doesn't sell.
too specific.
Maybe with just one more meter for core?
Bank requested the topics… Okay.
Maybe there's something… something we can match here.
Doesn't think of it.
Okay… Yeah, we have the usual.
Bios… Generated from AI… Agents?
And, yeah, CVS1, like, someone for an issue that we can save some, performance by reusing, That is, like, I think the issue is that we are… Not using their source, or we are calculating the ash more than… We can, and the deal, like, we're suggested to… Cash, dash.
Instead of calculating it every time, because we were… concerned about the sterilization, yeah.
So, something we can take a look.
Done.
It's me, or… The ZCCL… CLA is not displayed anymore. Here, at least.
Okay.
And then… yeah, I also see this one.
same user reported the issue and opened the… DPR.
Yeah, sound, an issue, but… I guess… I don't think we changed the exponential bucketistication. Since a few, so probably, Not something I've had to introduce recently.
So again, if anyone has… Time and knowledge to review this.
You're more than welcome.
Errh… Thanks for the thumbs up, Lukas.
And I think we can move to the topics. Okay, we have a bunch.
First one is from me. A couple of… I followed up a couple of issues with, the clarity config.
The first one was wondering if… like… It would make sense.
To have a way to… override or pass more options to the exporter? Because at the moment, we only… Are able to use what is, define in the… configuration schema.
But, for example, I would like to override in the disk for the user agent.
And, in our exporter code, we are using the channel options.
In the gRPC export, we're using the channel options, but we don't have… negotiation schema, and I don't know if it makes sense.
And so, yeah, Java is some code to do override the export with something you can provide.
But we don't have anything similar.
So I was wondering if… Adding a callback, but… When the distro code is calling the… may be calling the configure SDK function.
maybe the, you know, the SDK we'll also call, and help around passing more.
Quarks to the exporter.
Lukas?
**Lukas Hering** 14:41 Is, is, the method you just proposed, is it similar to Java's approach, or…
**Riccardo Magliocchetti** 14:48 No, I think that Java… You can override the whole, exporter.
This is, like, a smaller… Like, I don't know if you want to add… Foot, what?
So… But we have it full-time screen.
I don't know if you want to implement something like Java?
Bath.
Yeah.
Like… I think, if I remember correctly, like.
You can just override the exporter.
for every signal we can avoid I'd export.
**Lukas Hering** 15:39 Gotcha.
**Riccardo Magliocchetti** 15:41 And, like, what they proposed here is, simpler, like… Optional.
But yeah, like, I have no RA for this, for fixing this, and those select… Whatever, whatever solution we… We must see… That does the job is fine for me, like… I'm not attached to the proposal.
So, anyone interested, please take a look, I don't think.
Makes sense to discuss this, online, unless you have any questions.
And then the next one, that is more annoying… I was testing the CADI configuration a bit.
And we're also testing passing, configuration to… instrumentation.
The problem we have at the moment is that we are low. If we are using auto-instrumentation with the Cardi config.
We are loading the instrumentation two times.
One in the Cardi Conflict code, but correctly reads the configuration, and in this case, keep loading the request instrumentation.
But the… Open this empty instrument code.
We'll load, anyway, all the instrumentation, it can find.
And so, if you want the CADI configuration.
configuration to be respected, you have to disable VAMA.
with, this environment, which… It's kinda… You know, does not fit very well with the cloudy configuration.
So… Yeah, the problem is that… People are probably relying on the current behavior that is loading all this documentation.
But… Hopefully, like, we should probably find a solution for this.
And yeah, we have, of course, an automatic PR, but… What do I need to discuss if I…
**Aaron Abbott (Google LLC)** 18:14 Riccardo, does the… does this lead to, like, double wrapping, or just going through the loading twice?
**Riccardo Magliocchetti** 18:22 I think most, if not all, instrumentation check if the… If the code is already rough, so no, it should not happen.
But the problem is that… instrumentation, but you are configured to not be loaded, to be loaded, to be wrapped, so…
**Aaron Abbott (Google LLC)** 18:46 Gotcha, yeah.
**Lukas Hering** 18:52 I can't remember what the declarative config says, whether, like, It's actually correct to implicitly auto-instrument all libraries.
I see. Since its philosophies more, like, see what you, are, explicit?
**Riccardo Magliocchetti** 19:13 I think it delegates to the agent.
But… Yeah.
I think this specific issue shows already Followed by Mike.
At the time.
when he introduced the configuration for the instrumentation mark here. So I think, like, it does not prescribe any behavior.
So it's up to us. I don't think… I haven't linked the… But, like, I can't find the… The part of the spec.
**Lukas Hering** 19:52 Yeah.
Yeah, we're probably having bugs here, just because we haven't really done anything with declarative, or, I mean, I think there's been a few PRs, but nothing's been merged on… declarative config, auto… or, yeah, auto instrumentation.
For the contrib packages.
**Riccardo Magliocchetti** 20:12 I think we have a PR for adding the config provider SDK.
But it's probably the right way to handle this.
And so the instrumentation will pull the configuration.
And so, like, But I think we have, some review… Yeah, maybe I can open the copy.
Duck.
I think we had a discussion on where to put the PI part, yeah.
No, it's… now it's up.
Okay, yeah.
after… I reviewed Diego moved to the OpenTech API, But I think you suggested to move to instead to the… It's instrumental.
And, yeah, I just… Java is adding them on the API side.
**Lukas Hering** 21:21 Okay, yeah, we can follow this up offline.
**Riccardo Magliocchetti** 21:28 Yeah, if you come up your water comes.
**Liudmila Molkova** 21:29 the Fotel API in this pack?
**Lukas Hering** 21:37 What is the node?
**Liudmila Molkova** 21:39 the… the configuration API.
So, it is… Defined in this pack as such.
**Riccardo Magliocchetti** 22:36 Thanks for the link.
Yeah.
Maybe Lukas… Take another look at the PR.
I guess.
Yeah, last one.
Hopefully, like, Tomorrow, or early next week, we've got a new… Release, with the lock stabilization.
But I think it's also the next topic, so… Lukas?
**Lukas Hering** 23:23 Yep.
Yeah, so last night I merged the… Last. Stabilization PRs?
And cleaned up this board a little bit.
I added, like, a non-blocking column since… At least all the issues on the right aren't really blocking for the… Logs, release candidate.
Yeah, the only thing we might want to do is, I guess, update the, documentation if we think it's useful.
So… Yeah, I just wanted to put this out there.
If people… Have any other… Concerns, our final… final last words before we stabilize this. I know, Aaron, you, you,
**Aaron Abbott (Google LLC)** 24:19 Yeah.
**Lukas Hering** 24:20 Create an issue,
**Aaron Abbott (Google LLC)** 24:22 I think it should be a pretty small thing, depending on what we want to do.
basically… the… so I think the timeouts we're missing right now from, some places, if you see, I think it's the second bullet point there.
Oh, no, I'm sorry. I'm sorry, yeah, go down to the comment.
So we don't… Except a timeout right now, and logger provider shut down, and log record processor shut down, and we don't… so we don't thread them through.
To all the processors and whatnot.
I think the exporters do accept the timeout, so, like, defaults get passed through the hard-coded 30 seconds, but… like, we could technically fix this afterward, and then I'm a little less concerned overall, because it's the SDK, and… Like, as we discussed, it's possible we can do a SDK V2, but… I might just send a quick PR for this if nobody's against that. And then the other thing was adding… Star a couple places, which forces, arguments to be passed by position.
And it makes it a little bit easier to reorder and especially deprecate any arguments if we need to, so… I can hold off on, like, sprinkling the quarks everywhere, because… I don't… like, we can add that whenever, especially if we already have the star.
So yeah, I'll send a PR unless anybody has issues with that.
Yep, Riccardo.
**Riccardo Magliocchetti** 26:02 Sounds cool to me, but I was wondering if… I think… are we incurring in any performance penalty if you don't add the… Double star quarts.
**Aaron Abbott (Google LLC)** 26:18 No, so not yet, because we don't have that base class that does the rewriting, yeah.
**Riccardo Magliocchetti** 26:24 Okay. Cool.
**Aaron Abbott (Google LLC)** 26:28 I mean, we could add it, I think that's totally fine, too. It's just… It is admittedly kind of ugly with this Python footgun to just sprinkle the quargs everywhere. I think… We can wait and see if we… we prefer, yeah.
**Lukas Hering** 26:46 Yeah, I think, like, similar to the other PR, it's better just to add it only in the places we know need it, because… We can add it whenever.
Although, like, in this case, like, technically, we could actually… Add the… Keyword arguments without the signature compat, because logs are not stable.
But I don't… I don't think that's necessary either.
**Aaron Abbott (Google LLC)** 27:16 Yeah, I will call out we do do it already in… I don't know if I put a link here, but in… the metrics export… the metrics SDK exporter, I believe we do have the star star keyword args without the base combat thing.
And that's because it was, like, you know, the thing that most people are going to implement is the exporter or a processor, metric reader or whatever, so, it's not just, like, third-party SDKs, it's something that users are expected to… maybe play around with in subclass, so… But yeah, I'll send to ER and kind of weigh the options.
Cool.
Yeah, and then, I don't know, Lukas, I kind of floated in chat the idea of doing an RC release, which we've done in the past, but I honestly don't know how many people ever test out the RCs, in which case they don't provide a lot of value, to be honest.
I'm okay to skip it. I don't know, I think Leighton… you remember? I don't know if, Leighton you're around, but we did this for the metrics SDK, And I think we ended up just doing a single RC, So it's kind of not that… valuable in that case, you remember? Yeah.
**Leighton Chen** 28:37 Yeah, yeah, I think this is fine.
**Aaron Abbott (Google LLC)** 28:41 Okay, cool, so I'll… I'll send this PR out, hopefully today, and… Yeah, no other concerns for me.
**Leighton Chen** 28:52 Yeah, thanks, thanks, Aaron. Let's… let us know if we have reviews.
**Aaron Abbott (Google LLC)** 28:58 Cool, sounds good.
**Riccardo Magliocchetti** 29:04 Yo?
Okay, next topic… is from Liudmila.
Which is fun.
**Liudmila Molkova** 29:15 Yeah, this is just the call for reviews or merge. Okay, there are two approvals. I think I addressed everything. It follows the latest state of the art.
Or how we do the… extensibility, and I think it is ready.
Unless… There are any new comments?
Oh, there are failing checks, so I'll fix it.
**Lukas Hering** 29:53 Do we want the… is the OTEP merged, or is… like, I guess, what's the ordering here?
**Liudmila Molkova** 30:00 The spec… the WhatApp is merged, the spec changes merged, the spec is released, the Proto is merged, and I'm going to release Proto, hopefully this week, but it's just the API and SDK changes, not exporter changes, anyway.
So it is unblocked, it can be merged.
**Lukas Hering** 30:19 Got it, thanks.
**Aaron Abbott (Google LLC)** 30:30 Did anybody, want to take a look at this one, or should we just go ahead and merge it?
**Lukas Hering** 30:39 I can take another look.
**Leighton Chen** 30:43 Yeah, I'll take a look, too.
**Aaron Abbott (Google LLC)** 30:45 Okay, awesome.
**Liudmila Molkova** 30:47 Thank you.
**Riccardo Magliocchetti** 30:54 Let's go.
**Liudmila Molkova** 30:57 The next one is also… yeah, it's the first one in a series of… Cleaning up the OpenEI V2 deprecation. This just updates the docs. There will be… and fixes what's broke… completely broken today.
There are more, we can discuss it separately, but if we could get it merged, that would be wonderful. It seems it's in the good standing, and I don't know if we need more than one approval here.
If we do, maybe I can ask Leighton to take a look, because you… he was interested, you were interested in the past.
**Leighton Chen** 31:35 Yeah, yeah, definitely. I'll do it. Take a look.
**Liudmila Molkova** 31:37 Thank you.
**Leighton Chen** 31:40 Thanks.
**Liudmila Molkova** 31:40 That's it.
**Riccardo Magliocchetti** 31:42 Yeah, like, look at… take a look at this.
some friends ago.
And this is fine for me. I have more concern with the next in the stack.
If I remember correctly.
Boy.
Or at least there was, like, another PR on top of this.
**Liudmila Molkova** 32:01 Yeah, so there are a bunch of PRs on top of this, What is the concern? Like, you can't find them through…
**Riccardo Magliocchetti** 32:09 Yeah, I have to… I don't understand this interface, like…
**Liudmila Molkova** 32:14 So, if you scroll up… Scroll all the way up. There is this, open green thing, and then there is a stack.
On the… Yeah, on the left side, yeah, here.
**Riccardo Magliocchetti** 32:29 Okay, okay.
Yeah, I think it's…
**Liudmila Molkova** 32:39 Oh, you left some comments, sorry, I didn't see. I'll take a look. Thank you.
**Riccardo Magliocchetti** 32:43 one.
like, I think you're fixing an issue that is reporting.
of installing, like, Utiligent AI 1.
With an old OpenAI instrumentation, but does not work together.
And I think that the issue is that we never released One with the proper… I was listening.
the proper… virtual supported here. Like… This should not allow to install IoTH and AI 1.x, so my guess is that this will never be released, and the last release doesn't have this.
**Liudmila Molkova** 33:30 So the… thing I want to do is that I want to remove the experimental branch from the new conventions that meet the Sutilogen AI from… this.
library.
But add dependency on the new instrumentation.
So that, users who install this one, the final release of this one.
Would be forwarded to the new instrumentation.
We would not keep evolving this one. It would be the final release forever, it's just it's the migration past to the new. And I'm removing this dependency because otherwise I cannot Take dependency on the new instrumentation.
**Riccardo Magliocchetti** 34:25 Okay, so the idea is to really add a dependency on the newer one, okay?
**Liudmila Molkova** 34:32 Yeah, and not, like, if you… are allergic to the idea, if there is a strong reaction from anybody, I can reconsider. I'm curious what people think.
**Leighton Chen** 34:51 Does it depend on a specific version of the other instrumentation?
**Liudmila Molkova** 34:57 It would be in a specific version, yeah.
It's not… it does not… it's… it's the next PR. They're just separated to make review a little bit easier.
**Leighton Chen** 35:06 up.
**Riccardo Magliocchetti** 35:25 I guess we can start with the first one.
Margarette, America.
**Liudmila Molkova** 35:30 Yeah.
**Riccardo Magliocchetti** 35:31 Hold off, yes.
**Liudmila Molkova** 35:33 That's good. Thank you. That's it.
**Riccardo Magliocchetti** 35:35 Yep.
Okay.
Next topic from Dylan.
**Dylan Russell** 35:49 Yeah, this… I think this PR is… should be good to submit. It's adding… GitHub attestation stuff to the release workflow.
Yeah.
**Aaron Abbott (Google LLC)** 36:17 Awesome. I think… did we sort out, like, I think there was a similar PR with Diego, did we sort all that out?
**Dylan Russell** 36:25 Yeah… I was gonna… ask Diego to follow up on this other PR.
Which I think is, like, completely… like… maybe not unrelated, but, like, they both… both these PRRs can go in separately, This one is more about, like, using UV everywhere in the release workflow to, like, run Python.
Which I think makes a lot of sense.
**Diego Hurtado (Dash0)** 36:54 Oh, by the way, sorry, I have been… consumed by a ZRA-specific project, so I haven't looked into a hotel for a couple of weeks, so I'm super behind stuff. If you need anything urgent, please ping me via Slack, in the CNCF Slack directly, I'll… a prioritize.
**Dylan Russell** 37:14 Okay.
Yeah, I… Yeah, I wouldn't say it's urgent, but if… If we could do it, it would be good. I think this is a good thing to do.
**Aaron Abbott (Google LLC)** 37:29 I think? So, I think Diego did have a PR that was, like, just for the UV stuff, and then this one's for the attestation stuff, or does…
**Dylan Russell** 37:40 Yeah.
**Aaron Abbott (Google LLC)** 37:42 Yeah, yeah, this one, this one.
I think it was… The one from Diego.
Yeah, I think it's this one.
I don't know, were all the comments resolved on this one? Like, we… I'm happy to do whatever, you guys just let me know which ones to work.
**Dylan Russell** 38:00 This one, I had left a bunch of comments still on this.
**Aaron Abbott (Google LLC)** 38:05 Okay.
**Dylan Russell** 38:06 Yeah.
**Aaron Abbott (Google LLC)** 38:08 So, like, do we recommend maybe closing this one out and,
**Dylan Russell** 38:14 Yeah, Diego, do you think you'll have a chance to… get back to this one, or I could also, like, take it over if you don't have the time.
**Diego Hurtado (Dash0)** 38:23 Right, so, sorry, I'm just trying to remember.
Okay, yeah, okay, now remember, this is related to… this, code quality warnings that we had in the contributor, or, well, in the Workflow as well, right?
Okay, and you're fixing something down there, right?
You scroll down… Okay.
Okay, there.
Okay, okay.
Right, I mean… Yeah, probably we need those changes that you are asking for, you… if you think it's, it'll be faster for you to take over this PR, that's fine with me, that's perfect.
**Dylan Russell** 39:17 Okay.
Yeah, I can do that, I don't mind doing that.
**Diego Hurtado (Dash0)** 39:23 Alright, appreciate it very much. Thank you.
**Dylan Russell** 39:32 Yeah, I think the attestation one is, separate.
like, I think that one can go in without this other one, and I think that one's ready, so…
**Aaron Abbott (Google LLC)** 39:44 Okay, awesome. And I think I had a question about testing it, I don't know if you were able to,
**Dylan Russell** 39:49 Yes.
Yeah, I was able to, like, run the workflow on my own repo, and… like… Yeah, all the attestation stuff.
like, shows up, and you can run the GitHub, like, verify command, and that worked. Yeah, there… if you… I linked to it.
**Aaron Abbott (Google LLC)** 40:13 Okay, no, I mean, also, as long as it's tested. Maybe a question, like, for Riccardo and Lukas, I don't know if the video's on, but do you guys want to try to merge this one before we, cut this next release?
Assum… assuming it won't… Cause any hiccups?
We'll have attestation for the next release, you can just test it out.
**Riccardo Magliocchetti** 40:36 Yeah, I think we're gone.
test me, so the next earliest. Sounds cool to finish.
**Aaron Abbott (Google LLC)** 40:42 Okay.
Cool.
Thanks for working on this, Dylan.
**Dylan Russell** 40:47 Yeah.
**Riccardo Magliocchetti** 40:57 Okay, this was the last… Topic for today?
Update the notes… Yeah, any other topic? The topic or something? Okay.
I think we have a comment from Sajid.
Oh, crap.
**Lukas Hering** 41:27 Oh, this looks pretty nice. Yeah, we can look into doing this.
**Sajid Ali Syed** 41:31 Yeah, I haven't used it myself, and I don't understand enough about how this project works, but I did see that it came out recently.
**Aaron Abbott (Google LLC)** 41:41 So we don't need to keep… Hard coding the… Bull.
**Sajid Ali Syed** 41:46 That's exactly my motivation, yeah.
**Aaron Abbott (Google LLC)** 41:48 Yeah, okay, that sounds nice. I don't know why.
**Sajid Ali Syed** 41:51 else?
**Aaron Abbott (Google LLC)** 41:52 Yeah.
**Sajid Ali Syed** 41:53 It's also supposed to lock transitive dependencies, which was a big headache previously, when you could only lock the top workflow, but not components of a workflow.
**Aaron Abbott (Google LLC)** 42:05 Cool. Yeah, I think we should try this one out.
**Lukas Hering** 42:17 Yeah, feel free to open… whoever's interested in the PR.
**Riccardo Magliocchetti** 42:33 Okay.
So… We have 18 minutes back.
Thank you.
**Hector Hernandez** 42:43 Thank you very much.
**Dylan Russell** 42:45 Thanks, Legos.
**Aaron Abbott (Google LLC)** 42:46 I agree.
**Liudmila Molkova** 42:47 Thank you.
**Diego Hurtado (Dash0)** 42:48 Thank you, take care.
