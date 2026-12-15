SIG: Kotlin SIG
Date: 2026-12-14
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Jamie Lynch** 00:52 Hey, everyone.
**Ilia Liferov** 00:57 Hey guys.
**Juan Vega (New Relic, Inc.)** 01:00 Oh, hello, I was on mute.
**Jamie Lynch** 01:13 I'll just give it a couple of minutes for folks to… Add, add items to the agenda, and we'll make a stop.
**Jason Plumb (Splunk Inc.)** 01:41 Last chance for the rest of the year, right?
**Jamie Lynch** 01:45 Yep.
I should probably put that at the top of the meeting before I forget.
**Jason Plumb (Splunk Inc.)** 01:56 Yeah, I thought they were gonna cancel the meetings, but yeah, it's probably worth…
**Juan Vega (New Relic, Inc.)** 02:12 Yeah, Atali in Spain.
We usually don't work at 8, so…
**Jason Plumb (Splunk Inc.)** 02:26 Yeah, there's a… there's an open telemetry issue to basically not have any SIG meetings the last two weeks.
**Jamie Lynch** 02:43 Cool. I guess we can just make a start, and if folks… come up with more items, then please add them as they come up.
So, I think the first thing I wanted to discuss is whether we want to do a release this week, or whether we want to save it till January.
So we last shipped on November 27th, so that's… A little over 2 weeks ago.
**Jason Plumb (Splunk Inc.)** 03:16 We've been trying to do a two-week release cycle.
Or at least, I think we talked about that previously.
**Jamie Lynch** 03:27 Yeah, I think… I think I'd be in favor of trying this out.
Just due to the, like, API changes we've made recently, and… Yeah. So too much harm and mess.
**Jason Plumb (Splunk Inc.)** 03:41 Yeah, I think I agree. I think let's… let's release this week.
Do you, for coverage's sake, want me to try and do it this time?
**Jamie Lynch** 03:53 If you're… if you're able to, that'd be great.
**Jason Plumb (Splunk Inc.)** 03:59 I think so.
Yeah, it should be alright.
**Juan Vega (New Relic, Inc.)** 04:04 By the way, how you are tracking minor vessel patch.
And changelog, in general, in this project.
**Jamie Lynch** 04:16 So, for the changelog, we have… I don't have anything.
We have a GitHub action.
That helps,
**Jason Plumb (Splunk Inc.)** 04:31 Whoa… I think the short answer is I don't think we've done a patch release, have we?
**Jamie Lynch** 04:36 Yeah, I don't think we've done a patch release, for… change log, we do have a, Why was it? Yeah, we just got this for basically, runs a script and generates some… Initial changelog entries, and then we kind of review those.
But yeah, no patch release as of yet. I'll see if we've written anything down.
And we don't have any instructions for batch release yet.
So, I will add an action item to… Open an issue to think about that.
**Jason Plumb (Splunk Inc.)** 05:27 Yeah, and the entire… if you haven't… one, if you haven't seen the release process, it's documented in releasing dot MD… Which is pretty brief, but it, you know, there's 5 steps.
Yeah.
**Jamie Lynch** 05:48 So, I assume the patch release would basically just… Merge into this branch, and then we'd run, like, the upload workflow, but we should document that.
**Jason Plumb (Splunk Inc.)** 06:00 Yeah.
Cool, I should be able to get it staged, probably later today, and then we can get it done in the next, probably following day.
**Jamie Lynch** 06:14 Awesome.
I will, I'll, I'll reach out if, if you need any help.
**Jason Plumb (Splunk Inc.)** 06:21 Cool. Thank you.
**Jamie Lynch** 06:25 Cool. I think, Ilia, do you want to talk about OTLP, GR?
her GRPC first, because I think this one's gonna take a while.
**Ilia Liferov** 06:36 Yeah, sure.
Could you please, yeah, open the comments I posted, so… Kind of.
Oh… Outcome of my research. So… like, basically, it's, like, AI-assisted, obviously. I had, AI to… research, what is available across all of the targets we… we support in the SDK.
About gRPC, and map it out, or cross-check it with the capabilities, so… Required by the specification.
And like, long story short, it looks like we do not have any major single KMP.
library for gRPC, which could be… which we could use to cover all of the targets, like, at once.
And… Obviously, the strategy could be to cover the targets, which are ready to be covered, like, right now.
So, we could cover JVM Androids, obviously. It looks like, apparently, we could use the same OKHTTP library.
We are using for OTLP HTTPs, transport.
Since it supports, like, H2, H2 over clear text, required trailers, and so on.
And so, as soon as, other Solutions, will be available, or will be mature enough We could use them to cover, other targets, like, linux, iOS, and so on.
So that's basically the… state, or… we are in, currently, and, I described the… proposed, or, like, next… proposed next steps. As you, hinted, Jamie, we could use, we could, like, create another module for gRPC, and so… put it there, I mean, the transport, for gRPC, and, have, this, OTL PRPC transport internal abstraction.
Oh… And, like, start with the Phase 1, by covering only the JVM and Android.
Oh, if… It, seems reasonable for… all of you, I could, like, start with that.
What do you think, like, about the strategy?
**Jamie Lynch** 09:51 Yeah, thanks for looking into this. I think… that feels like a reasonable approach to me, like, to start with just JVM and Android if the platform support isn't fully there for gRPC anyway. Yeah, and I definitely think… Yeah, kind of, like, creating another module, and… That's specific to exporting OTRP over GRPC.
Feels like a good approach, and there's probably gonna be some… Like, refactoring involved with that.
Like, reuse some of the code we already have for export. So that feels… Hypological first step.
Kind of then followed on by… Yeah.
Actually.
Coming.
**Ilia Liferov** 10:41 Okay, great.
No, as far as I understand, we don't even, need the entire KTOR here, for… this, gRPC transport model, we were sufficient to use just the… Oh… OKHTTP, which we are already using in another module, so no any additional dependencies, as far as I understand. Yeah. Okay, yeah, I'll proceed with the… some PRs. And also, I wanted to align on the, like, issue strategy. Do you want this issue to be the kind of overarching gRPC issue in general for all of the targets? I can kick off, like.
sub-issue, or another one references… referencing this one for Android target.
**Jamie Lynch** 11:39 Yeah, I think… that would be my preference. Like, I feel like… it gets hard to track when there's, like, more than a few things going on and an issue. So, yeah, definitely, like, these…
**Juan Vega (New Relic, Inc.)** 11:54 they know… Here, we usually don't use soup issues, but in other repos, I have used them, and… For this case, it may be good to have these sub-issues, created.
**Jason Plumb (Splunk Inc.)** 12:11 Yeah, I like the idea of sub-issues here.
**Ilia Liferov** 12:14 Okay, if you are not, like, against the subissues… here on this project, we could use them. So, yeah, sure, I will create, Create them, like, decompose this one, by subissues, and, like, we'll let you know.
**Jason Plumb (Splunk Inc.)** 12:36 Cool.
**Ilia Liferov** 12:38 Great, thank you.
**Jamie Lynch** 12:43 Awesome. Yep, thanks for putting that, Joe.
**Ilia Liferov** 12:46 Yeah, that's it. Thanks.
**Jason Plumb (Splunk Inc.)** 12:47 Is… is KTOR just generally heavier weight than OK HTTP?
**Ilia Liferov** 12:53 Sorry, what about Kator?
**Jason Plumb (Splunk Inc.)** 12:56 Is it heavier?
Is there a reason to prefer OK? I mean, other than that's what we started with.
**Ilia Liferov** 13:01 As far as I understand, yeah, it's like, KTOR uses the OK HTTP, like, internally, encapsulated, so as far as I understand, yes, it is heavier. On the other hand, if we want to, like, be… consistent in terms of dependencies. If, HTTP, transports, uses the K4, we could use a KTOR as well, or… Kind of on the fence here.
**Jason Plumb (Splunk Inc.)** 13:41 I think it makes a lot of sense to just continue using OKHTTP, since that's what we're using for the other… for the other transport, so…
**Ilia Liferov** 13:51 Okay.
**Jason Plumb (Splunk Inc.)** 13:51 Cool. Yeah, cool. I wanted to ask, because I'm just not that familiar with it.
**Ilia Liferov** 13:56 Yeah, true.
**Jamie Lynch** 14:01 Cool.
So I figured we could do a bit more API review, if folks are okay with that, so… Yeah, basically, for the last couple of weeks, we've just been reviewing interfaces and trying to figure out whether they're the sort of API that we'd want to keep, if we were to declare the SDK and its interface, like, stable.
So, I think last week we were discussing how span… and spans and baggage were stored on context.
So, I've opened up this issue to kind of, like, discuss some changes we were discussing.
So… be…
**Jason Plumb (Splunk Inc.)** 14:51 Jamie, I hate to do this, can I push pause real quick on this and go back to gRPC again? I just, I just linked to the Android one. I just want people to be aware that there's also gRPC work happening over in Android. Like, this discussion's been open for a year, and if you scroll down, there's a ton of, like, closed PRs.
Wait, did I paste? Yeah. Oh, yeah, because you have the different… because, of course, we have different views of the same information now.
**Jamie Lynch** 15:19 Sometimes.
**Jason Plumb (Splunk Inc.)** 15:20 There are mentions, there are 8 mentions with a bunch of other PRs. Anyway, I just wanted to… Bring that up so that people are aware.
some other gRPC work happening in a Kotlin Tangential repo.
**Ilia Liferov** 15:37 Hmm. Yeah, thank you for bringing that up. I haven't seen this. Okay.
I think it makes sense to… I can take it and, like, Like, take a look of the information here, and we will see how it affects the proposed, strategy, like, from my side. Very cool.
**Jason Plumb (Splunk Inc.)** 16:01 Yeah, yeah, that's why I wanted to bring it up. So I imagine that for some amount of time, we'll have two implementations, and then eventually Android will adopt the Kotlin one.
I would expect.
**Jamie Lynch** 16:12 Yep.
**Ilia Liferov** 16:13 Yeah, cool. Thank you.
period.
**Jason Plumb (Splunk Inc.)** 16:15 Sorry to interrupt, Jamie, I just wanted to put a pin in there.
**Jamie Lynch** 16:18 probably discuss it than… Yeah.
**Jason Plumb (Splunk Inc.)** 16:21 Cool, thanks.
**Jamie Lynch** 16:23 Okay, cool, so… Yeah, basically, this was talking about ways to store a span or baggage object on a context object.
So, I made a few changes to the API, so you can basically obtain the current span by, like, a span.current. You can obtain a span by passing in, context as well, and that basically extracts the span from a context.
And there's also… A way to store this van in a context.
So… the… functions, like, fairly similar for both span and span context.
And they look mostly the same for baggage. The only difference with baggage is there's also this extra function called clear from context.
So I'll just give folks a bit of time to look at those signatures, and then if anyone has any thoughts.
Please, just shouts out.
**Jason Plumb (Splunk Inc.)** 17:41 Yeah, I like that these are consistent. I'm just thinking through the… the relationship… Of where the methods are compared to what they do.
Right, like, so just as one hypothetical example, I'm not advocating for this, but you could have a method on context.
That says, get current span, just as an example.
**Jamie Lynch** 18:17 But what we were doing… last… last week, that Carlos… Suggested was inconsistent with the other ones.
**Jason Plumb (Splunk Inc.)** 18:26 Yeah.
Yeah, I think this looks good.
I think the context is also… kind of more… so much more foundational than baggage and spans, that putting, kind of, domain… concerns in the context is probably misguided. So I think that this is probably better.
If that makes sense.
**Jamie Lynch** 18:54 Yeah.
**Jason Plumb (Splunk Inc.)** 18:56 I feel like it makes more sense for the baggage to be context-aware than the context to be baggage-aware.
**Jamie Lynch** 19:03 Makes sense.
**Jason Plumb (Splunk Inc.)** 19:04 Yeah.
**Jamie Lynch** 19:08 Okay.
Any other thoughts on that? Or should we move on to the next interface?
**Jason Plumb (Splunk Inc.)** 19:19 I assume we can move on.
**Jamie Lynch** 19:21 Sure.
**Jason Plumb (Splunk Inc.)** 19:21 There's only, like, 12 more.
**Jamie Lynch** 19:24 Yeah, this is kind of like a… stretch goal. We don't have to.
**Jason Plumb (Splunk Inc.)** 19:28 That's the greatest back. No, I love it.
**Jamie Lynch** 19:35 Okay, so… That takes us on to context, which is… Looking fairly slimmed down now that we've got all the, like, baggage and span information off it. So, yeah, there's a context interface, you can set values on it which take a key-value pair and returns a new context.
You can retrieve objects if you have a context key.
Unburn, you can also attach, which, sets for… Common context as the common execution unit, basically, and you can detach that with a scope.
And in terms of entry point, there's root, which I… returns for root context for… The entire application emerge the current context, which… requires, returns the, For one, relating to your current execution unit.
**Jason Plumb (Splunk Inc.)** 20:43 I think… I think I provided some feedback elsewhere previously about Attach and not loving that name, but I also don't have… I don't have a better recommendation right now.
It's almost like… Put into scope, or…
**Jamie Lynch** 21:09 Hmm.
**Jason Plumb (Splunk Inc.)** 21:10 Make current scope or something, but, like… Yeah, mostly because there's this, like, implied… global situation. Not even global, they're just, like, this implied, like, now, like.
**Jamie Lynch** 21:24 Hmm.
**Juan Vega (New Relic, Inc.)** 21:25 What's the difference between, like, in the Java? Like, attached here is the same that make… make current in Java? No.
**Jason Plumb (Splunk Inc.)** 21:35 I think so. Let me double-check that. I think you're right.
**Jamie Lynch** 21:41 I think it's equivalent, yeah.
**Jason Plumb (Splunk Inc.)** 21:46 Yeah, make current is the way it's spelled in Java.
And I don't know that… I don't… I doubt the spec.
has any opinions about the wording of that method, I think there's probably just a way.
Do you have the scope? Do you have the… Is this the spec?
**Jamie Lynch** 22:02 Yeah, this is the…
**Jason Plumb (Splunk Inc.)** 22:02 You're already ahead of.
**Jamie Lynch** 22:03 So it's under a heading attached context, but it doesn't say it's got to be called.
Something specific, so we could think about naming that.
**Jason Plumb (Splunk Inc.)** 22:15 Yeah, I mean, even Make Current is maybe not a great name, because it's like… It's really, like, become the current scope, or something, right?
And make current doesn't tell you… kind of what is being made current, you just have to know what the return type is.
I don't know. I'm being really, really pedantic here, but…
**Jamie Lynch** 22:38 Well, yeah, I mean, it's good that we consider this stuff.
**Jason Plumb (Splunk Inc.)** 22:42 Yeah. I feel like attached, though, mostly, I want to attach to something, and it reads funny to see, like, no arguments there.
**Juan Vega (New Relic, Inc.)** 22:50 The only… the only thing, like, I… because we have, like, a library on top of this, and sometimes I get confused, but the thing we did is we take advantage of, in Java.
They made the scope auto-closable, so you can… basically use it literally in Kotlin, you have these use methods, and you can use your scope.
And once the juice is finished.
It's over. You don't need to detach manually? That's the only…
**Jason Plumb (Splunk Inc.)** 23:21 have that. No, I think we already have that.
**Juan Vega (New Relic, Inc.)** 23:24 Okay, sorry, sorry.
**Jamie Lynch** 23:25 Yeah, I think the syntax is slightly different, but, yeah, I don't think we use, like, autoclosable directly, but we offer a way of wrapping an operation.
**Juan Vega (New Relic, Inc.)** 23:36 Okay, because I was reading the code, and the scope is not auto-closable, so that's why I was confused.
**Jason Plumb (Splunk Inc.)** 23:42 Right, so we talked about this last time, and I think the reason that Carlos offered for that not being true in Java, too, is scope auto-closable?
It is, okay. Well, I think that the problem, I think what was contentious about that is exception handling.
**Juan Vega (New Relic, Inc.)** 23:59 Hmm. Okay.
**Jason Plumb (Splunk Inc.)** 24:05 I just remember Carlos saying something about that, and that was some of the, you know, 5-year-old reasons why there was discussion about it.
**Jamie Lynch** 24:15 I think it was exception handling and setting the status of a span for the use cases.
**Jason Plumb (Splunk Inc.)** 24:20 Okay.
**Jamie Lynch** 24:27 Okay, I think for that one.
I can go and suggest a couple of potential names, and tag you on the issue, and… Let's see, how we feel about suggestions.
So I guess… If there's nothing more to discuss on context interface itself.
I thought we could have a look at the context storage.
So… This is basically a mechanism But allows… Need to specify how the current context is stored?
So the way this is implemented right now is basically you can… Install and uninstall a common context storage, object.
So, if you wanted to implement something like, fed local storage, for instance, it would look similar to this.
So, it's possible to… install and uninstall outside of initializing the SDK, or you can pass it in when the SDK is initialized.
**Juan Vega (New Relic, Inc.)** 25:54 Hmm…
**Jamie Lynch** 25:57 So yeah, here's kind of, like, the entry point.
And… the interface itself.
just allows you to get Vega on an interface, and… Also, attach, like, attach a context.
Which, again, I guess that kind of… We'll have to think about naming that.
**Jason Plumb (Splunk Inc.)** 26:27 Yeah, yeah, but at least this one has a parameter. Like, this one's clear, or it's, like, less… confusing. I didn't even think about it. I mean, the name is the same, but the fact that there's a parameter, I didn't even pause on it, so… Yeah, these two map identically to the Java names.
And the Java signatures, basically.
The only difference being that current in Java can return a nullable context.
Which is weird.
It's, yeah, if no… if no context has been attached, it'll return null.
**Jamie Lynch** 27:05 Okay.
Yeah, so…
**Juan Vega (New Relic, Inc.)** 27:11 But if you've…
**Jamie Lynch** 27:12 Sorry, go on.
**Juan Vega (New Relic, Inc.)** 27:13 Well, yeah, yeah, yeah, no, sorry, yes. I mean, it makes sense you may have not attached a context, but…
**Jason Plumb (Splunk Inc.)** 27:20 Right.
In which case, what do we return? Do we have, like, some invalid context or something?
**Jamie Lynch** 27:25 So, in this function, we return the root context.
**Jason Plumb (Splunk Inc.)** 27:31 The root context.
**Juan Vega (New Relic, Inc.)** 27:36 Also, the doc said that there's the current context, Oh, yeah, yeah, okay.
But it's weird that in Java, they decided to use a null, no? Because there are a lot of… there are other APIs in Java That they return the route when there is no context available.
**Jason Plumb (Splunk Inc.)** 27:59 It's true.
Yeah, and the implementation is confusing in Java as well, let's see.
Thread local context storage.
Yeah, so they're just calling get on the thread local, which could return null.
That's for the thread local version, and then… They have this strict one that delegates, but it's unclear, like, what that delegate actually is.
Delegate actually is.
With lazy storage, I'm just tracking through these Java classes.
Default.
The default is thread storage. There's a lot of plumbing that doesn't… Not that much, in Java, but I think it amounts to the thread local, of course, being the implementation, and that just is, like, a map that can return.
No.
I don't know if returning root… is spec compliant, is it?
It seems weird that we're doing… yeah.
**Jamie Lynch** 29:29 I know.
So… let's see… So, getting current context, it must return the context associated with caller's execution unit.
**Jason Plumb (Splunk Inc.)** 29:49 I mean, maybe that suggests that Java's not doing the right thing, because there is a case where you can… I mean, it probably, in practice, it probably doesn't happen, because root is always in scope.
**Jamie Lynch** 30:01 Yep.
**Jason Plumb (Splunk Inc.)** 30:03 And they just didn't want to… Pay the cost of, like, guarding against a null, is my guess.
But…
**Jamie Lynch** 30:13 You know.
**Jason Plumb (Splunk Inc.)** 30:14 That'd be a good question for the TC.
**Jamie Lynch** 30:17 Yeah, this kind of reads ambiguous to me.
So… I think that's… Yeah, I think maybe as an action.
I can ask Carlos back in… well, when he's back in January.
**Jason Plumb (Splunk Inc.)** 30:33 Yeah, I think it's worth… worth asking about.
Yeah, the spec maybe could actually use some… A few more words there.
**Jamie Lynch** 30:57 Okay, cool. Any other points on this interface?
**Jason Plumb (Splunk Inc.)** 31:11 Not for me.
**Juan Vega (New Relic, Inc.)** 31:13 No, it's okay.
**Jamie Lynch** 31:14 Okay, I thought I'd… Just maybe have a look at this as it's related to context, and then we can move on to some other topic.
But yeah, basically, we have this… interface called RunWithContext, which is currently an extension function.
But it just takes a block which returns a generic type.
And… yeah, it's basically just wrapping that operation, and… Attaching for context, and then detaching.
So… I think… Yeah, I would be minded to move that directly to the context interface itself, unless folks can think of a reason not to do that.
How do folks feel about… the API in general.
**Jason Plumb (Splunk Inc.)** 32:15 So, that puts the… The context on which this is being executed into the… into the scope of the block?
Like, how do you refer to that, or what's the use case? I'm missing something.
**Juan Vega (New Relic, Inc.)** 32:28 Skobner.
**Jason Plumb (Splunk Inc.)** 32:30 Cisco.
**Juan Vega (New Relic, Inc.)** 32:31 Yeah, but I think… You might also want to send the context down the block, maybe?
**Jamie Lynch** 32:43 So, this is effectively… Setting, the current context.
As… well, setting the current context.
**Jason Plumb (Splunk Inc.)** 32:52 Yeah.
**Jamie Lynch** 32:52 object.
And then… but operation runs, you can refer to the current context.
And then…
**Jason Plumb (Splunk Inc.)** 33:01 Yeah.
**Jamie Lynch** 33:01 detach his… from the Cohen context.
**Jason Plumb (Splunk Inc.)** 33:04 And the scope has nothing on it, like, there's no user-facing functionality on scope, so having that passed to the block is probably not helpful.
**Juan Vega (New Relic, Inc.)** 33:13 Okay.
**Jason Plumb (Splunk Inc.)** 33:15 So, scope. Yeah, context.current… I could see… I don't know, I don't know. I think that's… because we have context.current, I think that this is good.
And it's nice that it encapsulates the handling of scope.
It's then also the responsibility of that block to handle exceptions.
Right.
**Juan Vega (New Relic, Inc.)** 33:54 I'm… I'm not… I don't know if I'm getting ahead of OSF, but… wouldn't this be similar to wrapping? Like.
Or rubbing is part of the general aspect, and we don't need to define it here.
You know what I mean? Like, the context of the wrap we have in Java?
**Jason Plumb (Splunk Inc.)** 34:15 I think it's similar, I think it's analogous, yeah.
**Jamie Lynch** 34:17 Yeah.
**Juan Vega (New Relic, Inc.)** 34:21 I think we could… upset more… like, what I mean is… We could extend this to also upset, executor service, or… Coroutine scopes, or that kind of stuff.
So you can wrap more than a block. You can wrap… other things. I would need to check exact symptoms, to be honest, you don't know, but…
**Jason Plumb (Splunk Inc.)** 34:49 Yeah, I think that keeping this… outside of the… like, you were suggesting, Jamie, maybe moving it to the context.
If we think we might change it, maybe we hold off, or mark it as… Incubating, do we have a way to do that?
Yeah, AP.
**Jamie Lynch** 35:09 display the annotation on, like, other experimental API.
**Jason Plumb (Splunk Inc.)** 35:13 Yeah…
**Jamie Lynch** 35:13 Which I'd be fine with doing with anything that still has questions over.
And… I think… the executive service and co-routine.
That feels like… a good idea, so I think I can… yeah, we can raise an issue about that.
**Jason Plumb (Splunk Inc.)** 35:37 Cool, cool.
**Jamie Lynch** 35:45 Okay.
Any further comments on that one?
**Juan Vega (New Relic, Inc.)** 35:54 Nope.
**Jamie Lynch** 35:55 Cool.
Right.
This one is just the OpenTelemetry interface itself, so this is basically the… main entry point to the SDK, the fields I was interested in… kind of getting people's feedback on. We're just, like, for free providers, for, like, tracers, bloggers, and meters.
So this is what our interface looks like today. Yeah, so a tracer provider, logger provider.
Meet a provider… We also have… a config provider, which is still marked in development in the spec, so I suppose we just kind of move That annotation onto that individual property.
And there's also a read-only propagator, which allows you to get the Okay, so the SDK has configured.
**Jason Plumb (Splunk Inc.)** 37:00 I like it.
**Juan Vega (New Relic, Inc.)** 37:01 It's fine.
**Jamie Lynch** 37:04 Cool.
Okay.
Moving on, let's see how we got on movies?
So the next one was… Mechanism for adding spanned links.
So basically, span links allow you to reference other spans, and you can also Associates attributes when you're adding a link.
So basically there's two ways to use it. You can just pass in span context, or you can pass in a span context, and then… sets of tributes, like, like you would in other parts of the API.
**Jason Plumb (Splunk Inc.)** 38:01 I think it's deprecated.
**Jamie Lynch** 38:06 spam links.
**Jason Plumb (Splunk Inc.)** 38:08 Yeah.
**Jamie Lynch** 38:14 Doesn't seem to be yet.
**Jason Plumb (Splunk Inc.)** 38:16 Whaaat?
Really?
**Juan Vega (New Relic, Inc.)** 38:20 Where's the… where's depicated? The spellings or the attributes?
**Jason Plumb (Splunk Inc.)** 38:24 The span links…
**Juan Vega (New Relic, Inc.)** 38:26 Huh?
**Jason Plumb (Splunk Inc.)** 38:29 Let me… let me find out. I… yeah, this seems weird that it's not… Immediately obvious.
**Jamie Lynch** 38:39 I know there's been a lot of noise about events being deprecated, but they're not as deprecated yet.
And…
**Jason Plumb (Splunk Inc.)** 38:46 Oh, maybe I'm just conflating that with links. Yeah, my bad. No, I was thinking of span events. You're completely right.
Spam links are fine.
**Jamie Lynch** 38:57 Go ahead.
**Jason Plumb (Splunk Inc.)** 38:57 False alarm.
**Jamie Lynch** 39:05 Let's see… we see links… So yeah, a link requires span context of a span and optional attributes.
Shh… maybe called… And link.
**Juan Vega (New Relic, Inc.)** 39:39 I think this is…
**Jason Plumb (Splunk Inc.)** 39:40 So, yeah.
**Juan Vega (New Relic, Inc.)** 39:41 Yeah, it's good.
**Jamie Lynch** 39:43 Okay.
**Jason Plumb (Splunk Inc.)** 39:45 And it's interesting that, We chose to do attributes inside of a closure, I think that's fine. I think it reads nicely, it smells kind of idiomatic.
**Jamie Lynch** 40:01 Cool.
Yeah, I think, it's kind of implemented like that in a lot of places in the API.
**Jason Plumb (Splunk Inc.)** 40:09 Yeah.
I mean, I could see an… I could see an… I could imagine an overload.
that wants to… an attributes as a parameter, because, like, thinking from the usability perspective, if I have a bag of attributes sitting around, and I want to call that… if I want to create a link with them.
then how do I do it? Do I have to iterate inside my closure?
**Jamie Lynch** 40:34 So… Let me see, I think… We have… an extension… Function… But it basically lets you… Set attributes via a map.
Sometimes of what percentage.
**Jason Plumb (Splunk Inc.)** 40:53 But not by another… but not by another bag of attributes.
I mean, the map is analogous to that, but if I had another attributes mutator…
**Jamie Lynch** 41:07 Let's have a look at the attributes mutator. I've got a feeling there's a way of, getting a map back off it.
**Jason Plumb (Splunk Inc.)** 41:15 Okay.
**Jamie Lynch** 41:17 Well, I mean.
**Jason Plumb (Splunk Inc.)** 41:19 whatever, I guess what I'm… all the stuff I'm talking about is, like, future enhancement anyway, so I think the… I think the API is good right now.
**Jamie Lynch** 41:27 Okay.
**Jason Plumb (Splunk Inc.)** 41:28 Yeah.
**Jamie Lynch** 41:29 Cool.
Okay.
I think… can hopefully… quickly try and tackle span events, and then probably call it a day.
So this is the API… But might be getting deprecated quite soon.
**Jason Plumb (Splunk Inc.)** 41:52 Yeah.
**Jamie Lynch** 41:53 But it hasn't been yet. Yeah, so basically… Given a span, you can add an event with a name, And VEM as an optional Load of attributes, and also a timestamp if you want to specify the time.
Yeah, so it's a fairly simple API right now.
events.
**Jason Plumb (Splunk Inc.)** 42:30 This OTEP, it's so confusing.
**Jamie Lynch** 42:32 Hmm.
So… Yeah, I'm not sure on what the, maybe this is one for Carlos to go above input on, on what… Your desired end state is.
I know that there's VOTech, who, you're looking at was saying, That should be, like, a… processor.
It kind of replaces this.
**Jason Plumb (Splunk Inc.)** 43:05 Yeah, exactly.
But the API, specifically the OTEP does call out the fact that they want to deprecate the API.
And then, as a stopgap, there's an implementation that would bridge over to logs.
But it looks like… The deprecation hasn't actually happened in the spec part of it yet.
Maybe I'll ask about that tomorrow in this spec call?
So I'll take that as an action item, and I'll put something on there.
Just to get… try and get clarification on that.
**Jamie Lynch** 43:58 Awesome.
Yeah, that'd be great.
Cool. I think we are basically at time, so we can stop it there.
**Juan Vega (New Relic, Inc.)** 44:14 I wonder… sorry, I wonder if time is timed by default shouldn't be zero, but this is a minor, because I read, like, either the time at which the event was added.
For Augusta timestamp. So it might be the default might not be… might be clocked on now, and not zero.
**Jamie Lynch** 44:32 booked up now. Yeah, I think that'd make sense.
**Juan Vega (New Relic, Inc.)** 44:37 That's the only minor, like…
**Jason Plumb (Splunk Inc.)** 44:40 No, it's important, though. That's a good catch.
Yeah.
**Jamie Lynch** 44:46 H.
**Jason Plumb (Splunk Inc.)** 44:47 Cool, y'all. Well, have a lovely holiday season, and Happy New Year.
**Juan Vega (New Relic, Inc.)** 44:52 Likewise.
**Jamie Lynch** 44:53 New York.
**Ilia Liferov** 44:54 Yeah, bye. Bye.
