SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-11-30
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 00:55 Hey, folks!
**Max Ind (Google LLC)** 01:01 Hello.
**Aaron Abbott (Google LLC)** 01:03 They're gone.
**Trask Stalnaker (Microsoft Corporation)** 01:07 We'll get started in a minute.
Almost December 1st.
Hey, nice to see a couple of new folks.
**Kalaivani Patel (Google LLC)** 02:11 Hi, this is my first time here. I just recently started working on OpenTelemetry, and this 6 seemed something I'm interested in, and I would love to actively contribute. So, I'm glad to learn anything from everyone here. So, let me know how I can be of help and contribute.
**Trask Stalnaker (Microsoft Corporation)** 02:38 Great! Welcome!
**Kalaivani Patel (Google LLC)** 02:40 Thank you.
**Trask Stalnaker (Microsoft Corporation)** 02:46 Let's see… anybody want to claim these two… Items on our agenda…
**Aaron Abbott (Google LLC)** 03:08 I wonder if these were intended for tomorrow.
**Trask Stalnaker (Microsoft Corporation)** 03:14 Oh… Yeah… Probably… Alright, let's… We actually have… Still another meeting before tomorrow.
with the APAC meeting this evening.
So, we don't have anything on the agenda… But certainly… there are things that we could… I did not prepare…
**Liudmila Molkova** 04:09 Sorry, I didn't prepare either.
But we definitely should talk about the PRs.
**Trask Stalnaker (Microsoft Corporation)** 04:18 We've got Felix here. Hey, Felix. Shall we talk about the… Hey, welcome back.
Should we talk about the result value?
**Liudmila Molkova** 04:37 Yeah.
So…
**Felix Becker (Anthropic)** 04:41 Yeah, so my understanding was off the… 3 alternatives.
You guys prefer, having that one object with different properties.
So… We can go with that one, I can make sure all the comments on that PR are addressed, and then… We can merge it.
**Liudmila Molkova** 05:07 Awesome, yeah, let's do this. I, I sent the draft PR… But we can… we can ignore it.
That took over yours, because, yeah, I wasn't sure if you want to follow up. And if you want to follow up, go ahead.
**Felix Becker (Anthropic)** 05:25 Okay.
Yeah, no, I was just… I was sick for a week, and I was on vacation, but I'm back now.
**Liudmila Molkova** 05:35 Well, I've been optimistic, thinking that after IPO, you just retire it, and.
**Felix Becker (Anthropic)** 05:41 I still have two years to last, so I'm not going anywhere anytime soon.
But yeah, were there any big items that still needed discussion on that PR?
**Liudmila Molkova** 06:06 I don't think so. There were a couple of spin-offs that… Maybe we should also discuss. The one is what to do with… is error, like, or error indication.
I have a PR out for this, but essentially what I'm saying there is apture… this in the result.
So, we don't exclude it, we just keep it as it was.
**Felix Becker (Anthropic)** 06:41 Hmm.
**Liudmila Molkova** 06:45 And it's… it's, like, orthogonal to the change you're proposing. And the other one is what to do with unknown parts.
Because, what… Was my confusion around one attribute with parts and value.
Is… we're saying that this attribute captures the whole result.
But if we are dropping some of the parts.
Then, should we put them in value, or how do we capture them?
And where.
**Felix Becker (Anthropic)** 07:24 What do you mean with the dropping on other parts?
**Liudmila Molkova** 07:28 Yeah, great point. So, what we have today in Semantic Conventions is that we say to prefix unknown parts with provider name, and I kind of missed it. I didn't… I didn't think it's this way.
And I have another PR, let me quickly… Dig up… the number… 7… 6, 9… Yeah.
So, the problem with the approach that we record them under provider name is that it It's still unstable, and the structure is unpredictable, and that if you want to declare your specific anthropic diet, whatever, the unknown part.
Would not be differentiated in any way from the Known, documented, but provider-specific part.
So how we capture this object is language-specific, right? It's just an object, and it can change. So, I think we need to update how we capture it, and the proposal here is what we talked about last week, is that for the Unknown parts, undocumented. They're not provider-specific, they are undocumented, we don't know how to capture them.
We, record them as a special, type.
other.
And we document the… we put the original type, Whatever it was, and then they can have whatever content.
the stable instrumentations don't record the content by default. Like, not by default. Even when the content is enabled, stable instrumentations don't record unknown content. They record the fact that the part was present.
but not the content of the port. You can enable, let's say, experimental features.
All of them are experimental today, but one day we will have stable instrumentations.
And users can enable experimental parts, and that would turn the content for this part's on, and still through the type other, you kinda see that it's obviously undocumented.
Or…
**Felix Becker (Anthropic)** 10:13 So…
**Liudmila Molkova** 10:13 and…
**Felix Becker (Anthropic)** 10:14 You want… is this a reversal off the… PR, we landed to have that, like, vendor prefixing for unknown parts.
**Liudmila Molkova** 10:25 Yes.
It's not the reverse, though. It's the… Further clarification of what to do with Thanks for.
**Felix Becker (Anthropic)** 10:35 But so currently, currently that PR made it so that those are supposed to be reported as type anthropic.search result, right? And this would instead say they should be reported as typeOther.
Right?
**Liudmila Molkova** 10:49 And type, yes, and type original search result, or whatever.
**Felix Becker (Anthropic)** 10:53 Okay.
And what is… what is the problem you're trying to solve with that?
With that stuff.
**Liudmila Molkova** 11:01 Stability guarantees.
Stability Guarantee, so if I queried something.
And it taught… it was anthropic.searchesult.
First, I expect it to be to have the same content across different languages.
Second, I expect it to be documented somewhere.
What is the structure?
And third, I expect it not to change if I update my, Anthropic SDK.
Or Instrumentation.
**Trask Stalnaker (Microsoft Corporation)** 11:37 As far as being the same across languages.
wouldn't it still be the same across languages? Because it's just… all the languages would be prefixing I'm… known things with the provider dot.
**Liudmila Molkova** 11:55 So the languages would take the… The type, that is, let's say, search result, response part?
And they would take it as a language-specific object, and walk the tree, and convert this object to any value. There is nothing in the world that would guarantee it to be the same.
It's probably, in practice, it would be.
**Trask Stalnaker (Microsoft Corporation)** 12:26 what would be… You mean they might have different serial or deserialization?
mechanisms…
**Liudmila Molkova** 12:35 Object shape might be different, right?
**Felix Becker (Anthropic)** 12:39 How does that… By changing it to type other. Isn't, like, how does that introduce any additional, like, change that invariant?
**Liudmila Molkova** 12:50 It's the special documented thing that says, don't rely on my structure.
I… we don't know what the structure is.
**Felix Becker (Anthropic)** 12:57 And is that not the same as when we say, don't rely on the structure of anything that's vendor.
**Liudmila Molkova** 13:06 Why wouldn't you? Like, what… it's a legit story that we would have something Anthropic-specific documented and stable under anthropic.blah.
**Felix Becker (Anthropic)** 13:19 I mean… I would think of anything that's vendor-specific, like, with a vendor prefix, to just be… Well, you know, vendor… specific, and so, you know, we would document in the Anthropic docs what the shape is of Anthropic.search result, and we would give a stability guarantee on Anthropic.search, right? We don't just willy-nilly make breaking changes to that.
but it wouldn't be part of… the, like, core… GenAI spec, right? Because it's vendor-specific, and so by using the anthropic instrumentation, you're kind of… you're opting into getting also these additional Parts that are vendor-specific and are under a different… A versioning and Stability guarantee and, like, documentation.
**Liudmila Molkova** 14:13 Perfect, so they don't need to be documented in core, wherever they are documented.
They should use then type untropic.something, and then it becomes documented.
And you don't need to change anything compared to today's state. But, like, as a generic instrumentation, let's say, I don't know, it's a link chain, and it takes parts from the whole world.
Of different, underlying inference libraries, and if we don't recognize this part in the instrumentation, we have a choice to drop it on the floor.
Or capture ex… it's somehow in a way that's expressive, that, okay, it's unrecognized, we don't know what it is.
**Felix Becker (Anthropic)** 15:01 So this is basically getting rid of unknown part, because before, like, the… the original state was that unknown par just allowed anything, and then We kind of narrowed it down to say, well, actually, you should at least Put, like, make… put a prefix in the type.
And then now… We're saying, no more unknown part, just type other, and then inside of type other, there's unknown.
Data, like, what was the unknown part before?
So that…
**Liudmila Molkova** 15:37 Kinda, yes. So, the generic part is still there, and it's, like, the extensibility mechanism. It allows us to add new known parts in the future. We are never going to emit it.
But, consumers should expect to receive it. This is another implementation of the generic part, which is the unknown part.
So we would emit it.
But it is funky, by design.
**Felix Becker (Anthropic)** 16:10 I think in that case, I would just… I wouldn't have unknown part, I would just put in the documentation that Consumers need to expect that this is basically an open union, and there may be more union members added in the future.
Which is generally, like, I think… in most… like, REST, JSON APIs… The contract is kind of that… that discriminated unions can be expanded, and that is considered a non-breaking change. The same way that fields can be added to an object, and that is considered a non-breaking change.
**Liudmila Molkova** 16:48 Yeah, but here, the thing I'm trying to solve is that for a given type.
The structure should be expected.
Right? And if… The type is something that's not underscore other.
Then, you should expect it to be consistent across languages, and From a stable instrumentation have some stability guarantees.
The thing was underscore other, is… Something known to not to be relied on.
**Trask Stalnaker (Microsoft Corporation)** 17:27 I've got two questions. One… Related to this right here, what you were saying, the… I mean, with the type other… And you have the type original, we would not capture the value then?
**Liudmila Molkova** 17:45 Unless users opt in into experimental features.
**Trask Stalnaker (Microsoft Corporation)** 17:51 Okay.
My other question was, Back to this prefix, what if we… didn't document… I know, like, we have traditionally had vendor-specific things, and we do have vendor-specific attributes and things like that in GenAI.
The… would it, work if… For the parts, we said there's no… sort of… there's no vendor-specific… we don't define any vendor-specific things.
In Semantic… any vendor-specific parts in Semantic Conventions.
And… Therefore, we're just… these are… Almost like, parameterized, attribute keys, or parameterized part… Where this is just the name of whatever comes back.
And we just… Say that everything… That is, then we're just relaying what's provided by the vendor outside of these core things that we defined.
**Liudmila Molkova** 19:16 But you're saying that in open telemetry Instrumentation, we would Let's say, put the prefix.
And then record whatever the conversion we have from the language-specific object into this into any value.
And we would say that we don't provide any stability guarantees around the schema.
It can be anything.
And then we don't host these conventions, but then Entropic, Felix comes, and they document entropic.search result.
And, all of a sudden, Anthropic search result is well known and well documented, but then Anthropic, full bar, legacy, chat completion, whatever.
appears in the same format. Anthropic didn't document it yet.
Where OpenAI didn't document their specific thing, but they, for the end user, they look pretty much the same.
**Trask Stalnaker (Microsoft Corporation)** 20:23 Yeah, and we wouldn't, We would just be, in essence, just… we're just capturing the data. Our contract would be capturing the data As opposed to anything more specific about that. And then, yeah, the providers… can or can't… Can decide to or not provide stability guarantees.
But those would be sort of decoupled from any… Semantic Convention… version, guarantees, like… Yeah.
Even if… even if… oh, go ahead.
**Felix Becker (Anthropic)** 21:06 No, I've finished your thought.
**Trask Stalnaker (Microsoft Corporation)** 21:08 I was just thinking, like, even if Anthropic does document There are things, The… there are vendor-specific things externally.
is still not… like, they… they could still decide to do a breaking change with, like, a platform change on their side, or… I mean, they have to be able to evolve as well.
One year, five years from now, but that wouldn't necessarily… We couldn't really tie that to semantic convention versioning anyways.
If it's defined externally.
**Liudmila Molkova** 21:49 Yeah, that's fair.
**Felix Becker (Anthropic)** 21:53 I, I think… I would just dislike if the standard had, like, a, you know, strong sentence in there that, like, oh, anything and other must not be relied upon because you know, if we emit anthropic.search result, and we know that is vendor-specific, but it is documented, and, you know, we take backwards compatibility seriously, then I don't see a reason why, like.
a, you know, an ingestion platform, right? Like, wouldn't want to maybe add support for rendering that in the UI. And… If…
**Liudmila Molkova** 22:28 th-this…
**Felix Becker (Anthropic)** 22:29 Don't have special support, then it kind of just falls back into the case of… Well, it's an open union, so you're supposed to always be handling That there might be an object with a discriminator you didn't expect, and then you can choose to just ignore it.
But… I guess I don't quite see what problem it solves to nest it under other.
**Liudmila Molkova** 22:51 But you don't need to nest anything documented under other. So, if it's documented, you can put it as a top-level type, no problem at all. Only the question, if your instrumentation doesn't understand a specific part, it doesn't support it yet.
What… I hear… is that… The alternative is that We say that up in telemetry Instrumentations, Would express that Unknown parts as whatever provider prefixed?
It would probably be prefixed with the… Instrumentation name, for example, link chain view of an entropic part, an entropic view of entropic part are different, so it would be Lang Chain Python fu, or whatever, I don't know.
And that, the contract would document that anything prefixed with Provider name?
S… Semantic Conventions don't provide stability guarantees for, or language consistency for
**Felix Becker (Anthropic)** 24:18 How does… how would the semantic conventions provide a stability guarantee?
For a vendor-specific attribute that's emitted by You know, a vendor-provided instrumentation? Because that's not within the scope of the standard.
**Liudmila Molkova** 24:35 So, we have instrumentations, right? They do something.
**Felix Becker (Anthropic)** 24:39 So you're saying it only applies to the… Kind of official instrumentation.
**Liudmila Molkova** 24:46 Yeah, it's the guidance to instrumentations, right?
It… the native instrumentation has more freedom.
And you can document, your things for yourself, but when Langchain instruments, you were open telemetry instruments, you, and we keep doing this for some reasons, maybe eventually we will stop.
But we'll still have instrumentations for some time, and we need to do something with the parts we don't understand that are not part of semantic conventions.
**Felix Becker (Anthropic)** 25:22 Yeah.
Because I think there was also the open question of, like, should the Semantic Conventions repo even have, like, continue to have instrumentation for the Anthropic SDK, for example, since the Anthropic SDK now already has first-party support?
for GenAI, and so I kind of saw this, like, prefixing way as a bit of, like, a… Federated way of, like, Saying… there is things that are in the standard, those are the non-prefixed things, and those are well-defined in the standard. And anything that's vendor prefixed, you know, is kind of controlled by the vendor, and it may be in a different repo. And it may be documented, but, like, it's not within the scope of the standard.
I feel like what you're getting at here is… like… they're… Are vendor-specific things that are still within the scope of the standard?
So then…
**Liudmila Molkova** 26:24 Yes.
**Felix Becker (Anthropic)** 26:24 just everything that are not within the scope of the standard, and I feel like it's getting… that's getting a little…
**Liudmila Molkova** 26:28 It's not a standard… it's not the standard for the… Per the Semantic Conventions terms. It's Stability guarantees for Instrumentation.
So what I want is that if you have stable instrumentation, and you update the minor version of it, or you update your, the model client or library that it uses, that you… your telemetry doesn't change, or at least it's explicit what to change and whatnot.
The anthropic.search result, by its own doesn't say if it's a stable and documented thing, or it's unstable and random thing that would change.
So, I… I'm trying to find a way To either make this difference obvious.
Or, just document that we do not provide any stability guarantees except this, handful of types that we have documented explicitly.
**Felix Becker (Anthropic)** 27:30 Yeah, so my understanding was that just, like, by having that vendor prefix, you know, it is… Obvious that the stability guarantee lies with the vendor.
And so… You know, this is just a verbatim… what the API returns, and our API doesn't just make breaking changes.
if, you know, obviously there is… there's a possibility of, like, well, maybe one day we do want to make a breaking change to that, and then there would be a mechanism for API versioning, and then maybe we'd have to do… anthropic.searchresult underscore V2, or something like that, right? But, That is… that is basically responsibility of the vendor.
as in.
**Liudmila Molkova** 28:16 dictated by…
**Felix Becker (Anthropic)** 28:17 or prefix.
There's all… like, every… every attribute inside of, like, GenAI is prefixed with, like, GenAI dot, right? And I think that's a very clear, kind of, mechanism of, like, okay, these things are… they have stability guarantees, they're in the GenAI standard, versus anything that's vendor. is, you know, provided by the vendor, and the stability guarantee…
**Liudmila Molkova** 28:43 That's not the case, actually.
**Trask Stalnaker (Microsoft Corporation)** 28:45 Yeah.
**Aaron Abbott (Google LLC)** 28:46 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 28:49 We do have, things that are vendor-specific in here, like, we have some OpenAI attributes, AWS. It's pretty common in the general Semantic conventions, for example, with databases and pretty much messaging systems, all of those.
We have, sort of vendor… more detailed vendor-specific things for things that we can only capture for those vendors.
**Felix Becker (Anthropic)** 29:19 So you want a mechanism to distinguish Vendor-specific things that are in the standard.
From vendor-specific things that… Or, like, instrumentation-specific things. They're just, like, some… Some vendor of an instrumentation decided to emit on top of the standard.
**Liudmila Molkova** 29:42 Yeah, and the vendor of Instrumentation is OpenTelemetry itself, so we need a guidance for instrumentations.
**Felix Becker (Anthropic)** 29:49 Okay.
**Liudmila Molkova** 29:50 That's…
**Felix Becker (Anthropic)** 29:50 I feel like there's maybe a problem, not just with, like, parts, but also with attributes, because I was under the impression, you know, that me maintaining, you know, our supported anthropic Anything that I can emit under Anthropic dot is fair game.
But it seems that, like, actually… the GenAI standard may also define anthropic dot attributes, and so there is the potential for conflict between the.
**Liudmila Molkova** 30:19 Yeah, so the way this conflict is solved is that you don't just emit attributes, you actually document your conventions in a hotel way.
Taking dependency, let's say, on GenAI, you publish the schema, and you include the schema URL of your schema, Tropic schema.
So that…
**Felix Becker (Anthropic)** 30:40 Which we do, right? Like, this is all on docs.anthropic.com.
**Liudmila Molkova** 30:45 wait, it's the schema URL where things are actually defined. So, like, the entropic search result part would be defined there in some way, or entropic.something attribute would be defined there in a formal way. And then, by having this under schema URL reported inside telemetry.
You can, even if there is a conflict, you know what to, validate or, like, understand these attributes under which scope. So, this is not, quite concerning. So, as long as you document your stuff and publish schema URL, there is no, like, the collisions are resolvable.
For open telemetry, we still need to figure out something, and I think this is one of the proposals. The other proposal, as I hear from Trask, I think, is to just Document the lack of stability guarantees for anything not explicitly documented.
And two… Yeah.
**Aaron Abbott (Google LLC)** 31:48 Yeah, can I just…
**Felix Becker (Anthropic)** 31:50 what explicitly documented means, right? Like, is it in this repo? Is it…
**Liudmila Molkova** 31:55 In this repo, yes.
**Felix Becker (Anthropic)** 31:56 The internet is in a certain format.
Okay, just in this repo.
**Trask Stalnaker (Microsoft Corporation)** 32:03 Well, the… the…
**Felix Becker (Anthropic)** 32:04 and…
**Trask Stalnaker (Microsoft Corporation)** 32:06 The statistics clarify the… whether something is conforming with the schema from this repo, Is whether it… Follows all of those things.
So… we wouldn't… As Ludmila says, like, you can have vendor-specific schemas which define more pieces.
Sorry, go ahead, Aaron.
**Aaron Abbott (Google LLC)** 32:43 Are we over time? Do we want to stick around, or…
**Liudmila Molkova** 32:48 I can't stay on here.
**Trask Stalnaker (Microsoft Corporation)** 32:49 Try to…
**Felix Becker (Anthropic)** 32:50 Not a second.
**Aaron Abbott (Google LLC)** 32:52 Okay, yeah, I was gonna ask, like, generally, does… for this world with federated hotel, Semantic Conventions, like, it sounds like the issue is… if somebody wants to federate, how can they keep their schema compatible with OTEL, such that they never conflict?
And that was kind of the goal with the prefixing, but I can see that it doesn't really solve the problem.
Because people.
**Liudmila Molkova** 33:12 It's a different problem.
**Aaron Abbott (Google LLC)** 33:15 I think that's what Felix is trying to raise, though, like, if they define them, and then we override them, like, there's no keyspace that's allowed for people with federated schemas so that they can keep their schema compatible.
**Felix Becker (Anthropic)** 33:28 Exactly, yeah.
I thought this was the lobby space, but I guess it's not, so…
**Liudmila Molkova** 33:36 Wait, I'm still… I don't get it. This does not change the status quo for documented parts. If you document on topic.search result, you're afraid.
**Felix Becker (Anthropic)** 33:45 Sorry, when you say document, you mean in this repo, or…
**Liudmila Molkova** 33:48 Or anywhere in the world, like, the way it's defined here, it's just documented somehow.
This is the practice we haven't…
**Felix Becker (Anthropic)** 33:58 If that's the case, you know, we're never going to have a type audit, because we always document everything.
**Liudmila Molkova** 34:02 Exactly, you wouldn't ever. It's for the instrumentations that receive the parts that they don't know about.
**Felix Becker (Anthropic)** 34:12 So, the instrumentation… Whether the instrumentation knows about something or not is different from whether it's, like, documented, right?
Because,
**Liudmila Molkova** 34:23 Instrumentation can say, I'm going.
**Felix Becker (Anthropic)** 34:25 You may not be in sync.
**Liudmila Molkova** 34:27 that the instrumentation can say, okay, I'm going to document it. And from now on, I'm going to preserve this structure.
And this is enough for them to put this in whatever type they want. Well, there's a separate question of how documented we've been doing this in Semantic Conventions for a while. We are saying that Instrumentation should report the least of errors they, required on SPANs, right? How they document it.
For now, at least, it's not specified. But essentially, okay, I care about it, I know about it, I'm going to, Emil certain thing.
Versus, I don't know what it is. I just need a place to dump the stuff I don't understand into.
**Trask Stalnaker (Microsoft Corporation)** 35:18 And there was… I think there was kind of two different discussions going on here that might have been getting confused. One is the… this is very specific to these parts inside of the JSON schema. There's also, I think, an interesting conversation, Felix, we should have about the top-level attributes.
Because we do generally want, vendors to own those top-level attribute namespace.
And that's sort of where the federated Semantic Conventions, are… driving towards, and we just oftentimes don't have people who want to own that, and so we end up, like, documenting Kafka or RabbitMQ or things like that in the Semantic Conventions.
**Felix Becker (Anthropic)** 36:04 Got it.
**Trask Stalnaker (Microsoft Corporation)** 36:04 In your case, you know, we would love to… give you that namespace, like, officially, and we're kind of working on what that even means as far as, but yeah, we should follow up on that discussion kind of separately. I think this is a little bit more nuanced, these parts.
**Felix Becker (Anthropic)** 36:23 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 36:23 But…
**Felix Becker (Anthropic)** 36:24 Okay.
**Trask Stalnaker (Microsoft Corporation)** 36:24 you know, yeah.
**Felix Becker (Anthropic)** 36:25 I can… to jump off, but I can read this async. I think I get what you want now, and I… it does make sense for me, like, basically you want, like, kind of this… Dumping ground for truly, like, unknown… things. I think my understanding before, this is how our instrumentation works, is, like, anything that's unknown would just not be omitted, it's just ignored. And so, like, the… that case just didn't really exist in my head, but I can see that some instrumentations may be, like.
We do want to surface that data, we just don't know in what, you know, shape, because it's completely unrecognized, so… I can see that.
Cool.
**Trask Stalnaker (Microsoft Corporation)** 37:11 Cool, and I am still, Ludmila, kind of interested, I mean, in the… like, what would it mean to… because to me, it feels like values, like, I think of, like.
I don't know, like, HTTP headers, or I don't know, something that we're parameter… Query parameters, some kind of value that we're capturing… we're just capturing the value as it was sent.
not… But I under… I understand with parts, we're We are doing more than just capturing the value.
And so that's kind of where it gets a little… Tricky, and maybe what, I… I guess the… ultimately, how… Are these… we're losing a lot of data by not capturing them.
I don't know how useful That data is. If we have everybody just kind of turn… wanting to turn those on anyways.
I guess I don't have a good feeling for that.
**Liudmila Molkova** 38:24 Okay.
The… this is a separate, right, so… This is the SART proposal.
The first time is this.
**Trask Stalnaker (Microsoft Corporation)** 38:36 Indeed.
**Liudmila Molkova** 38:36 this. Oh.
**Trask Stalnaker (Microsoft Corporation)** 38:38 Go ahead.
**Liudmila Molkova** 38:39 So… so… We are… normalizing, and… this is the choice we made, and there are reasons for it. Because even for something like text part, there are 25 different ways how different libraries are represented in their objects, right?
so we're normalizing some parts.
we stop at some point, right? We say, okay, we don't normalize Everything.
And this is the long tail. We can capture it by default.
Things we don't normalize, or we can drop them by default. This is one choice.
We… if we say they are captured under type underscore other by default, I'm totally fine with it.
The question is, do we differentiate the parts we normalized?
From the parts that are just whatever.
And to me, this type underscore other is the differentiator.
**Trask Stalnaker (Microsoft Corporation)** 39:53 Okay, type other, type original. Okay, and so this is essentially… because this type would have been search result, or anthropic search result.
And so we're just seeing other… capture that… And… Then, maybe or maybe not capture the value.
**Liudmila Molkova** 40:17 Yeah.
And, like, this is implements don't record.
When you're stable, But…
**Trask Stalnaker (Microsoft Corporation)** 40:26 lower.
content.
**Liudmila Molkova** 40:30 so… This was Aaron's proposal to maybe not record them by default, if I remember correctly. Aaron, sorry if I missed it.
I am personally comfortable recording them by default. If there is some heuristic that tells this is an unknown thing, we don't know what's on there.
Don't rely on this, you can use it.
But don't rely on that structure.
**Trask Stalnaker (Microsoft Corporation)** 40:58 And that's sort of essentially what type other is saying.
**Liudmila Molkova** 41:02 Yes.
**Aaron Abbott (Google LLC)** 41:07 Yeah, I think I like this.
**Trask Stalnaker (Microsoft Corporation)** 41:11 And this would be, search result or anthropic.search result.
I assume just… here.
**Liudmila Molkova** 41:20 I think it's just search result, yeah.
And we can, I don't know, put the fully qualified Object type there.
**Trask Stalnaker (Microsoft Corporation)** 41:36 I like it.
I think, yeah, that makes sense to me. Either way, I mean, I guess the question is, as far as recording that by default or not.
how… Do we want… to, Recording it by default takes some of the pressure off of normalizing things, but maybe we want some of that pressure to normalize things and define things.
That we haven't yet.
**Liudmila Molkova** 42:07 Yeah, I think we need some pressure, but, This is the motivation to have them documented, so if we can compare the documentation.
And maybe the pressure would come from different language implementations, or from, let's say, link chain doing the entropic.
instrumentation. So, I… I want them documented, I would love to have them documented wherever, I don't know if the pressure will exist.
**Trask Stalnaker (Microsoft Corporation)** 42:56 Alright.
Thank you for bearing with us as we caught up.
To speed on that one.
**Liudmila Molkova** 43:05 Thank you.
Sorry for taking all the time.
**Trask Stalnaker (Microsoft Corporation)** 43:11 No, that was a good… What was a good discussion.
And… alright, cool. Well, thank you all.
And… See you soon.
**Liudmila Molkova** 43:25 Yeah, thanks.
**Aaron Abbott (Google LLC)** 43:26 Pleasure.
