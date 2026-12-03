SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-02
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Aaron Abbott (Google LLC)** 00:42 8.
**Trask Stalnaker (Microsoft Corporation)** 00:48 Hello!
**Liudmila Molkova** 01:00 Let's see… what do we have… Oops.
Okay, so I have, if nobody else joins, I have a bunch of PRs, so I want to… Talk through, but maybe we should… Take a quick look as to what we have in general.
So… These are the stabilization Pures.
That are waiting on reviewers.
Okay, so a bunch of damage are mine.
So I think there are a few interesting ones to discuss.
Not sure… Great, I didn't check this one yet.
So, not all of them are… interesting discussion, but this one I think we should talk about.
So… the… Now versus… Absent.
So we… Oh, we talked about it a lot of times.
But essentially, what we discussed, that we don't want to differentiate null and absent.
The producers, ideally, should not produce nails.
If they do, It's kinda unfortunate, but the TLP converts them to empty any value.
But… that can happen.
But they ideally don't produce them, and we tell consumers to not To read absent and null.
any differently. They mean the same thing. We don't differentiate.
So, this is a little bit difficult because of the medium we use to describe the schema, the JSON schema.
And, the… The change here is we follow the practices other popular JSON schemas use. So, for example, this… content thing.
It used to have this any of type null string, or null.
And it was not in the… Required properties list.
Take a full look.
Here, is there anything… this is a… Bad example. Let's pick the output messages.
So, for example, here, there is a list of required properties, it's just type.
And none of these friends are required properties, they don't appear there.
So this is the convention that's used by some popular JSON schemas, like OpenAPI, I think, does it, the Docker does it, so essentially, we're not inventing something brand new, we're just cleaning up the schema.
But regardless of what we do here.
The JSON schema is not the schema that anybody should validate the telemetry against, because we are not serializing to JSON.
So… this…
**Trask Stalnaker (Microsoft Corporation)** 06:00 Sorry, can we… can you go back, just to that last… tab… And… The diff.
I was trying to understand… What?
Changed.
**Liudmila Molkova** 06:23 So for example, this is Mime Type.
The type?
Was any off, and there was a default.
**Trask Stalnaker (Microsoft Corporation)** 06:35 And that any of was… needed to support null.
**Liudmila Molkova** 06:41 Yeah.
It essentially says that The null and absent are… different.
**Trask Stalnaker (Microsoft Corporation)** 06:53 Oh… Okay.
Meaning null is… so null is not a string in JSON schema?
**Liudmila Molkova** 07:06 No.
Well… Yeah.
**Trask Stalnaker (Microsoft Corporation)** 07:10 Okay, okay.
So that allows us to type it directly.
And… And then the required fields, was it in the required fields before?
**Liudmila Molkova** 07:28 No, it wasn't. No, okay. So…
**Trask Stalnaker (Microsoft Corporation)** 07:31 So this…
**Liudmila Molkova** 07:31 doesn't change.
**Trask Stalnaker (Microsoft Corporation)** 07:32 So only this part changes, essentially, the… the weird any of thing.
**Liudmila Molkova** 07:38 Right.
**Trask Stalnaker (Microsoft Corporation)** 07:40 Fantastic. Okay.
**Liudmila Molkova** 07:44 Okay, so then, there are… the more quirks of the JSON schema that we, need to fight against.
And, I'm trying to harden our explanation that it's the… The schema that is there for… more for demonstration purposes, rather than something that consumers would actually rely upon.
**Trask Stalnaker (Microsoft Corporation)** 08:19 Is, sorry, is it for demonstration? I mean, like, I feel like it is, like… It's part of the spec.
It is… it's just not… JSON schema.
**Liudmila Molkova** 08:34 Right, yeah. So, the demonstration purposes is my free language, so it's… It's not here. It essentially… Instrumentation should use as a reference?
for my daily inquest.
Any value… And this is the mapping… From this JSON schema.
To Andy Valier.
Which brings us to the first contention point. Erin, you raised that, some of the Attributes are arbitrary values, like the typical arguments or results.
And, for them, Then no can be meaningful.
I do not want that. I want us to have one stance on whether new and absent are the same or not. Otherwise, it's just way too complicated, I think.
**Aaron Abbott (Google LLC)** 09:50 From, like, the perspective of the instrumentation, it would want to remove those Knowles.
Like, remove keys that have null values.
**Liudmila Molkova** 10:00 Instrumentation, but also users. Like, I don't know how backends treat empty… Value? Empty, any value.
And I would imagine like… There is no guarantees we can provide that it survives to the backend, and the end user experience would be that They get the random… Experience in different backends, regardless.
**Aaron Abbott (Google LLC)** 10:34 What did you mean by…
**Trask Stalnaker (Microsoft Corporation)** 10:35 Oh, God.
**Aaron Abbott (Google LLC)** 10:37 I didn't get what you meant by, like, it survives the pipeline. I think… I think it is well-defined in OTLP.
Like, how to.
**Liudmila Molkova** 10:43 And not CLP, yes, but, like.
Well, I imagine that Azure Monitor stores it as JSON. What does it do with empty JSON value? Who knows? I don't know what happens in Google Cloud, but it's probably some other behavior.
And, like, as a user, I'm reading the spec on OTLP, but what… how it, Manifests in my backend, who knows?
**Aaron Abbott (Google LLC)** 11:13 Okay.
**Trask Stalnaker (Microsoft Corporation)** 11:16 So, are we talking about, the top… the attributes that we define in our JSON schema, or things that are nested way down in the… Chain that we're just…
**Liudmila Molkova** 11:34 the nested ones. So, like, this is an array of… Or a map of arguments that can be absolutely anything, it's just language-specific objects translated to any value.
**Dylan Russell** 11:48 So, how do we represent, like… An argument that's passed is none.
Or… We don'.
**Liudmila Molkova** 11:58 Yes, we can…
**Dylan Russell** 11:59 Get rid of it.
**Liudmila Molkova** 12:01 We can represent it as an empty any value, or we can represent it as missing, don't represent it.
**Trask Stalnaker (Microsoft Corporation)** 12:13 So my… my thought would be the things that we define the semantic meaning of, I, I want… I don't want to differentiate between null and empty value.
But for… from a… just a serialization perspective, like, if something's nested.
Somebody may have a semantic, like, that's up to them if they define some semantic meaning to null versus missing.
we can… serialize it?
to OTLP… So, we may as well…
**Liudmila Molkova** 13:01 This gets tricky, so… What's the… what type of this friend? Let's see.
1… 2… Definitions does anybody want to remembers?
Let's a look here.
Okay, so this friend is… Any.
And in practice, it means that we take the function.
And we take the parameters, the function was called width.
And they can be positional, then they can be named, And… I… I think we would represent it as an array, possibly?
If they're positional, And then… If it's a positional argument, was none. Is it meaningful?
I don't know, probably not, if it's the named argument with none.
Is it meaningful? Probably yes.
So, it's way more tricky to define any rules there, but if it's not…
**Trask Stalnaker (Microsoft Corporation)** 14:30 Why wouldn't it… why wouldn't it be meaningful in a… like, I would say, think in a positional argument, it would be very meaningful, because it changes the ordering.
Changes the position, and I don't know.
**Liudmila Molkova** 14:41 Right, okay.
So, yes, for a race, yes, we should always preserve the nuns.
Seems like.
**Dylan Russell** 14:50 OTLP should have a none value.
**Trask Stalnaker (Microsoft Corporation)** 14:53 It does. It actually does have a null… Value?
like, OTLP null value is different from, like, the missing…
**Dylan Russell** 15:07 Map value.
Really?
**Trask Stalnaker (Microsoft Corporation)** 15:11 I think.
**Liudmila Molkova** 15:12 The empty value.
**Aaron Abbott (Google LLC)** 15:14 Yeah, and empty any value on the wire is treated as null.
**Dylan Russell** 15:21 There's no null value, like… I guess the proto, there's no null.
**Liudmila Molkova** 15:29 So it's an empty one.
**Dylan Russell** 15:31 Built-in null type.
**Trask Stalnaker (Microsoft Corporation)** 15:36 But we have a special any value to represent that.
**Dylan Russell** 15:40 Right. Empty any value, okay.
Yep.
**Aaron Abbott (Google LLC)** 15:49 I think what is… it's weird, because, like, in… In regular protobuf, there's this struct.
truck PB thing that's built in, and that has null value as one of the variants, and, like, a one-off, but OTLP doesn't.
Doesn't use the same representation.
**Liudmila Molkova** 16:07 Okay, so we… we can do this.
that… I feel it's, like, an unnecessary complication, because we don't… we… then we were saying, okay, we do not differentiate Newland Absent. Unless this is the object you gave us, and then it depends on your backend and… Maybe some other things.
**Trask Stalnaker (Microsoft Corporation)** 16:44 So I… I think we have a… in this… Eric.
A JSON mapping… To any value… Am I remembering this?
For non… OTLP…
**Liudmila Molkova** 17:16 Yeah, so we… in OTLP, we say that empty.
Sorry, null is empty.
Right?
Somewhere.
**Dylan Russell** 17:30 Yeah, an empty any-value proto.
is… what NOLAs.
**Liudmila Molkova** 17:38 Yeah.
But we provide extra guidance to the instrumentations, saying that It's so subtractile when you're given with none, and when you're not given none or null.
that… if we… Recorded all the nails.
We would pollute The payload with a lot of this empty values.
So we're saying dot.
**Trask Stalnaker (Microsoft Corporation)** 18:05 Oh, are you thinking of, like, mapping from a struct where… It's got these… Norfields.
**Liudmila Molkova** 18:17 Right.
**Trask Stalnaker (Microsoft Corporation)** 18:17 versus… I see, I was thinking of a J… mapping from a JSON object, where somebody… somebody had already made that decision to… put null into a JSON string… Versus… omitting the attribute.
**Liudmila Molkova** 18:39 Yeah, so, like, when… imagine the tool response. It returns in the, like, the… all plain Java object, or all plain Python object, right? And, it would have a lot of properties that are now, all the time, meaningful or not.
**Trask Stalnaker (Microsoft Corporation)** 19:03 That makes more sense to me.
**Dylan Russell** 19:10 I think this sort of gets to the problem of, like, there's no mapping from, like, a Python in-memory object to, like, an OTLP, like, any value object.
Done.
**Liudmila Molkova** 19:23 I think the mapping is defined, maybe it's not the only place.
But, Essentially, it's language-specific. Check if it's the map of some sort, or if it's an array of some sort, or if it's a primitive.
And then recourse for complex objects, right? And that this is the edge case, what you do if some property is… no.
**Dylan Russell** 19:53 That logic… works for, like, built-in Python stuff, like arrays, DICs.
But I don't think it will work for… like, an arbitrary Python class.
**Liudmila Molkova** 20:09 You can still check if it implements one of this, right?
So, if it's a sequence.
then you do something about it. So yes, it doesn't work for all the objects, and it doesn't have to, right?
For our purposes, GenAI purposes, we define the types, and we can make sure they are convertible into any value in one way or another.
**Trask Stalnaker (Microsoft Corporation)** 20:40 I see a difference… I guess I see a difference between some… take, like, a map.
That supports null values.
If somebody… Gave me one of those.
and asked me to serialize it to OTLP, I would want to preserve the explicit null values that they had put into that map.
Versus if they gave me a… POJO, just a, a struct.
I… think I would… omit… Things that were defaults there.
Under the idea that, hey, this was a struct, you can already see, you already know what the schema of this thing is, and it already has defaults, and… So I would omit… Zero for… Numbers, potentially even…
**Liudmila Molkova** 21:50 Then it gets language-specific, right?
**Aaron Abbott (Google LLC)** 21:53 Yep.
What if we just left this part out?
For stabilization, and kind of left it unspecified.
**Trask Stalnaker (Microsoft Corporation)** 22:16 I mean, partly it's language-specific in the serialized… like, we're talking about serial… how to serialize Python object.
Like, it's not… we're not talking about… if we were talking about JSON, to OTLP.
Which was kind of more what I was thinking of originally when I was saying I would want to preserve the… like, again, that's a case where… JSON… Has a meaningful differentiation between Present and null.
So, it seems like if I was serializing or deserializing that, the OTLP I would probably preserve that.
Meaning?
But structs don't have that difference. There is no difference between… because you can't omit a field from a struct.
**Aaron Abbott (Google LLC)** 23:16 Yeah, like, so I agree it's language-specific, like, for Python, unless you define this slots thing, every, like, class is just… like a dictionary, effectively. Like, if you assign something none, Or don't assign anything at all, it's like, there's no struct definition, necessarily. There's data classes and stuff like that, which I think most of the GenAI objects probably have this extra like, typing and stuff on top of it, but yeah, it's kind of vague for Python.
**Liudmila Molkova** 23:52 if we… We can leave it unspecified. I think that's… or we can explicitly say that it's up to the language to decide.
When nuns are meaningful.
but I think that the baseline… What if we said… Don't… differentiate between nonce and absent, you can strip nonce as the baseline, and then you can apply language-specific logic on, like, that's different if you know better in your language.
Would it be something that we can change in the future? Would we be able to say that Now, sorry.
Empty values are meaningful.
It should not be… It's hard to say whether it would be breaking or not.
**Aaron Abbott (Google LLC)** 24:51 Yeah, I think as long as consumers don't reject it.
like, in an earlier version, I… it seems… okay to me. And if we say, like, I don't think we have anything in the wording saying that we would reject it anyway.
But that would be my main concern.
**Liudmila Molkova** 25:08 Yeah, like, like, consumers… Yeah, okay, so I don't think consumers can… Rejected by any means, because they… They… they assume this is any value.
OTLP consumers.
So then… how people feel about me updating it, saying, The baseline is this, don't populate Nuns, or nulls, unless you think they're meaningful, and you should use some language-specific heuristics to know.
You may apply language-specific heuristics to Populate nuns.
**Trask Stalnaker (Microsoft Corporation)** 25:57 Do we know of any concrete cases at this point where… this matters.
in… A payload?
**Aaron Abbott (Google LLC)** 26:11 I think for, like.
**Liudmila Molkova** 26:12 Huh?
**Aaron Abbott (Google LLC)** 26:13 Well, I was gonna say, I think for tool call arguments and results, this one comes up a fair amount, like… I think we have some special cases for Pydantic, like, if the instrumentation sees a Pydantic class was passed as an argument, it can choose whether or not it wants to omit the keys or keep the keys.
So there's definitely some cases for it.
**Trask Stalnaker (Microsoft Corporation)** 26:38 I would say that nulls in lists Are always… should always be.
**Liudmila Molkova** 26:44 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 26:45 Yeah, they shouldn't be omitted, ever.
**Aaron Abbott (Google LLC)** 26:47 Yep.
**Trask Stalnaker (Microsoft Corporation)** 26:48 This is… I… yeah, should only be about, map values.
**Liudmila Molkova** 27:02 Okay.
**Trask Stalnaker (Microsoft Corporation)** 27:03 Yeah, I mean, I'm… I'm… Fine taking even just… honestly, like, if we don't know of any concrete problems with the proposal, then… I'm fine taking that more aggressive stance, even.
And… See if we get feedback, and if we get feedback, tell people to fix their… fix their own semantics.
**Liudmila Molkova** 27:34 Huh.
**Aaron Abbott (Google LLC)** 27:35 There are cases, though, right? Like, I think we said if somebody's just passing a raw dictionary, then it seems wrong to just throw away the keys.
Like, for example, if they use… they use a dictionary to represent, like, a set or something like that, where the keys… are there. If we just threw it away, it would look like there's an empty… it would be really confusing.
**Trask Stalnaker (Microsoft Corporation)** 28:01 I'm just curious if there's any concrete… anyone's doing that concretely that it would cause.
problems.
Though I do, I mean, in general, I agree that that if I was writing a You know, a converter from… JSON or something where nulls can be differentiated.
**Aaron Abbott (Google LLC)** 28:22 Yeah, I mean, it could be, like, the agent calls a SQL tool, and it returns the rows as, like, a dictionary, and there's no values versus missing keys.
Depends on, like, the query that you put in, right?
**Liudmila Molkova** 28:39 It's… it's meaningful. The problem is that it's so complicated and unreliable and depends on so many factors that we as OpenTelemetry can provide no guarantees whatsoever that nulls and absent means anything different.
It kind of does.
**Aaron Abbott (Google LLC)** 28:55 Yeah.
**Liudmila Molkova** 28:57 I'm thinking, regardless, it is should.
Even without this language, instrumentations may… If they have good reasons. We can't spell it out explicitly.
So we can give this, additional option.
But I don't think we should require it, or we should document exactly how it happens.
**Aaron Abbott (Google LLC)** 29:22 Yeah, that sounds good.
**Trask Stalnaker (Microsoft Corporation)** 29:29 Hey, big surprise, we spent half an hour talking about what it means to be null.
**Liudmila Molkova** 29:36 Yes.
**Trask Stalnaker (Microsoft Corporation)** 29:37 But that's, like, cited as, like, most expensive Mistake in computer science history was inventing null or something.
Yes.
**Liudmila Molkova** 29:50 Now we have to carry the burden.
Okay, so then, I think this is the only… a big discussion I wanted to have. There are a lot of PRs, I can put them in the… doc, or I can send them… Two appropriate parties to review.
We are struggling a little bit with the reviews, and I think I… I'm sorry for spamming SPRs, but I think we need to fix this.
**Trask Stalnaker (Microsoft Corporation)** 30:27 Yeah.
**Liudmila Molkova** 30:30 Okay, then I'll prepare personalized lists. I'll send them to you.
**Trask Stalnaker (Microsoft Corporation)** 30:35 Thank you.
**Liudmila Molkova** 30:36 Okay, see y'all.
**Trask Stalnaker (Microsoft Corporation)** 30:38 Bye.
**Liudmila Molkova** 30:39 Bye.
