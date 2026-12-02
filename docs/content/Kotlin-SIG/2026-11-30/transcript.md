SIG: Kotlin SIG
Date: 2026-11-30
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Hanson Ho** 02:27 Hello?
**Ilia Liferov** 02:38 Hey, guys.
**Hanson Ho** 02:40 Hello?
**Jamie Lynch (Palo Alto Networks)** 02:48 I will just, drop this.
In the chat, so if anyone has anything they want to discuss, please add it in.
I'll just give it, 30 seconds, and then we can, make a stop.
Cool. So, my first item was probably gonna take a lot of time, so… I think Hanson will probably discuss yours first, and if, like, add items to the agenda, I think we can just skip to theirs, because I don't want to block off all the time.
**Hanson Ho** 04:59 Just as I put food in my mouth, because I thought there was no shopping. So, Jamie put up a version strategy, a versioning strategy, excuse me, for the, for the repo, and kind of what we support and things like that, and what versions mean, what we can bump, da-da-da, all that stuff. It's very reasonable to me, but since this is just something we're going to commit to as a repo, as a project, I think we should all have a look.
And give a thumbs up, or discuss specific, items that we think, we want to do something different. But… What's a…
**Jamie Lynch (Palo Alto Networks)** 05:38 Yep, thanks, but I forgot I opened this.
**Hanson Ho** 05:55 We'll show you one point I want to point out is, bumping Kotlin doesn't… Kotlin version… minimum Kotlin version requirement.
Doesn't bump major version, because this will have to be done fairly frequently, and it's… it's like bumping Android minimum requirement for an Android library.
our hands are sometimes forced, and I don't want, basically, other orgs to dictate what our major versions are, so…
**Jason Plumb (Splunk Inc.)** 06:23 That's called out in here.
**Jamie Lynch (Palo Alto Networks)** 06:26 Inc.
Line 88.
Technically, close it out, we could probably clarify that a bit more.
**Jason Plumb (Splunk Inc.)** 06:33 Yeah… I think it makes sense, but, Yeah, make it a little clearer, maybe.
**Hanson Ho** 06:43 Yeah, things like Gradle and JVM. No, less so JVM, but, like, Gradle, it's… Those are gonna be bumped, sometimes without us wanting to, so…
**Jason Plumb (Splunk Inc.)** 06:56 But does that also then… if this also implies that a major version bump in Kotlin mandates a major version bump in the instrumentation, then we should… or the APIs, then we should also clarify that.
**Hanson Ho** 07:08 Yeah, Kotlin mostly are minor version bumps, although, you know, the difference is…
**Jason Plumb (Splunk Inc.)** 07:15 Eventually, one day.
**Hanson Ho** 07:17 Yes. Well, I feel Kotlin 3, is probably gonna… I mean, when it comes out, and if it's actually pretty breaking, we should probably hold off on that until major, but the fact that Kotlin only has two major versions.
makes me think that, they're gonna happen few and far between unless you change your policy. So, we can call that out explicitly, but, I mean, we've already talked about, Oh, well, I guess we can say specifically that we're talking about minor Kotlin version.
**Jason Plumb (Splunk Inc.)** 07:50 Yeah.
**Jamie Lynch (Palo Alto Networks)** 07:59 Anything more on that one?
**Hanson Ho** 08:04 Give it a review and a thumbs up, I'm gonna… Approve it, but others should do that, too.
**Jamie Lynch (Palo Alto Networks)** 08:12 Cool. So I thought we'd basically just do what we did last week, which is start going through some of the interfaces that we expose as part of the public API, and… Kind of review, whether we'd be happy.
keeping that interface everywhere to maybe SDK stable. So it doesn't mean that we can't… make changes, Up until the point where we actually declare stability. So… to start that off, I thought we could look at context key, which I think we spent a bit of time on.
last week, or Jason, you left some comments there.
So, currently, it looks like this, creating a context key, it's got the context key type, with a generic type of value associated with the key.
And here's an example of how you would set and retrieve values.
So… thoughts.
**Jason Plumb (Splunk Inc.)** 09:21 Yeah, I think my main thing was it wasn't really apparent where a user gets that create context key from, or how they might know to go find it, whereas in Java, it's just a static method, so it's, like, pretty easily accessible.
I don't have a specific prescriptive advice to give related to that, but I just wish that was a little… easier, a little clearer. Because it is literally something that users are… we expect users to be using this API quite a bit.
To throw stuff into context, yeah.
So…
**Jamie Lynch (Palo Alto Networks)** 09:56 Yeah, I think I'd… again, I've… this happened a long time ago now.
I think there's… two options I'm aware of in Kotlin. One is you could basically add a… Function on a companion object, so that would get… syntax similar to Java, where it's, like, context key… context key.create.
**Jason Plumb (Splunk Inc.)** 10:25 But then you're also… I mean, that also then couples the interface to an implementation of some kind, right?
And presumably, we have, like, one primary, like, default context here, something that's, like, the… the one that we end up creating, but that does couple them. Does Java also have that coupling, then?
I'm looking.
There's so many methods on the Java one, let's see.
**Hanson Ho** 11:06 I mean, is this something that we just have to document? I mean, if this is a discoverability issue, Can we… can we solve it in… in… In a… in a less code-centric way.
this won't be the first thing. I mean, there'll be other, kind of, you know, Functions like this.
**Jason Plumb (Splunk Inc.)** 11:30 It's a good question.
**Jamie Lynch (Palo Alto Networks)** 11:41 Yeah. I guess.
We either kind of, like, do a companion object like this, that's option one.
Option 2… We basically keep it as a top-level function with, like, createContext key, I guess… Another potential option.
Is we could group it around an object or something, so we'd effectively be namespacing it, which might… help discoverability, I'm not sure how it would look.
In terms of semantics.
**Hanson Ho** 12:18 Like, in terms of an extension function, or, or, or, like, literally putting it there?
**Jamie Lynch (Palo Alto Networks)** 12:24 So, like, we could just… Instead of an interface, like, we could do an object, or something like that, you could call, and then… That does tie you to a specific…
**Jason Plumb (Splunk Inc.)** 12:39 Yeah, I mean, I think I like the interface, but I don't have a great reason why, because, like, in Java, there's really only one implementation, and that's probably been true for 6 years. To answer the question previously, yes, Java does couple those, so the reference to the concrete implementation is right there on the interface, which allows the constructor to be protected, etc. The reason why I guess that's okay, like, from a… architecture perspective, API SDK separation problems, is because this context module is its own thing, and it blends API and SDK. They don't have that clear distinction.
**Jamie Lynch (Palo Alto Networks)** 13:21 Hmm.
**Jason Plumb (Splunk Inc.)** 13:22 Which, we might be in a different boat there.
with Kotlin.
**Jamie Lynch (Palo Alto Networks)** 13:28 Yeah. Yeah. So… For this specific type.
I don't think it's a problem.
Because it's just passed around, kind of, like, to hold values, but other…
**Jason Plumb (Splunk Inc.)** 13:42 Okay.
**Jamie Lynch (Palo Alto Networks)** 13:42 Other types.
Do have two separate implementations.
**Jason Plumb (Splunk Inc.)** 13:47 Cool. Well, just to verbally answer your question about how do I feel about the following, I think that having that companion object is good. I think that makes it really clear. I think that we need to add the name of the context key to the create method there in your example, but I think it's good otherwise.
**Jamie Lynch (Palo Alto Networks)** 14:04 Okay.
Cool.
**Hanson Ho** 14:11 So you invoke it by, say, contextkey.createContextKey?
**Jason Plumb (Splunk Inc.)** 14:15 You just say create, and then pass it the name.
**Hanson Ho** 14:19 Oh, okay, oh, right, parameter, okay, I see. Okay. Yeah. Yeah.
Cool.
**Jamie Lynch (Palo Alto Networks)** 14:25 And I think that's enough for me to go away and… Then we can discuss.
What the change looks like next week, and… Hopefully settle that one.
**Jason Plumb (Splunk Inc.)** 14:38 Cool.
And Carlos is being silent, so I guess he loves that as well.
**Carlos Alberto Cortez (Dash0)** 14:44 Yeah, so far, yes.
**Jason Plumb (Splunk Inc.)** 14:46 Okay.
Good.
**Carlos Alberto Cortez (Dash0)** 14:49 Jason, yeah.
**Jason Plumb (Splunk Inc.)** 14:51 Okay.
Cool.
**Jamie Lynch (Palo Alto Networks)** 14:55 Cool. So next thing to review was trace state.
So trace state is one of the fields on span context.
And basically represents… Arbitrary state that you can set, through a propagator.
So this is an example of how it would commonly look.
You get the TraceState property, you can… Mutate it with either put or remove.
You can retrieve keys, and you can also convert it into a map.
So… I think in terms of what… the spec says.
It's quite similar to basically just a map, like, you… Should be able to get add, update, and delete key-value pairs.
And it should also follow the trace context specification.
Does anyone have thoughts about how this looks?
**Jason Plumb (Splunk Inc.)** 16:06 Yeah, those puts, are those… does this allow for strongly typed non-string strings, or is it only string-string?
**Jamie Lynch (Palo Alto Networks)** 16:15 I believe it's just strings.
**Jason Plumb (Splunk Inc.)** 16:17 Spring string. Okay, yeah, that's what… I mean, that's what Java has. Okay. I think it looks good.
**Jamie Lynch (Palo Alto Networks)** 16:29 Hanson? Any thoughts?
**Hanson Ho** 16:31 No, it's… I mean, this is pretty straightforward, so yeah, it's fine.
It's choosing the verbs and stuff, and if that's what it's there, it puts is fine.
**Jason Plumb (Splunk Inc.)** 16:41 So, to be clear, though, in this example.
the remove… is returning a new instance… yeah, I think that's fine. You're storing it to a variable, yeah. It's good.
As long as we acknowledge that it's immutable.
Cool. Yeah, that's good.
**Jamie Lynch (Palo Alto Networks)** 17:09 Okay, cool. I guess we could spend a bit of time discussing trace flags.
So, again, this is a property that is on span context. Bring up the spec link.
So… Basically, it tells you whether the trace Was sampled, and whether there was… a random flag set, which I think denotes would denote something about how their ID was generated, and whether it was… like, a random, ID generator.
Yeah, so this is fairly straightforward. It's just got 2 billion properties, which are immutable, and you can check.
**Hanson Ho** 18:04 Works for me.
**Jason Plumb (Splunk Inc.)** 18:08 Seems pretty good to me.
**Jamie Lynch (Palo Alto Networks)** 18:11 Okay.
**Jason Plumb (Splunk Inc.)** 18:12 Oh, I think I had this comment in a different API, but what do we feel about having those thread safe on the interface? Is that important?
**Jamie Lynch (Palo Alto Networks)** 18:24 I guess it's useful… From a documentation perspective.
**Jason Plumb (Splunk Inc.)** 18:34 It's also enforcing a contract, then, for any implementers, right?
Which, I don't know, is there a use case for making a non-thread-safe trace flags for optimization down the road?
maybe…
**Hanson Ho** 18:52 I would be more restrictive and relax if we need a faster, non-safe… non-thread-safe way, would be my preference.
**Jason Plumb (Splunk Inc.)** 19:02 Yeah, sorry to jump in, Hanson. I guess… what I'm realizing is that when I see ThreadSafe, that seems like an implementation concern and not an interface concern.
Like, the fact that the language even allows you to do this is kind of interesting to me, but… I see the other side of the coin as well. Sorry to interrupt you, Hanson.
**Hanson Ho** 19:25 No, I think, some of the threat safety stuff is spec'd out in the API description, I believe, if I remember correctly. And, the only way for us to kind of, put that in is… have it in the API. I don't know, for a specific lease bank context, whether that's true or not, but I do remember reading certain places where Well, maybe it's explicitly saying this is not thread safe. I don't know if there's anything that calls out it is thread-safe.
**Jamie Lynch (Palo Alto Networks)** 19:54 Yeah, it does say spam context is immutable.
**Jason Plumb (Splunk Inc.)** 20:07 Yeah, interesting.
Yeah, I don't know, do we think it's idiomatic? Like, do other Kotlin APIs have this?
Because that is a first-class Kotlin annotation, right?
**Jamie Lynch (Palo Alto Networks)** 20:24 It's something we define.
So…
**Jason Plumb (Splunk Inc.)** 20:27 Oh, it's one of ours, okay.
Yeah.
**Jamie Lynch (Palo Alto Networks)** 20:31 Yeah, we just define it here as a kind of documentation.
**Jason Plumb (Splunk Inc.)** 20:34 Yeah.
**Jamie Lynch (Palo Alto Networks)** 20:35 Really, it doesn't…
**Jason Plumb (Splunk Inc.)** 20:36 Which is nice to have, I like this… I like having the sanitation here, but its use on an interface still… I don't know.
Makes me a little tingly for some reason.
**Carlos Alberto Cortez (Dash0)** 20:46 Well, also, a lot of these components are marked by a thread safe from the specification, so…
**Jason Plumb (Splunk Inc.)** 20:53 Yeah, I think that's what Hanson was saying, Carlos.
**Carlos Alberto Cortez (Dash0)** 20:56 Right, so… and that's kind of the… yeah, I don't know whether that's useful or not for users. I think it's good, but… I don't know whether that could be enough of a reason.
**Hanson Ho** 21:08 I think if we're trying to turn what the API specs stayed out in prose into code, then over-documentation is better, because if someone… if we'd leave it off, and someone says, hey, it's on the interface, so the implementation decides.
Then we can have, like, a weird optimization where we do have a non-thread safe, which would… in this case, violate the API contract as.
**Jason Plumb (Splunk Inc.)** 21:32 You know, bye.
**Hanson Ho** 21:32 the interface. I mean, there's a bit of a, you know, I don't know what you call it, this may not be a realistic scenario for this specific thing, but it, you know, I think in general, that's where my head is at.
**Jason Plumb (Splunk Inc.)** 21:45 Yeah, okay. Yeah, I don't want to belabor it too much, I just thought it was worth discussing.
**Hanson Ho** 21:50 No, I mean, I… I… it bumps against something for me, too, but, yeah.
**Jason Plumb (Splunk Inc.)** 21:57 And then, do we need it on all three? Do we need it on the interface itself and each of these fields?
**Jamie Lynch (Palo Alto Networks)** 22:04 Yeah, I kind of think if it's on the interface, that should be enough.
But I could see there might be a use case where you have Like, an object where some properties are fed safe and some aren't.
**Jason Plumb (Splunk Inc.)** 22:21 then you couldn't have that on the interface. It would have to be… only be on the individual fields, then. I… I would think.
**Jamie Lynch (Palo Alto Networks)** 22:29 Yeah, so… For instance, like, if… if constructing a map in trace state wasn't thread-safe, then I feel like you'd remove it from The interface, and then you'd have to annotate these three as being very safe.
**Jason Plumb (Splunk Inc.)** 22:48 That's crazy.
**Hanson Ho** 22:50 since this is our thing, can we… yeah, can we just have it in the description? If the interface is marked thread-safe, all… everything it exposes is, by definition, thread-safe, so that we don't have to do the repeat in… in most cases, when we do have, like, everything is thread safe, so…
**Jason Plumb (Splunk Inc.)** 23:06 I like that.
**Jamie Lynch (Palo Alto Networks)** 23:17 Okay, cool.
Okay, I assume we can go on to spend context.
So… Let's see what we got here.
So, this is kind of an example of span context and how it's used. So, yeah, we got, like, V… get the ability to get, like, a trace ID and span ID, both in strings and bytes array form.
We can also obtain trace date and trace flags, which we've covered. I think the… Other two flags that we've not touched on yet are isValid and isRemote, which are just implemented as pools.
Yeah, so… Yeah, trace ID is a string, trace ID bytes, byte array, same again for… the span ID.
And then, yeah, trace flags, trace state, and these is valid and is remote. Boolean flags.
**Hanson Ho** 24:36 Does the spec say anything about, like, for the IDs, like, the characters? Like, are they, like, uppercase, lower, you know, all that stuff?
**Jason Plumb (Splunk Inc.)** 24:43 Oh yeah, that all comes from the W3C spec.
**Hanson Ho** 24:46 Okay, so maybe, like, linking is a W3 spec, C-spec is enough, I don't have to spell it out in the comments to say, oh yeah.
pass in lowercase or whatever, it's… or mixed case, it's invalid. Say it has to adhere to the spec, that might be enough.
**Jason Plumb (Splunk Inc.)** 25:01 Yeah.
I guess one thing that's different here is that this API… At least in the example, there doesn't… cover creation?
which we talked about in a couple of the other APIs. I don't know if we need to.
**Jamie Lynch (Palo Alto Networks)** 25:20 from here.
**Jason Plumb (Splunk Inc.)** 25:21 paint.
**Jamie Lynch (Palo Alto Networks)** 25:23 So, creating a spam context.
**Jason Plumb (Splunk Inc.)** 25:25 Yeah.
**Jamie Lynch (Palo Alto Networks)** 25:27 Yeah, I have… Alto another issue, but if it's more helpful to kind of combine these, I can do that in future.
**Jason Plumb (Splunk Inc.)** 25:37 Yeah, it might be that same kind of, like, separation concern I raised with whatever that first one was.
**Jamie Lynch (Palo Alto Networks)** 25:42 Hmm.
**Jason Plumb (Splunk Inc.)** 25:42 But…
**Jamie Lynch (Palo Alto Networks)** 25:44 Yeah, so with this… Yeah, so there's basically a few APIs for getting the span context. So, to get the invalid span context, so that's just all zeros, you just call create invalid span context.
**Jason Plumb (Splunk Inc.)** 26:02 But we could have a companion object instead, and we do spanContext.invalid, right?
**Jamie Lynch (Palo Alto Networks)** 26:08 Yeah.
**Jason Plumb (Splunk Inc.)** 26:09 Yeah.
I think I'm leaning that way for consistency.
**Hanson Ho** 26:15 Yeah, wherever we end up putting the create span context, we'll put the invalid ones, I think, around there.
No, just makes sense.
**Jamie Lynch (Palo Alto Networks)** 26:23 Okay, so something like… SpangContext.
Invalid, or create invalid, something along those lines.
**Hanson Ho** 26:34 Yeah, just invalid, because if it's returning the same… the same object, then… Shouldn't really be created.
**Jason Plumb (Splunk Inc.)** 26:42 And let's do the same thing for create, though.
Yeah.
**Jamie Lynch (Palo Alto Networks)** 26:53 Coomb.
And Ben… In terms of the… kind of, like.
overloads and optional values you can specify, basically everything on… that's on span context in the spec, so trace ID, span ID, all the flags, and then there's this little DSL to set the initial trace state.
I mean.
**Jason Plumb (Splunk Inc.)** 27:22 Yeah, that reads really nicely, I like that.
I think, I do… I don't know that the Kotlin DSL stuff supports doing this, but I almost wish those puts you could represent as, like, an arrow syntax, where it's, like, key arrow value instead of having to call put.
But I don't… I don't know how to get there.
Or even colon syntax, you know, just something that's, like, less explicit, like, than put, but I think it reads really nicely.
**Hanson Ho** 27:52 There's, like, the… you can do map of, you can do…
**Jamie Lynch (Palo Alto Networks)** 27:54 Hmm.
**Hanson Ho** 27:55 listing.
arrows.
**Jason Plumb (Splunk Inc.)** 27:58 Yeah, and if it's all string string, that might not be too bad to implement.
**Hanson Ho** 28:05 So, what you have to specify outside the DSL is just the trace ID and span ID, like, that has to be… you have to find Right? Okay.
**Jamie Lynch (Palo Alto Networks)** 28:13 Yeah.
**Jason Plumb (Splunk Inc.)** 28:14 Yep.
**Jamie Lynch (Palo Alto Networks)** 28:16 Possibly.
**Hanson Ho** 28:17 Cool, and then everything else, I guess…
**Jamie Lynch (Palo Alto Networks)** 28:19 Sorry, yeah, you pass those as either strings or as a byte array.
**Hanson Ho** 28:26 And the other ones, we have defaults for them, so if you don't specify it, you'll get, like, an empty tray state. By default, not remote, and not sampled, and all that.
Okay. So what does… So this… is a second remote… is remote in that example taken, or is it basically discarded?
**Jamie Lynch (Palo Alto Networks)** 28:49 That's a good question.
**Jason Plumb (Splunk Inc.)** 28:53 There's gotta be some rule, like, last one wins or something.
**Hanson Ho** 28:56 Yeah.
Or, yeah.
As long as it's consistent, it doesn't… I don't see a use case where someone deliberately sets it twice, so, As long as we make it consistent.
**Jamie Lynch (Palo Alto Networks)** 29:20 I imagine it's less one wins, but I can talk about that.
**Hanson Ho** 29:26 Honestly, whatever's easiest for implementation. It doesn't… really matter?
Or if… or I… actually, there's no spec for the DSL API spec, so… We can make it up.
**Jamie Lynch (Palo Alto Networks)** 29:41 Okay, cool.
I can definitely go away with those comments. And then… But to the interface itself, I think.
There's a comment about linking to the WPC trace context spec.
Just a document.
perform map of the span and trace IDs.
Did anyone have… Anything else I wanted to discuss on this?
**Jason Plumb (Splunk Inc.)** 30:10 I have one more thing I want to add to this API, which is… A getter for the isSampled?
So that sampled flag lives on the trace flags, but it's such a common thing that I think exposing it on this API makes sense. It's gonna help people from having to do that, Demeter violation thing.
Where they're gonna call getTraceFlags, get is sampled, or is sampled. It'll just add it on the interface, that way it's, like, encapsulated.
**Hanson Ho** 30:46 Is there another interface in the trace flag? We might as well just put… there, as well as everything in Trace Flag we have an accessor for.
**Jason Plumb (Splunk Inc.)** 30:55 There really isn't. I mean, there's… no, there really isn't.
**Hanson Ho** 31:01 I guess it's random, but nobody really uses that, so yeah, that's fine. We can always add it later if we want the complete whatever.
**Carlos Alberto Cortez (Dash0)** 31:08 I think that that's a right call. We can add stuff later.
**Jason Plumb (Splunk Inc.)** 31:12 Yeah.
**Jamie Lynch (Palo Alto Networks)** 31:15 Yeah.
**Jason Plumb (Splunk Inc.)** 31:16 I just think the sample check is frequent enough to warrant it.
**Jamie Lynch (Palo Alto Networks)** 31:21 Cool. That feels reasonable to me.
**Jason Plumb (Splunk Inc.)** 31:24 Cool.
**Jamie Lynch (Palo Alto Networks)** 31:32 Okay, I think that was all I… Specific issues on.
we could have a look at the API stabilization milestone, because there might be a few more in there, or if anyone has anything else we want to discuss.
**Jason Plumb (Splunk Inc.)** 31:51 There are a ton of needs author feedback PR as well.
**Jamie Lynch (Palo Alto Networks)** 31:57 Oh, yeah.
**Jason Plumb (Splunk Inc.)** 32:00 I was not expecting that. Okay, if you… whoever set up that automation around that, I don't remember, it was probably one of you and not me, but if it's based on the Android one, which would not be surprising to me, I'm not convinced it's working correctly.
So just be aware of that, Like, stuff that has been marked needs author feedback and becomes stale. I think there are some cases where it doesn't get auto-closed.
So if you find examples of that, let's try digging in deeper.
**Hanson Ho** 32:37 So, are we safe…
**Jason Plumb (Splunk Inc.)** 32:38 Sorry, I've just been… I've been clocking that in Android, and I don't know that I have it fixed yet.
But it's on my radar.
Some 4 days, yeah, that's nothing yet.
**Jamie Lynch (Palo Alto Networks)** 32:49 And,
**Hanson Ho** 32:50 Oh, okay.
**Jamie Lynch (Palo Alto Networks)** 32:50 10 days.
**Hanson Ho** 32:52 It's overeager, I guess.
We probably want to have it the other way.
**Jason Plumb (Splunk Inc.)** 32:59 I mean, I think in Android, there's stuff out there that… should have been closed that hasn't, and I forget the reasons why.
**Hanson Ho** 33:06 I thought it was, like, 21 days or 14 days or something like that, but, like…
**Jason Plumb (Splunk Inc.)** 33:10 I think it's at least 21. It might be, like, 21 until it gets more stale, and you get, like, another week or two. It's pretty generous, but… Anyway, this is… this is good, because there's so many examples here in… in Kotlin, we can… we can see. So was this, a lot of, like.
Shotgun AI work? Is that what happened?
**Jamie Lynch (Palo Alto Networks)** 33:34 So I think some of these are kind of, like, Shotgun AI work.
Some of them genuinely are just waiting on A couple of edits, like, definitely the more recent ones, but just waiting for a couple of tweaks.
Quite a few of them are just waiting for a CLA to be signed.
I'm… kind of… Thinking it might be good to… Reduce the timeout on those ones.
Because quite often, they just don't get signed.
**Jason Plumb (Splunk Inc.)** 34:11 I mean, so, ideally… Those could also be marked stale. Oh, but it is needs author feedback, so it will be marked stale, but yeah.
**Jamie Lynch (Palo Alto Networks)** 34:19 AIC.
**Jason Plumb (Splunk Inc.)** 34:20 your point.
Yeah, interesting.
Yeah, the first one I looked at that has… needs CLA, they haven't responded at all. It's been a week.
**Jamie Lynch (Palo Alto Networks)** 34:51 Hmm.
**Jason Plumb (Splunk Inc.)** 34:52 Holidays in the US, whatever, but, like, the person… has only… it seems like they may have only had a GitHub account for a few weeks, and… they've really only contributed for, like, less than one week to any projects, at least publicly. And in that one week, they had 475 contributions. So, I think that tells you something. And they mentioned the word AI in their bio.
So Yeah.
**Hanson Ho** 35:19 Heuristics, like, new account, number.
**Jason Plumb (Splunk Inc.)** 35:23 Gotcha.
**Hanson Ho** 35:24 a day, that… That tells a lot.
**Jason Plumb (Splunk Inc.)** 35:27 Yeah, for real.
**Hanson Ho** 35:30 It's so easy to… yeah, anyway.
**Jason Plumb (Splunk Inc.)** 35:34 And possibly an AI picture, I'm not sure.
**Hanson Ho** 35:40 At least it's not a stupid monkey.
**Jason Plumb (Splunk Inc.)** 35:42 Oh, they have a, they have a, goddamn those monkeys.
They have a vanity site, at least, So maybe that's… I don't know, it's hard to say.
Maybe it's just an ambitious college kid.
**Hanson Ho** 35:58 That's cool, but…
**Jason Plumb (Splunk Inc.)** 36:00 Yeah.
**Hanson Ho** 36:00 We should filter, or evaluate those as appropriately.
**Jason Plumb (Splunk Inc.)** 36:06 Exactly.
**Jamie Lynch (Palo Alto Networks)** 36:09 So… I guess, as an action, I'm pretty happy to… maybe reduce the timeout for ones that don't have a CLA signed?
Maybe, like, Something like a week.
**Hanson Ho** 36:25 Yeah.
**Jamie Lynch (Palo Alto Networks)** 36:25 Mmm… And… I guess we will see in a couple of weeks whether that stale label is actually closing VRs.
Do folks feel like… Like, the current… like, timeouts were okay on that one as well, because I think it's 14 days for the stale label, and then another 14 days.
**Hanson Ho** 36:51 Yeah, if my PR got closed after 14 days of someone saying, hey, what up, and I don't respond, that's on me.
**Jason Plumb (Splunk Inc.)** 37:00 Yeah, I'm okay with it, and even if it gets closed, you can… if you come back and you're like, dang, they closed it, you just reopen it.
**Hanson Ho** 37:06 Yeah.
It's a feature or bug that GitHub keeps track of everything. Nothing really closes, or nothing really disappears.
Well, I mean, without major, major work.
So…
**Jamie Lynch (Palo Alto Networks)** 37:20 Cool.
**Jason Plumb (Splunk Inc.)** 37:21 You saw that stuff where you can, delete a repo, right, and the commit hashes are still resolvable?
That's awesome.
**Hanson Ho** 37:27 Oh, I know.
**Jason Plumb (Splunk Inc.)** 37:29 It was a huge security problem. Like, I think it still exists.
Yeah, you can straight up delete a repo, and if you can guess the hash, or you know the hash, you can still see commits.
**Hanson Ho** 37:41 Alright, good times.
**Jason Plumb (Splunk Inc.)** 37:43 It's the best.
**Jamie Lynch (Palo Alto Networks)** 37:48 Cool. Anything else to discuss?
**Hanson Ho** 37:53 Looks great.
**Jamie Lynch (Palo Alto Networks)** 37:55 Awesome.
Okay, we can, call it Bevan.
Thanks, everyone.
**Jason Plumb (Splunk Inc.)** 38:01 Right.
**Carlos Alberto Cortez (Dash0)** 38:02 your bikes?
**Jason Plumb (Splunk Inc.)** 38:03 Bye.
**Ilia Liferov** 38:04 And goodbye.
