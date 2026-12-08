SIG: Kotlin SIG
Date: 2026-12-07
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Hanson Ho** 00:16 Good morning.
Good afternoon.
**Jason Plumb (Splunk Inc.)** 00:19 And here we are again.
**Rafael Nicolau** 00:22 Hello, everyone.
**Jason Plumb (Splunk Inc.)** 00:24 How's your baby doing?
Jamie?
**Jamie Lynch** 00:29 Baby's fine, but a 3-year-old.
**Jason Plumb (Splunk Inc.)** 00:33 Oh, no. Okay.
**Jamie Lynch** 00:35 Don't worry.
**Jason Plumb (Splunk Inc.)** 00:37 One… It's an ever-changing adventure.
**Jamie Lynch** 00:44 Well, I hope it's changing.
**Hanson Ho** 00:48 Positively, positively.
**Jason Plumb (Splunk Inc.)** 00:50 Yeah.
**Jamie Lynch** 00:59 Cool, so I'll just give it a couple of minutes, for folks to add any items to your agenda. The only thing I had was just, kind of.
Going through some interfaces and having a look at them.
Which I guess we can just make a start with, the first one. But if folks do think of things, add them in and we can jump to them, because this will probably take up quite a bit of time.
**Hanson Ho** 01:43 Sounds good.
**Jason Plumb (Splunk Inc.)** 01:45 I can't be the only one still adjusting to the new PR review layout, where everything's on the top as the new stuff. Like, oh… I know you can switch it, it's just like… It's an adjustment. It's weird.
**Hanson Ho** 01:56 I get it. I think it's gonna be better when we adopt, like, when we're used to it, but, like, right now, it's still jarring. I go to the beginning, it's like, oh no, I gotta go back to the top.
**Jason Plumb (Splunk Inc.)** 02:04 Every time, I know.
**Jamie Lynch** 02:07 Or is that this button, or…
**Jason Plumb (Splunk Inc.)** 02:11 Yes.
**Jamie Lynch** 02:13 Okay.
**Hanson Ho** 02:13 Oh, I didn't.
**Jason Plumb (Splunk Inc.)** 02:15 turned off, I think.
Like, by default, well, I get the overview page by default now.
**Hanson Ho** 02:20 I do, too. I don't know if it's, if it's an A-B test, or if it's an explicit setting. Bought me into all new UI, maybe I click that once in a while, or once upon a time.
**Jamie Lynch** 02:34 Cool. So… Yeah, I think after last week's meeting, we made some… We had some feedback on the Spang Context API, so I made a couple of changes. So rather than… create invalid span context and create span context. The syntax now looks like span context invalid, and span.context.create.
Yeah, so it's basically on the companion object, so it would… Look.
Kind of like… This instead of that.
Ben… B… We added a… convenience getter for is sampled, and I think those will be… only changes… On this PR, if I can remember.
So… Do folks feel like that's okay? Do we need to spend more time on this?
**Jason Plumb (Splunk Inc.)** 03:46 I have a nitpick, which is… I don't know what is more idiomatic in Kotlin, but, like, certainly the Java being classic syntax is, like, is whatever, like, is sampled is invalid, and it seems like we have a mixture here, where one of them is is something, and the other one's just invalid.
So I think being consistent… I don't know what's more idiomatic, though.
**Jamie Lynch** 04:11 Sure. So, for this… Invalid is returning to… it refers to an actual object on the companion.
**Jason Plumb (Splunk Inc.)** 04:23 contracts.
**Jamie Lynch** 04:24 So… that'll just be an invalid spam context.
**Jason Plumb (Splunk Inc.)** 04:27 Yeah, the Boolean kind of thing then wouldn't apply to that method, which is why… Okay.
**Hanson Ho** 04:38 I think we are using… still using the, the beans, convention. It's not… if we were using, yeah, it'd be sampled, and it's not sampled.
**Jason Plumb (Splunk Inc.)** 04:48 No, I think this is okay. I don't know why. It just… it wasn't clear to me instantly.
This is fine. Yeah, this is good.
**Jamie Lynch** 04:57 Cool.
Handsome, happy about.
**Hanson Ho** 05:06 Yep, like I said that.
Or I… approved it.
**Jamie Lynch** 05:13 Cool. We can spend a bit of time Picking up package, then… So let's… Public baggage.
So, again, kind of with the… feedback from last week in mind, I've altered it.
So that the API would look like baggage.create and baggage.empty, rather than createBaggage and createEmptyBaggage.
So, it's, we're kind of, like, discussing on the assumption that those APIs will be in place.
Yeah, so… Baggage is basically an interface to allow A bunch of, like, key-value pairs to be propagated over a context.
So the example usage looks kind of like that. You can get an empty baggage, or create one.
Buzz.
syntax to, like, Add or remove values.
It's a mutable.
And… What else is that?
Another copy, API.
**Jason Plumb (Splunk Inc.)** 06:38 Let's get all values…
**Jamie Lynch** 06:41 Yeah, so it's getValue, get all values… Set.
Yeah, so that's… One thing that's not fair, actually.
**Jason Plumb (Splunk Inc.)** 06:56 Which thing?
**Jamie Lynch** 06:59 Get all values.
**Jason Plumb (Splunk Inc.)** 07:01 ASMAP covers that.
**Jamie Lynch** 07:02 Oh, as Matt, yeah.
**Jason Plumb (Splunk Inc.)** 07:03 Yeah.
Yeah, I think it's good.
**Hanson Ho** 07:16 Is there, like, API method name guidance where somebody will say, hey, ASMAP should be called getAllValues? If it doesn't, I think ASMAP is better.
**Jason Plumb (Splunk Inc.)** 07:28 It's worth asking. I don't think that there is, and I think that Java has ASMAP, but I'm checking right now.
Java has ASMAP, and they also have a for each with a byte consumer.
So, I think ASMAP is fine.
**Jamie Lynch** 07:51 Yeah, that feels reasonable then.
Okay. If everyone's happy with that, we can move on.
Okay, I thought we could maybe have a look at scope. So, this is part of the context API.
So… basically… But odd… There are ways to, like, automatically set the current context, but there's also a way… to manually attach and then detach a context. I think the way we've chosen to do it in the Kotlin API is to… have an object called Scope.
And, yeah, it's a really straightforward interface, like, You called detach, and… As long as it was a balanced call to detach the context, it will return true.
In terms of usage… Yeah, you'd have your context object, you'd call context.attach.
And then… that would make for… This context object for current context.
And then you could detach.
That context at a future date.
**Jason Plumb (Splunk Inc.)** 09:42 Something that is… It's been years, but I'm thinking that Java either has or we tried to add, and it never took hold.
Some sort of, like, auto-closeable…
**Jamie Lynch** 09:56 Hmm.
**Jason Plumb (Splunk Inc.)** 09:56 Ability for the scope, so that you could do a scoped operation and have it, like, automatically, like, cleanly detached.
So you don't forget that and leak scope.
Yeah, I mean, this is just something to think about for here. I don't remember exactly where Java landed, but…
**Carlos Alberto Cortez (Dash0)** 10:14 Are you talking about the try-catch, something that would help the try-catch?
**Jason Plumb (Splunk Inc.)** 10:18 Or just try, right? Try with resources.
**Carlos Alberto Cortez (Dash0)** 10:22 Because I remember that something that was removed from there was… I don't remember the details at this moment, but it's like, it was helping people go for a bad practice, that you close the scope, but you don't report the error. Something like that.
**Jason Plumb (Splunk Inc.)** 10:39 Oh, maybe that's what it was, is that it was… yeah, it was consuming errors, exceptions, or something.
**Carlos Alberto Cortez (Dash0)** 10:45 Yeah, so, I mean, it's good, because it was actually close in the scope, but no error has been reported was… was bad.
**Jason Plumb (Splunk Inc.)** 10:52 Yeah…
**Carlos Alberto Cortez (Dash0)** 10:54 But for the record, Python does have this, like, similar to OctoClausable, because they actually allow you to still report errors.
**Jason Plumb (Splunk Inc.)** 11:02 Okay.
**Carlos Alberto Cortez (Dash0)** 11:03 Google looked at that, yeah.
**Jason Plumb (Splunk Inc.)** 11:05 Yeah, what you're saying is sounding familiar, like, you're… you're triggering something back there, so I think… Okay, I wouldn't… I wouldn't probably get too deep on this. I mean, anybody who's calling attach kind of needs to know what they should be doing with that scope, I guess.
**Jamie Lynch** 11:23 Hmm.
**Hanson Ho** 11:27 It might be something we can add later, like, syntactic sugar, where you pass in a lambda, and it'll open and close for you, and do the right thing, and finally, and… In terms of also re-throwing, if you feel.
**Jason Plumb (Splunk Inc.)** 11:39 Yeah. And then that all lives on the context, and you basically don't use the scope for anything. Like, then it's not really a user-serviceable.
**Hanson Ho** 11:47 No.
**Jason Plumb (Splunk Inc.)** 11:48 thing. I always… this scope always seemed a little bit leaky to me, because it, like, it always pairs with context, and, like, the fact that a user has to touch scope, which has nothing but detach, always seemed… Weird to me.
**Hanson Ho** 12:02 It makes instrumentation quite brittle, because you're basically… you have to know what you're doing, and nothing is affecting things in between, so it's… Yeah, how sharp do you want the knife to be?
I think it's clear.
**Carlos Alberto Cortez (Dash0)** 12:19 You mean Hanson grading instrumentation, right? Not using instrumentation, hopefully.
**Hanson Ho** 12:24 Oh, yeah, writing instrumentation. So if you have a workflow that's instrumented, and someone goes and modifies it, knowing that your instrumentation isn't going to break because some context was changed under your foot, or under your feet, I think that's the part that makes it tricky, but this is just a strict API, so I feel like having a detach for attach, makes total sense, and if we want to do anything else on top of that later, we can… we can think about it as Syntactic sugar, but for right now, I'm totally okay with what we have.
**Jamie Lynch** 12:57 Okay. Yep, cool.
So… As an action, I can create a follow-up issue to… maybe think about autoclisle pool? Or I might not even need to… Do that if folks are happy enough to… Do it later.
**Hanson Ho** 13:17 I would say somebody can bring it up if they want to, Yeah, doing this type of attach or detach.
is advanced, so… I don't want to build anything.
**Jason Plumb (Splunk Inc.)** 13:31 Yeah, I think that's probably a reasonable, practical approach. I think if you're gonna do this comment, I think just maybe mention that the problem with auto-closable historically has been exception handling.
So you can imagine a bunch of different ways of doing this, like, you could pass a second closure, you could pass a second whatever, but like, you know…
**Jamie Lynch** 13:58 Yeah.
**Jason Plumb (Splunk Inc.)** 13:59 At that point, do you really get all the benefits of… Not touching scope.
I don't know.
**Jamie Lynch** 14:12 Okay.
Cool. I think… But, yeah, I think… That feels like a good closure to me. So if everyone's happy, we can move on to the next one.
**Jason Plumb (Splunk Inc.)** 14:29 There's no PR for that scope change yet, right?
**Jamie Lynch** 14:33 no, I think, yeah, the change would just be, like, removing the annotation.
**Jason Plumb (Splunk Inc.)** 14:41 Yes.
Cool.
**Jamie Lynch** 14:45 So, next up, it's kind of… Bree together.
I thought we'd have a look at text map propagator.
So there's a couple of parts to this. There's also a text map.
setter and a text map getter.
So, this is what the interface looks like today. So there's three functions, there's fields, which returns all the fields, but the propagator can read or write.
as inject, so it lets you basically write into a context, using the text map setup and the carrier.
And extract, which does the reverse.
I think we've got a worked example with a baggage propagator.
So… Yeah, it supports the baggage field.
So, if you're injecting, you pass in a context, You get the baggage entries, and then you can encode them on the header.
Then, with extract, you're just doing the same, but in reverse.
So… I think this… kind of matches up with what the spec says. You've got to… Define fields… There's an inject function… That takes a, textamp Setter… And there's an extract.
function as well.
To… Folks have any comments, questions on this so far, or should we kind of dive into… These two to discuss it further.
**Jason Plumb (Splunk Inc.)** 16:56 The naming of the setters… we have separate, we don't have separate interfaces, we just have the one interface.
And the implementations… are there separate implementations? I know it's out of scope for this discussion, but…
**Jamie Lynch** 17:13 For… For which? For text map propagator, or…
**Jason Plumb (Splunk Inc.)** 17:17 Yeah.
We'd probably just have one implementation.
**Jamie Lynch** 17:24 Yeah, I think… Pers… Like, a couple of different implementations, like, there's a baggage propagator.
Like, trace context propagator.
I think there's potentially some others.
**Jason Plumb (Splunk Inc.)** 17:44 I guess I was thinking of the higher level, where it's the text map setter.
But that kind of sits on top of this API, right? It sits above, conceptually above the API.
**Jamie Lynch** 17:55 Yeah, so the text maps that are… Let's see if we've got any… Usages of it.
I've got a feeling there's just… One, or possibly two.
Usages of it.
I think I've got a pull request open, actually, which, I'm not… it's fine, miss.
Yeah, I think… I think there's just one implementation of TextMapSetter and TextMapGetter, which works on just a map of, string key-value pairs.
**Jason Plumb (Splunk Inc.)** 19:11 That's cool.
Yeah, I think that's fine.
It's looking… looking good.
**Jamie Lynch** 19:21 Cool. And, yeah, just for completeness, this is the text map getter interface as well.
**Jason Plumb (Splunk Inc.)** 19:53 That seems good.
**Jamie Lynch** 20:01 Cool.
Did anyone else have any comments on any of these V interfaces?
Okay, cool. I'll assume we're happy with those.
Cool, I mentioned missile.
take a bit of time to discuss. I just put it in there in case we had a bit of time.
Oh.
Jason, did you have something else you wanted to discuss first?
**Jason Plumb (Splunk Inc.)** 20:45 Yeah, just the process of going through and looking at each of these issues reminds me of… if you took the corpus of the examples across all of these interfaces, we basically have a nice set of examples.
And this is something that the Java repo did a long time ago, was to start up this examples repo, where if someone new to OpenTelemetry said, hey, I'm writing in Java, how do I add a field to, you know, a propagator? Like, how do I add baggage? How do I, create a child span of the current context span? Like, all of those little things that we've kind of… this outline here kind of shows a lot of that good examples, and so… We might want to consider bootstrapping. It doesn't necessarily have to be a separate repo, but something… To make these more findable, whether it's just another subdirectory, or… We do have examples already, look at that.
**Jamie Lynch** 21:38 Yeah, I was just… We do have…
**Jason Plumb (Splunk Inc.)** 21:42 Oh, yeah.
**Jamie Lynch** 21:43 Docs. I wasn't sure how useful they'd be specifically for this, Yeah, perhaps there is actually…
**Jason Plumb (Splunk Inc.)** 21:55 Hopefully these stay and they don't drift, but… Because, you know, it's easy for a Markdown file to drift, whereas if it's actual code, it's less… Less easy.
**Jamie Lynch** 22:05 Yeah, the cool thing about this is it is actually compiled as code as well,
**Jason Plumb (Splunk Inc.)** 22:11 It is?
**Jamie Lynch** 22:12 snippets are compiled as code against the API, so that version, Drift.
**Jason Plumb (Splunk Inc.)** 22:17 Where does that happen? That's magic.
**Jamie Lynch** 22:21 Yep, a little bit of magic. So it's all kind of, like, copied in from here via Gradle task, and this Compiles for source files.
**Jason Plumb (Splunk Inc.)** 22:29 What's so good?
Cool. Thank you for showing me that.
I had no idea.
**Jamie Lynch** 22:41 Yeah, this is pretty new, but I'm hoping this will… Kind of grow and grow over time.
**Hanson Ho** 22:51 Getting this stuff updated, or verified and updated, is super important, and having an automated step to basically change something, it'll go and rerun this, it's like, hey, stuff got broke.
Magic is possible these days.
**Jason Plumb (Splunk Inc.)** 23:10 Does it happen in PRs?
Did, like, do we run that generation or checks in PRs?
**Jamie Lynch** 23:18 Yeah, I believe there's a check, that basically runs against a PR and checks if they get out of sync.
**Jason Plumb (Splunk Inc.)** 23:26 Cool.
**Jamie Lynch** 23:27 Don't quite remember.
where it works, I imagine.
From the top level.
Build a cradle, maybe?
**Jason Plumb (Splunk Inc.)** 23:35 Nice.
**Jamie Lynch** 23:38 Yeah.
So, configure doc snippets… So yeah, we're basically sharing the source files.
And then we copy certain regions from… dot snippets into more damned vials.
Even if fails if they don't match.
**Jason Plumb (Splunk Inc.)** 23:58 Yeah, that's awesome. That's so cool.
Nice.
**Jamie Lynch** 24:11 Okay.
Cool. So, I guess we can chat about context a bit.
Which will probably take up the rest of the time.
So… yeah, this just kind of shows an example of what Context looks like today.
So… It's about the operations on the context interface itself, rather than, like, how you create a new object, or how you store it, and kind of semantics like that.
Basically, if you want to… Set or retrieve, you pass in a context key.
So you've created a contacts key… Like above, you need a specific type, which denotes the value you used.
When you set… Key-value pair, That will create a new context object.
So it's similar to, kind of, map semantics.
Attaching and detaching a scope, we kind of… already covered. This just shows you how to get the scope reference.
And then there's also APIs to store a span or span context.
and… also… Store and retrieve baggage.
**Jason Plumb (Splunk Inc.)** 25:50 That second line where you get… A field out of the context there, or out of the… out of the new context.
Because those keys are strongly typed, that GET is also strongly typed. Is the string on the left-hand side necessary?
It might not be… Certainly doesn't hurt, like, it's clarifying, but maybe it's optional?
**Jamie Lynch** 26:14 I think… It would depend on the type inference.
Is my understanding. So, perhaps if you're using it as a string later on in the function, I think… The explicit typing here wouldn't be necessary, but otherwise you might need to either add the explicit type, or you can add the generic type here.
**Jason Plumb (Splunk Inc.)** 26:37 Right, right, okay, because it won't… the parameter… The return… sorry, the return value of get is typed to the parameter type as well, but if you're saying a value isn't used elsewhere, then it doesn't have enough to infer.
**Jamie Lynch** 26:53 Well, it might do, actually, with the context key, because that holds some type of information. Yeah, in terms of what it looks like, yeah, we're just supplying a generic here.
**Hanson Ho** 27:09 If it compiles, it's fine. If it doesn't compile, if you remove it, then, you know, the problem is.
**Jason Plumb (Splunk Inc.)** 27:17 It's just, like, this weird corner case in the type scheme of Java that seems to have carried over.
Anyway, context looks good.
**Jamie Lynch** 27:32 Cool.
Hanson, any… any feedback?
**Hanson Ho** 27:38 Nope, looks good.
**Jamie Lynch** 27:41 Okay.
**Carlos Alberto Cortez (Dash0)** 27:43 Wait a second, if I can say something? I just realized that… When you… you can actually access span and backlash in context.
That's in the context interface itself, right? It's not, like, some sugar.
**Jamie Lynch** 28:01 Yes.
**Carlos Alberto Cortez (Dash0)** 28:03 I have mixed feelings about that, to be honest.
In Java, I think it was implemented via a helper or something.
That basically, when you have, like, spam, you declare some… you implement some interface, and then it just, like, automatically blocked.
Yeah, I don't know, I… probably I will go… I will go after the call and go and check what other languages do, but yeah, I'm not sure. I mean, I know it's useful, and especially that Bagash and Spence are first-class citizens, but I have a little bit of mixed feelings.
About that, so I will be doing some digging after the call, just for your information. Once I do that, you can decide, you know. Of course, the final call is on you.
**Hanson Ho** 28:55 You mean the… you mean the dot span, access within the context?
**Carlos Alberto Cortez (Dash0)** 29:00 Yeah, correct.
**Hanson Ho** 29:13 What?
It was just a nice syntax sugar to get a common operation.
Because you can theoretically just retrieve it, if you provided the key.
Right?
**Jason Plumb (Splunk Inc.)** 29:29 Yep.
**Jamie Lynch** 29:30 Yeah, I've got a feeling that Java might… basically… Invert the semantics, so there's, like, span.covent, or… and baggage.covent.
**Carlos Alberto Cortez (Dash0)** 29:42 Yeah, I'm checking Java now, and basically what you do there is that span, extend, or baggers, they implement this interface called implicit Context.
Kikid.
Yeah.
**Jason Plumb (Splunk Inc.)** 29:59 Yeah, there's a separate interface for that, that has the make current and storing context.
**Carlos Alberto Cortez (Dash0)** 30:04 Yeah, correct.
**Hanson Ho** 30:10 So, context remains… Free of… Knowledge of specific, keys, or retrieval of… from keys.
And everything else is put on.
something else to basically call the context generic APIs.
With some knowledge of what keys are called to get stuff.
That's the pattern.
**Jason Plumb (Splunk Inc.)** 30:37 That sounds right.
**Carlos Alberto Cortez (Dash0)** 30:39 Yeah, in general, yes. Details aside, I think that's more or less the idea, yeah.
And I think that in that regard, the idea of context is that, in theory, it can be used even when you are not using It spans, you know?
**Jason Plumb (Splunk Inc.)** 30:56 Yes, yeah.
I think that is the feature.
So, like, for example, in Java.
They… the context is its own module, and it has no dependencies on the tracing or any other APIs.
It depends on common, but whatever, that's its own… it doesn't… there's no dependency from the context module to anything in tracing.
So I think maybe that's the benefit.
**Hanson Ho** 31:31 Do we have that dependency?
**Jason Plumb (Splunk Inc.)** 31:34 Well, where does context live, I guess, is the…
**Hanson Ho** 31:37 What context was lower?
**Jamie Lynch** 31:39 is in the…
**Jason Plumb (Splunk Inc.)** 31:41 Maybe not. Yeah.
**Hanson Ho** 31:43 Oh, it's in API, okay.
**Jamie Lynch** 31:45 Yeah.
**Hanson Ho** 31:46 So it could read itself.
**Jason Plumb (Splunk Inc.)** 31:49 So how do you feel about that, Carlos, with context being in the API?
**Carlos Alberto Cortez (Dash0)** 31:53 That's actually what Python does.
**Jason Plumb (Splunk Inc.)** 31:55 Okay.
**Carlos Alberto Cortez (Dash0)** 31:56 context and API, but even though they live in the same package, Context doesn't include Span or baggage references, trying to keep it independent, let's say.
So yeah, so basically there are two things. The package thing, which Java keeps separate.
And then the logical part, which is that, you know, for example, as I said before, Python has context in the API, along with traces, metrics, baggage, etc. But context itself, even though it's in the same package, it doesn't have any reference there.
**Hanson Ho** 32:31 So the suggestion, at least if… I mean, one thing we move with the packages and stuff, but is to extract all the API that mentions span, out of the context object and put it inside span itself, or extension function to span, so it's…
**Carlos Alberto Cortez (Dash0)** 32:48 Yeah, that would be one thing to consider, unless it becomes too weird, like, over-engineered.
the Frankenstein alike, but that… that could be one thing to consider, yeah. I think… I don't know how you guys feel, but I think it's okay that context lives here.
it's not like in Java, like, you will have, like, many different potential implementations and all that stuff. Here's, like.
So, in my opinion, it's fine to keep context in the same API package.
**Jason Plumb (Splunk Inc.)** 33:19 Are there use cases for context outside of tracing?
It's too early for me, and I need another cup of coffee, maybe, to think this through, but…
**Carlos Alberto Cortez (Dash0)** 33:32 Well… There's this thing that… another tab that is merged called Context Scope Attributes.
That you basically are just putting, like, vanilla attributes in the context, and then signals can optionally consume them.
But this is something that exists in a merger tab, but it's not part of the spec yet.
**Jason Plumb (Splunk Inc.)** 33:53 Okay.
Well, the idea is that you could… the idea being that you could do whatever you want with… a context, you could put stuff in there during just generic code execution.
Arbitrary code execution could just, like, put stuff in the context.
**Carlos Alberto Cortez (Dash0)** 34:09 Yeah, Greg.
**Jason Plumb (Splunk Inc.)** 34:10 And signals, whether it be any of the signals, could potentially then grab that same value out of the context.
**Carlos Alberto Cortez (Dash0)** 34:17 Right, yes, and it will be for attributes specifically, you know?
**Jason Plumb (Splunk Inc.)** 34:20 Yeah, so, like, if a measurement was being taken, and you wanted to, like, add a dimension, then you can do that. Okay.
Interesting, yeah.
**Hanson Ho** 34:29 So, if we want to extract span out, do we want to extract baggage out, and is there anything else that is basically a key-specific? So is this just baggage and span?
**Jamie Lynch** 34:41 I think it's package and spun, really.
**Hanson Ho** 34:45 Okay, so this is… that leaves the, it leaves the interfaces as attach, get, and set keys.
**Jason Plumb (Splunk Inc.)** 34:52 Yep.
**Hanson Ho** 34:56 That's very similar to… Some of the other… Map things that we have, except with the attach.
Like, baggage, like, isn't baggage, like, a… Effectively the same thing, except maybe more restrictive.
**Carlos Alberto Cortez (Dash0)** 35:16 Yeah, long story short, yes, Hanson, that's correct.
**Jason Plumb (Splunk Inc.)** 35:21 Just with its propagation hat on tighter.
**Hanson Ho** 35:24 Right.
**Jason Plumb (Splunk Inc.)** 35:25 Yeah.
**Hanson Ho** 35:27 Yeah, the non-span use cases almost… they almost seem like use cases for baggage, if we just need, like, you know, string value, or key value pairs passed down, passed around.
Which is why baggage, when I first looked at it, it was like, oh, this is just like a context, but it's not. It's… it's slightly different.
**Carlos Alberto Cortez (Dash0)** 35:49 Yep.
**Jamie Lynch** 35:54 Cool, I think I'm happy to… go away and… Kind of, like.
hopefully come back next week with something to propose on that API.
**Carlos Alberto Cortez (Dash0)** 36:06 Yeah, and thanks so much for that, and I guess a small question, just to get also more details into the plate.
Would it be bad if, for example, this part about Putin span… and baggage accessors at context level are removed, worst case. But then later, we could remove them… we could add them back later on. Would that be a problem?
Oh.
you know, I don't know, like… I understand.
I think I understand what… the pain that you are trying to prevent, but, you know, we can just be more conservative for now. Worst case.
**Hanson Ho** 36:48 I'm okay if changing this just makes the internals work fine, and the change really is, you know, someone who wants to use this API, are they going through the span object, to basically say, find me the key, or return the value associated with whatever key That, a span would be stored as in context. I'm saying.
Excuse me.
Same thing for baggage. I'm… I'm okay, like, that, like, like, like what Jamie has there, span.current is… is fine. It's really.
**Jason Plumb (Splunk Inc.)** 37:22 I don't.
**Hanson Ho** 37:22 AI asks.
**Jason Plumb (Splunk Inc.)** 37:24 I don't know if this group has done the bike shedding on the name Attach or not. I'm sure that it went through a lot of bike shedding in the Java side, and so I'm probably very strongly biased, but… To me, attach implies that you're attaching it to something.
And when you call attach and there's no parameters, it's kind of unclear to a casual reader what that is attaching to, which is really, like, the current, like, global… scope, or… I don't know, there's another word that is already overloaded in OpenTelemetry, like, context and… but you're attaching to something, whereas, in Java, they just call it make current. And if you look at the implementation, it calls attach, right? Like… It's attaching to us like a global, so… I don't know. Attach reads slightly funny to me.
It feels, when I casually read it, it feels like something's missing, like a subject, right?
Like, to what are you attaching? I don't… I don't know.
But make current… It's, like, explicitly magic. It's like… You know, it's like, you… You're just making it the current thing. The active one.
**Hanson Ho** 38:41 But then… I want to go through the bike chart again, but the detach and make current is…
**Jason Plumb (Splunk Inc.)** 38:47 asymmetric.
Like, attach and detach is… is purely symmetric.
**Hanson Ho** 38:55 And is attach… does attach have… have meaning that… is span-related at this point? Like, does attach make sense, if you're using context in a way that's not related to spans?
**Jason Plumb (Splunk Inc.)** 39:10 I think that part… I think that aspect is okay for me.
**Hanson Ho** 39:17 So there's some… Current context from which The default, or whatever context is derived and attached does that.
**Jason Plumb (Splunk Inc.)** 39:28 Yeah.
**Hanson Ho** 39:36 Does Attach need the span at all? Like… Like, does pulling it out… No. Okay.
**Jason Plumb (Splunk Inc.)** 39:43 And… I mean, maybe it's a… maybe it's a smell, too, that, like, Java exposes make current, but its underlying implementation on storage is also just attach. So why not just call it attach? Like, just let it be a delegate.
Which is really what we've done.
**Hanson Ho** 39:58 Yeah.
**Jason Plumb (Splunk Inc.)** 40:00 Yeah, I don't know, it's probably not worth digging. If no one else gets little… twitchy about that, then it's probably fine. It's probably just my bias.
**Hanson Ho** 40:09 I prefer attached when the thing that undoes it is detach. It's just…
**Jamie Lynch** 40:15 Hmm.
**Hanson Ho** 40:16 Even semantically, maybe it… lacks a bit of coherence, you know, what are you attaching to? Also.
**Jason Plumb (Splunk Inc.)** 40:24 I understand.
**Hanson Ho** 40:24 That's okay.
**Jason Plumb (Splunk Inc.)** 40:25 How does the spec even refer to that, like…
**Jamie Lynch** 40:29 How does it describe? A touch.
**Jason Plumb (Splunk Inc.)** 40:31 No, I'm sure it says attached, but like…
**Hanson Ho** 40:33 There we go.
**Jason Plumb (Splunk Inc.)** 40:34 to what? Like… Oh, it just says it's an association with the current execution unit, there you go.
**Jamie Lynch** 40:42 Yeah.
I think on some… I remember reading that on some languages.
it's… you're gonna be passing in the context parameter, like, I think maybe in, like, Go, you could… Attach, like, then pass in context as a parameter.
**Jason Plumb (Splunk Inc.)** 40:59 Yeah.
Cool. I don't think we have to belabor that anymore.
And then we're almost out of time.
**Jamie Lynch** 41:10 Okay, cool. Anything else anyone wants to… Bring up quickly.
**Hanson Ho** 41:21 So next week is the last meeting?
of the year, and we're skipping the next two. Okay.
**Jason Plumb (Splunk Inc.)** 41:29 Yeah, the 14th we'll meet, and then the… yeah, yes.
**Hanson Ho** 41:33 Alright.
**Carlos Alberto Cortez (Dash0)** 41:35 Oh, by the way, I'm… I will not be here flying to Mexico for holidays next week, so I will not be, here, and I will probably go… be gone… this will be my last week, so if there are any reviews from my side, Jamie, or Hanson or Jason, let me know.
Yeah, and then we'll be effectively gone the rest of the month, and I will be back in January, of course.
**Jason Plumb (Splunk Inc.)** 41:58 That sounds nice.
**Hanson Ho** 42:01 SEO.
**Jason Plumb (Splunk Inc.)** 42:02 Oh, in the winter? Yeah, heck yeah. For, like, Christmas, too? Yeah.
**Carlos Alberto Cortez (Dash0)** 42:06 That's great, yeah, you know, I am… I am not used to.
to the European winter, man, I got to survive, you know?
**Hanson Ho** 42:20 Cool. All right, I expect people will be, like, dropping off, in the coming weeks and returning in January, so, things are gonna grind down, but it's good to get this one over the line.
**Jason Plumb (Splunk Inc.)** 42:33 Cool. Yeah, Carlos, thanks for your help, and happy holidays.
**Hanson Ho** 42:36 Yeah.
**Carlos Alberto Cortez (Dash0)** 42:37 Yeah, 13%.
**Hanson Ho** 42:40 Bye.
