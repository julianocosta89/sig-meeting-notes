SIG: Python SIG
Date: 2026-12-10
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Riccardo Magliocchetti** 00:32 Hey, everyone.
**Lukas Hering** 00:36 Oh.
**Tammy Baylis** 00:40 Hey folks!
Hey again, welcome to the OpenTelemetry Python SIG meeting.
Meeting notes in the chat, as always. A lot of familiar faces today. We'll get started with the main topics around 10-10, but I'll just do some… some triage first. Feel free to add whatever things you want to talk about to the list.
It's been… kind of in and out, so I've not been doing too much review… reviewing nor contributing. My apologies, but Just have a look… that's a lot of red X's.
This has some eyes on it already, so I'll just, Look at the ones that are fresh.
Without attention yet, so… Degius, fix the SDK.
Sampling experimental, validate hex notation for TH.
An RV.
Hmm, relates to… From David Ashpole.
**Riccardo Magliocchetti** 04:32 Yeah, like… the dashboard tied a couple of issues.
For our implementation of composable samplers.
That are not following the… I don't know, a beta spec, I think.
And… Yeah, like, the PR you opened before.
is a second version of one that was opened by another contributor, but I didn't sign the CLA.
So, yeah, I'll take a look.
**Tammy Baylis** 05:06 Thank you, Riccardo, that's… That's a lot!
Hmm… okay… Tammy Thakur, fixed metrics.
Reserve scope attributes and proxy meters.
Hmm, interesting.
There's no length issue, but… They've signed the CLA, there's a decent description.
wondering what the use case is, because I know… Like, if you have a custom distro and things don't init properly, you might get, like, proxy providers set up.
I think… I think that's fine.
Yuvraj Lamba… Fix API… Return root context for empty composite propagator extract.
Got a nice linked issue there.
Oh, Diego's issue.
Yay.
Great.
Oh, they're from TanMay.
Preserve explicitly empty.
Context and log record, okay, so… Distinguish between explicitly supplied empty context and non… Hmm.
So, empty context, context, with use… Span, non-risk warning span.
I think that makes sense.
But why would… Oops.
Not that one.
Oh, no.
Hmm, from Diego, stop importing gRPC and configuration. Link issued, thank you.
XR that does not use GRP-CIO directly, therefore cannot be configured declaratively.
Yeah, that's important.
**Diego Hurtado (Dash0)** 08:20 Right.
Oh, sorry. Yeah, that's, I think, we gotta… Reply from Lukas there.
I think I haven't, replied.
to Lukasburg, but yeah, we… I'm trying to remember, yes.
We are basically fixing, typical dependency conflicts here, but I'll… I'll draft a better… better reply for your last comment.
**Tammy Baylis** 08:56 Okay, yeah, thank you.
We'll do one more. San Yam.
26362… Offer async metric observations until collect deadline check passes.
Yeah, great.
Yeah, okay, let's pause the triage for now, and, we'll look at our regular topics.
Oh, and thank you for those working on stuff this week, Riccardo, Constrip HTTP conformance Tests, Immedio, reviewing PRs and security advisories, thank you so much.
Okay, the only topic posted right now is Riccardo for basic HTTP weaver tests. Go ahead, Riccardo.
**Riccardo Magliocchetti** 10:04 Thanks. So, yeah, like, this week, I've started, Refreshing an old branch I had around.
That contains some, weaver test, for the… our HTTP… Instrumentations.
And… yeah.
like… This is, like, very… still very raw.
And way less… less refined than, The conformance test, the semantics conformance.
the test in the semantics conformance repo, or the one in the Python Gen AI, And still, like, I think… I think, like, we discussed this… Some months ago, but… to reuse the hardness that Lukas did in call for the quality config.
tests.
And these are still playing a PyTest test without any external… Rana?
Man… Yeah.
So, like, I'm still not sure, but… We want to add another abstraction between the test and the… And yeah, between the actual test and how we write the test itself.
But on the other hand, I don't think the current approach will scale, because it's, like.
already messy, and it's only HTTP stable instrumentation.
And I have to say, not many scenarios we are covering.
But on the Bright side, like… doing it this way, that is playing by test, the same test for all the instrumentation, it's easy to find out the different… the different… behaviors, or for the single instrumentation I got in the others.
And… Yeah, like… I listed 4 issues, or 4 PRs, in the notes.
That was highlighted by this. This is the first one.
Where we are sending a string since 6 years, where… the, the semantic convention.
specified, Abbottle for 6 years as well.
But, on the other hand, the… This specific attribute is, deprecated.
And so the question here is… We don't care, like, we lived in debt for 6 years, and we… We probably just remove this in the future, so we don't care of fixing the type.
So that we don't introduce, a breaking change for our users.
And then the other three are more like, issues in instrumentations.
This one is, where we set, an empty string instead of omitting the http.ro route.
attribute, for, a UHTTP server, instrumentation.
And the other one, I think, are both for Tornado.
Yeah, and the interesting part is that we already had PRs.
For fixing these issues.
Like, we're not, like… Considered, like, or at least… it was not explicit that this was for fixing the semantic conversion, but… They do.
One, I'd already measured it, since this was already reviewed by a couple of persons, a couple of people.
It was about us. We were sending, The metrics two times when there was an exception, and so the numbers were off.
And this one, where, I don't remember what it was, but maybe, Yeah, we are not sending the server addresses, server ports.
In metrics as well.
Yeah, I'm fine with the current PR, just that… We should probably handle also the default parts, but the rest is fine.
So, yeah, I'm pretty sure that just by looking at the… convention conformance test, probably the… the issue will be visible, but yeah, when having them in three, it's a lot easier, like… At least, like, way back.
And so, yeah, like, I'll… can work on this also tomorrow, because I, like, at work, we have, like, a week where we can work on… Some experimental stuff.
And so, like, if you have any opinion, please take a look.
Yeah. Like, the plan is to add also, like… like, testing tests for whatever instrumentation, right, implements stable semantic conventions.
But I think that's… starting with HTTP is fine, since it's already, I think, 20… Instrumentation code, both HTTP server and clients.
And that's it.
And yeah, like, I can open a PR if it's easier to review, yeah.
I guess.
**Tammy Baylis** 16:16 Yeah, thank you, Riccardo. I think this is great, and I think it's… really important, especially because a lot of these instrumenters just precede the SEMConv, and we kinda… When we introduced that opt-in environment variable, I think it paid off, and so this, I don't know, to me seems like a lot of upfront work from you, but hopefully it'll… Yeah, make… just make it a lot easier to manage than these individual little PRs trickling in. That's my take.
Okay, if nobody has anything else to add for the, Weaver test topic, we'll go on to the next one. Aaron, hello.
**Aaron Abbott (Google LLC)** 17:31 Hey.
Sorry I was late, I was also… Kind of writing… writing a reply.
Let me just post it now, it's not completely done, but, you could refresh this one.
Yeah, we were… we were chatting about this one in Slack, I think there's a couple… interesting things about it. Basically, the… The problem is the user is seeing the… like they said here, the exception message, stack trace, and the status, that we capture when the exception goes through the with block in a context manager.
Most likely for, like, the requests instrumentation, it's… it's capturing all this stuff, because what requests does is it just prints the entire query string, the entire URL with the query string.
In the exception message.
So… It turns out we actually already have some redaction for the… I think it's http.query attribute.
in the HTTP semantic conventions, and this is actually part of… these headers are specifically called out in the semantic conventions.
Which I was a little surprised to learn that it seems very AWS-specific, but I guess… I don't know if anybody knows the history of why that was added.
So my kind of initial reaction was, like, why are we adding this AWS-specific stuff?
But when I saw that, it's actually already done for the query… the query string that we capture in… Just HTTPSMConv.
I was leaning a little more to maybe we should just accept this.
But anyway, Riccardo left a comment most recently.
you called out, like, you can redact the spans in the SDK using onEnding, which is experimental right now, if I remember correctly.
And… Yeah, he's… I think Riccardo's a little worried about, like, setting a precedent here.
But it feels like it's already been set in the semantic conventions to me. Actually, if you can open at the top of that paragraph, the OpenTelemetry I.O. link that's, like, written out.
Yeah.
if you just search for, like, AWS, Yeah, so these are… this is the part of the semantic conventions where it says to redact these from query strings, so… Yeah, there's some Google ones here, too, to be… Equal opportunity about it, but… Yeah, like, I don't know, maybe we should discuss this one, because I feel like… we were going back and forth a bit in chat, there's, like, already a PR, and we should kind of make a decision and not… Set a bad precedent, so… I think that's most of the context. Feel free to correct me, anybody. Yeah, I think, Lukas, you had your hand up first.
**Lukas Hering** 20:26 The… the semantic conventions, it doesn't mention anything about exceptions, right?
**Aaron Abbott (Google LLC)** 20:34 Redacting them, you mean?
**Lukas Hering** 20:36 Yeah, like it does in, in this case.
**Aaron Abbott (Google LLC)** 20:41 I don't think so, and then you'll also recall that, like, exceptions are… that there's a… if you go to the exceptions link there on the left, Tammy… Yeah.
you'll notice that capturing them in span attributes is actually deprecated, and they're supposed to go in logs, so… We're not doing this anyway.
Yeah, that we're doing… Well, that one's a deprecated one Riccardo was mentioning before. I think the docs here are actually way… they're kind of screwed up, so I can share links, but, Lukas, I don't think that there's anything in the spec that says to redact exceptions in the logs.
**Lukas Hering** 21:20 Yeah, I guess my… I would lean towards, like.
Maybe just going with what the other… if the other instrumentation… like, the other language implementations do this, then I guess we can do it.
But if it's not the case, I'm not sure if we should, because… I mean, an exception, like, yeah, we could really go down the rabbit hole here.
Since, really, an exception can have anything in it.
So, I don't know if we want to put that responsibility on the SDK, or… tell people to use, like, redaction processors in the collector, which I think you pointed out, Aaron.
**Aaron Abbott (Google LLC)** 22:00 Yeah, so I think one… one kind of interesting thing is I think we're the only language that captures exceptions by default with, like, something like a context manager.
I think… It definitely, for the logs, the logs version, there's some guidance in the spec that, like, exceptions should be captured a bit more, I guess with, like, a bit more domain-specific knowledge, so, like, for example.
I think it would… it would tell… excuse me, it would tell you not to capture this one.
And that it should be handled at, like, the topmost level, where the exception is being caught.
So that would be usually, like.
like, an HTTP handler in a server or something like that.
So I think the fact that we capture them by default already puts us in a position that's not super comparable to other languages, but I could be wrong. Somebody keep me honest.
Yep. Okay, Riccardo?
**Riccardo Magliocchetti** 23:04 Yeah, I think that… The semantic convention, I have a big fat warning that stack traces may contain sensitive information.
And so, like.
like, I'm fine if you want to redact maybe the… the message, or whatever it's called, yeah.
The message may make sense, but… Like, for the stacked trace?
I think, like, as I have written them… In a comment already, like… like… it will open, like, a big can of worms, since, like, most of the other HTTP instrumentation have the very same issue.
Same issue, yeah.
And possibly, like, everything that has… HTTP as a… A transport protocol will have the very same issue if we raise something, but we can catch.
And so, yeah, like… If it's clear that this is, like, a tentative and, But yeah, like, I'd really like to have people be cautious that We can try to redact, because, of course it's… Good thing to do, but… Probably there are other means that are more, Like, you have the proof of redacting more… more clear, or…
**Aaron Abbott (Google LLC)** 24:45 Yeah.
**Riccardo Magliocchetti** 24:46 like…
**Aaron Abbott (Google LLC)** 24:50 Yeah, I kind of… I kind of agree with you, but I… I was a little thrown off by the fact that those specific headers are mentioned to be, like, sanitized from the query string in the semantic conventions.
it feels already like it was… it was, like, a precedent that was set before us. I know I agree with you on the exceptions, like.
I think if we were… if we were doing the exception logs, I would probably just say, yeah, like, won't fix, we should… you should do a… like a… redaction processor in the SDK, or in your collector, or whatever, and then, yeah, there's a… there is a big fat warning. This attribute may contain sensitive information for exception.message.
But yeah, I don't know, does anybody know why this was special-cased in semantic conventions? Was it deemed, like, a big enough Issue, or widespread enough that it was worth generalizing, I don't know.
**Riccardo Magliocchetti** 25:44 I guess maybe we are the first to get this?
like… HTTP, like, maybe people were brought to the HTTPSM were aware of the issue, but it's, like, every HTTPS documentation has this issue.
But on the other hand, like, exception, I'm not sure that… First, the very same people You know, people working on the… Exceptions about the convention.
maybe, like, they don't work on HTTP, or did not have, like… an HTTP raising an exception with, something you can redact.
In their mind, at the type of writing respect.
But yeah, like, probably we can update the semantic convection and make it explicit also for the stack trace, because at the moment, it's only the message.
if I remember correctly, that has the note.
But it may contain sensitive stuff.
**Aaron Abbott (Google LLC)** 26:42 Yeah, I think I dug out… it looks like it was a PR from Trask about 2 years ago. I just… pasted it in the chat. Yeah, I was kind of hoping Ludmila would be here to… Today, but I mean, just because I think she would have a lot of context on this one, but… Yeah, we can… we can dig into it a little bit more and see… Why the precedent was set, but… Yeah, like.
Kind of agree with you guys, maybe, for exceptions, we can start fresh and not… not do this kind of thing.
**Lukas Hering** 27:15 I think for the query, I'm kind of guessing here, but, like… Those are all very common query parameters.
And because query parameters are emitted by default, like, it's not an opt-in thing, that's probably why they were excluded.
versus, like, I mean, a stack trace… it's not just limited to query parameters, it could literally have anything, right? So… Yeah, I guess that's just kind of… I'm kind of… yeah, kind of the same point that Riccardo was making, but…
**Aaron Abbott (Google LLC)** 28:00 Yeah, no, I mean, I agree, but I think we're in a weird spot, because we capture the exceptions by default.
**Lukas Hering** 28:09 Yeah, I was just making the point that, like, those are specific, you know, those are very common query parameters, like, in the query string.
Versus… I mean, like, an exception message is unstructured, right? There's a really… you know, like, do you kind of get what I'm saying there?
**Aaron Abbott (Google LLC)** 28:31 Yeah, yeah, no, I hear you.
**Lukas Hering** 28:33 I mean, exceptions could have headers, you know, all sorts of other weird stuff, right? So… But, yeah, I'll just leave it at that.
**Aaron Abbott (Google LLC)** 28:45 Yeah, I guess what I'm trying to get at is, like, the… I think the probably correct fix is to just stop capturing exceptions by default in Python.
I'm not super confident on that, but I also don't… like, that's kind of a big change, so I would… like, I think Ludmilla had a PR at one point, and the plan was to couple it with the OTEL SIMCOM exception signal opt-in.
environment variables, so… Because this would be kind of like a breaking change to stop capturing all the exceptions by default like this, we would do it at the same time with that environment variable.
And yeah, so, like.
I was thinking this PR would be, like, a bit of a stopgap, but yeah, I'm also fine to just point them at, on… on ending.
I don't know, like, do we have, kind of, a consensus here? I… I'm fine with… Just pointing them out on ending if, If we want to leave it out of the instrumentation.
**Riccardo Magliocchetti** 29:53 I don't think that's it.
documented.
And so it's just, like, Like, since it's prefixed, because it's still not stable.
And also, on our side, I think it's undocumented, I guess we could use some documentation, so at least we can point people to something that…
**Lukas Hering** 30:18 I would say also, if there's interest, we could maybe consider supporting, like, a contrib… a redaction processor.
That just uses unending… And is configurable.
Yeah. You know, for people that, I guess.
For some people that just don't use a collector, I guess.
**Aaron Abbott (Google LLC)** 30:47 Yep.
Okay, I guess I can, I can leave another reply on here and see if the people who reported this would be… see if they can make it work with onEnding, and then suggest the contrib thing. I mean, is everybody okay with… I guess we'd add, like, a new… contrib… Instrumentation, or new contribib library that has this kind of, like, contribution processor?
**Riccardo Magliocchetti** 31:18 Yeah, but I… I'm not sure we are, like, fixing the problem, but we are just moving the problem to another component.
Because when, like, If the redaction processor is missing something else, people will, open issues and ask for more action, I guess.
**Aaron Abbott (Google LLC)** 31:40 I kind of assumed that was the intended state, that they would just keep sending PRs. Sorry, Lukas, go ahead.
**Lukas Hering** 31:47 I was imagining something general, so if people have a problem, they just add it to their own configuration.
Great, thanks.
Sort of, kind of how the collector reaction processor works.
you just… Give it, like, a bunch of regular expressions.
To use.
there's nothing in there. It doesn't define any… lists itself.
**Riccardo Magliocchetti** 32:17 Yeah, so you give them the tool, and everyone implements their own policy, okay, I understand.
**Lukas Hering** 32:22 Yeah, something… something… yeah, this… it's just a suggestion. I don't know if we would want to for sure go through with that, but yeah, it would be similar, like, we already have, the baggage processor.
In contrast… So, it would just go right alongside that.
**Aaron Abbott (Google LLC)** 32:43 Okay.
Do you know if there's anything in declarative config for this? Like, configuring this kind of thing, like regexes programmatically? Or sorry, Declaratively.
**Lukas Hering** 32:55 I have a PR for exactly adding custom processors.
So you should be able to, You should be able to do it, With… declared as config. Although, there's definitely not a standard like… For example, with the baggage processor.
There's no standard schema set by declarative config.
I mean, we could try to propose adding it, but maybe that could be something later. But yeah, like, for baggage, for example, I've just added it so that it matches Java's, so that you can use the same config in Java and Python.
**Aaron Abbott (Google LLC)** 33:43 Yeah, I was kind of…
**Lukas Hering** 33:44 in the PRs that I had open.
I can link it quick.
**Aaron Abbott (Google LLC)** 33:50 Okay. No, I was kind of asking more about, like, the last thing you said, if there was a, like, standardized… standardized, redaction processor or config for this kind of thing. It sounds like no.
**Lukas Hering** 34:05 Yeah, so, I mean, if someone wants, like, this sounds like it might be a good area for standardization, so… If someone wanted to try driving that, that would be good, I think.
**Aaron Abbott (Google LLC)** 34:29 Okay, cool. Riccardo, you had your hand up, it looks like you lowered it, but
**Riccardo Magliocchetti** 34:35 Oh, no, no, no, sorry.
**Aaron Abbott (Google LLC)** 34:37 No worries, okay.
No worries. Yeah, we should probably also figure out the move to logs for exceptions, I feel like.
it's kind of coupled with this, and I don't know what our plan is besides introducing an environment variable, and then hoping people start setting the apartment variable, the hotelSumCom exception, Signal, opt-in, Yeah, I don't know what the plan was for, like, eventually hard-switching people over to that.
It says we may drop… oh, we would do a major version bump of the SDK, it sounds like, so… Yeah, I think… even if we set a bad precedent, it would be kind of like a stopgap until… until the 2.0 SDK release, whenever we decide to do such a thing.
Cool, that's all I had.
**Tammy Baylis** 35:41 Cool, no more topics on the list. Is there any ERs in particular that anyone wanted to go over?
If not, I think I'll do maybe 5 more minutes.
5 to 10 more minutes of triage, and feel free to… Feel free to go on with your days if you like, but I'll just hang out for a bit here.
So, let's look at the contribib board… Oh my goodness.
Oh my goodness, okay.
Oh, just before this meeting, Shawshank ready… More AWS. ACS Resource Detector takes container ID from the last characters.
I'll form strings.
Otherwise, use Docker ID.
Hmm… is that in the spec?
**Lukas Hering** 37:06 Looks like JSCIP does, does… What he's saying, so…
**Tammy Baylis** 37:11 Okay.
**Lukas Hering** 37:13 I'm guessing this is probably specific to AWS… Symmetric conventions, but…
**Riccardo Magliocchetti** 37:24 Yeah, I think that… Shashank works for AWS, if I remember correctly, maybe?
**Tammy Baylis** 37:30 Mmm… What the heck?
**Riccardo Magliocchetti** 37:38 No, okay, it's… I remember reading from the… for some new Kafka semantic information out to what's it, something like that.
**Tammy Baylis** 37:52 Okay, I think… That's… Fairview… another one from Riccardo.
Hmm.
Instead of setting empty string, don't set… yeah.
Wait, was this?
Was this one of the PRs from earlier topic? Yes. Okay.
Okay.
Thank you. I kind of wanted just to prove it, but… Weaver… no, I'll approve it.
Manage, AWS Lambda… oh, I think they might have posted about this on Slack.
I feel like I've seen a PR for this before.
But, like, a long time ago.
Oh, maybe that was for Redis, actually, nevermind.
Right, and this… sorry, this is probably…
**Riccardo Magliocchetti** 39:26 No, no, this is another one. It's another issue.
**Tammy Baylis** 39:35 I f- sometimes I feel like I just… want to completely, like.
Agent Assisted rewrite all the instrumenters to… Restart.
And follow the SIMCOV, and have… That would be so much easier, but… No.
**Lukas Hering** 39:56 Yeah, on a related note, yeah, if someone wants to help, I… Kind of put… put the… We were talking about the shared, or the common instrumenter.
Logic.
Yeah, I've kind of put that on hold, but, I think picking that up again would be good for consolidating the SIMCOM logic.
**Tammy Baylis** 40:22 Very ambitious, but that would be so cool.
I think this is okay. Sorry, now I'm just reviewing.
Reviewing PR's life.
I'll take a look at this later.
**Lukas Hering** 40:40 Yeah, I would… I would throw… I would throw an agent at it, and then also point it to the SEMCOM spec. It's probably the best use of the initial time.
**Tammy Baylis** 40:51 Yes.
Hmm… These have eyes already, I'll just skip another redact.
Bye.
28…
**Riccardo Magliocchetti** 41:13 My sister did the same, but… the PR for the issue that Aaron showed before.
**Tammy Baylis** 41:18 Yes, thank you.
Fast API by a choke.
Support wrapped, build… Move away.
Hmm… So it's been ready to review for a while already.
Oh, look at this.
Building my Santo list, heh heh.
Do a couple more… Seagull Alchemy!
Gosh, deep… Oh, boy, multiple engines. I'll iterate through them.
Maybe… Yeah, been an issue for a while.
That's funny, Code.
Code in the description… Haha, so just me. Okay, I'll look at this.
And I'll probably also look at… The other one, Pasquazed. Oh, yeah.
Yeah, some other instrumenters in the last release had this, I had this added, so it'd be good for consistency, for sure.
**Riccardo Magliocchetti** 43:15 Yeah, we have that for HTTP and messaging, Mr. Mentors, then database are missing.
**Tammy Baylis** 43:23 Hmm.
HTT for P first, database next. That's… that's our… our cycle.
APIO Kafka, replace existing trace context headers instead of appending duplicate zone.
Yeah, I think so.
Oh, look at this one also.
Oh, common… I'm curious about this one, because, Riccardo, you've had a look at this.
Common metrics…
**Riccardo Magliocchetti** 44:28 Yeah, like, we have this use… user adoption, like, 5 or 6 PRs.
All with the very same title, like, at the common metrics, and in one, he asked, like.
Maybe just open just one, and wait for feedback before opening six, so we don't have to repeat the very same thing.
**Tammy Baylis** 44:54 Yeah, thank you. Good to see.
**Riccardo Magliocchetti** 44:55 flex.
**Tammy Baylis** 44:56 Patience.
**Riccardo Magliocchetti** 44:57 Yeah, like… the title does not help, like, combo metrics could be everything, I guess.
**Tammy Baylis** 45:06 Hmm… Okay, 1045, I'm… I'm gonna call it for today.
Nope, don't share again. Stop sharing.
There we go, yeah. Thank you, everyone.
**Aaron Abbott (Google LLC)** 45:24 Thanks for the long triage session.
I appreciate it.
**Tammy Baylis** 45:28 Yeah, no problem. See you guys!
**Aaron Abbott (Google LLC)** 45:31 Alright, I'll sit there.
**Riccardo Magliocchetti** 45:32 Bye right.
